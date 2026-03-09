from django.shortcuts import render, get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from . models import *
from . serializers import *
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken
from rest_framework.views import APIView
from . utils import generate_otp
import time

OTP_STORAGE = {}
OTP_EXPIRY=300

class RegisterView(generics.CreateAPIView):
    
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class ChangePasswordView(APIView):
    
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"detail": "Password changed successfully"}, status=status.HTTP_200_OK)
    
class LogoutView(APIView):
    
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"detail": "Logged out successfully"}, status=status.HTTP_205_RESET_CONTENT)
        except KeyError:
            return Response({"detail": "Refresh token is required"}, status=status.HTTP_400_BAD_REQUEST)
        except (TokenError, InvalidToken):
            return Response({"detail": "Invalid refresh token"}, status=status.HTTP_400_BAD_REQUEST)
        
class ProfileView(APIView):

    permission_classes = [permissions.IsAuthenticated]

    def get(self,request):

        profile = request.user.profile

        serializer = ProfileSerializer(profile)

        return Response(serializer.data)

    def put(self,request):

        profile = request.user.profile

        serializer = ProfileSerializer(profile,data=request.data,partial=True)

        serializer.is_valid(raise_exception=True)

        serializer.save()

        return Response(serializer.data)
    
class ForgotPasswordView(APIView):

    permission_classes = [permissions.AllowAny]

    def post(self,request):

        serializer = ForgotPasswordSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]

        user = get_object_or_404(User,email=email)

        otp = generate_otp()

        OTP_STORAGE[email] = {
            "otp":otp,
            "time":time.time()
        }

        return Response({
            "message":"OTP sent",
            "otp":otp
        })


class ResetPasswordView(generics.GenericAPIView):
    permission_classes = [permissions.AllowAny]
    serializer_class = ResetPasswordSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data['email']
        otp = serializer.validated_data['otp']
        new_password = serializer.validated_data['new_password']

        data = OTP_STORAGE.get(email)
        if not data:
            return Response({"detail":"OTP not found for this email"}, status=status.HTTP_400_BAD_REQUEST)
        
        if data["otp"] != otp:
            return Response({"detail":"Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)
        
        if time.time() - data["time"] > OTP_EXPIRY:
            return Response({"detail":"OTP expired"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({"detail":"User not found"}, status=status.HTTP_400_BAD_REQUEST)
        
        user.set_password(new_password)
        user.save()

        del OTP_STORAGE[email]
        return Response({"detail":"Password reset successful"}, status=status.HTTP_200_OK)
    