from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate

from django.contrib.auth.models import User
from rest_framework import serializers

class RegisterUserView(APIView):
    def post(self, request):
        username = request.data.get("username")
        email = request.data.get("email")
        password = request.data.get("password")

        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists"}, status=400)

        user = User.objects.create_user(username=username, email=email, password=password)
        return Response({"message": "User registered successfully"}, status=201)
    
    


class LoginView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)

        if user is not None:
            return Response({"message": "Login successful"}, status=200)
        else:
            return Response({"error": "Invalid credentials"}, status=400)

from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework import status
from .models import InternshipApplication
from .serializers import InternshipApplicationSerializer

class InternshipApplicationCreateView(generics.CreateAPIView):
    queryset = InternshipApplication.objects.all()
    serializer_class = InternshipApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]  # Only logged-in users with valid JWT

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def handle_exception(self, exc):
        # For JWT, unauthenticated users will trigger this
        if isinstance(exc, permissions.exceptions.NotAuthenticated):
            return Response(
                {"detail": "Authentication required. Please login."},
                status=status.HTTP_401_UNAUTHORIZED
            )
        return super().handle_exception(exc)