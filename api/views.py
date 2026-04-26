from django.db import transaction
from django.db.models import Q, Count
from django.contrib.auth import authenticate
from rest_framework import status, views, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from .models import KBEntry, QueryLog
from .serializers import RegisterSerializer, KBEntrySerializer
from .permissions import IsAdminUser

def generate_access_token(user):
    refresh = RefreshToken.for_user(user)
    return str(refresh.access_token)

class RegisterView(views.APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            company = user.company
            return Response({
                "username": user.username,
                "company_name": company.company_name,
                "api_key": company.api_key,
                "access": generate_access_token(user)
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class LoginView(views.APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        
        if user:
            company = user.company
            return Response({
                "access": generate_access_token(user),
                "company_name": company.company_name,
                "api_key": company.api_key
            }, status=status.HTTP_200_OK)
        
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

class KBQueryView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        search_term = request.data.get('search')
        if not search_term or not search_term.strip():
            return Response({"error": "Search term is required"}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            results = KBEntry.objects.filter(
                Q(question__icontains=search_term) | 
                Q(answer__icontains=search_term)
            )
            match_count = results.count()
            
            QueryLog.objects.create(
                company=request.user.company,
                search_term=search_term,
                results_count=match_count
            )
            
            serializer = KBEntrySerializer(results, many=True)
            return Response({
                "search": search_term,
                "count": match_count,
                "results": serializer.data
            })

class UsageSummaryView(views.APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        stats = QueryLog.objects.aggregate(total=Count('id'))
        total_queries = stats['total'] or 0
        active_companies = QueryLog.objects.values('company').distinct().count()
        
        top_terms = list(QueryLog.objects.values('search_term')
                        .annotate(count=Count('id'))
                        .order_by('-count')[:5])
        
        return Response({
            "total_queries": total_queries,
            "active_companies": active_companies,
            "top_search_terms": top_terms
        })
