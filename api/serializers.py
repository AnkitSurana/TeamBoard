from rest_framework import serializers
from django.contrib.auth.models import User
from .models import KBEntry

class RegisterSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'password', 'email', 'company_name']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        company_name = validated_data.pop('company_name')
        user = User.objects.create_user(**validated_data)
        
        company = user.company
        company.company_name = company_name
        company.save()
        return user

class KBEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = KBEntry
        fields = ['id', 'question', 'answer', 'category']
