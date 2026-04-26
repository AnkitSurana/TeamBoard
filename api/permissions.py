from rest_framework import permissions
from .models import Company

class IsAdminUser(permissions.BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(
            user and 
            user.is_authenticated and 
            hasattr(user, 'company') and 
            user.company.role == Company.Role.ADMIN
        )
