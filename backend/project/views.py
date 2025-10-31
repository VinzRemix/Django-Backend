from django.shortcuts import render
from django.contrib.auth import login, logout

from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework.authtoken.serializers import AuthTokenSerializer
from rest_framework.parsers import JSONParser, MultiPartParser, FormParser

from knox.views import LoginView as KnoxLoginView, LogoutView as KnoxLogoutView

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .models import Account
from .serializers import *
from .functions import *





# Create your views here.

# Session-based authentication
class RegisterAPI(generics.GenericAPIView):
    serializer_class = RegisterSerializer
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        try:
            # print(request.data)
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            # print(serializer)
            account = serializer.save()  #will go to RegisterSerializer create method
            # print(serializer.data)
            return Response({
                "success": True,
                "message": "Success in registering account",
                "data": {
                    "account": account.list()
                }
            })
        
        except Exception as e:
            return Response({
                "success": False,
                "message": "Error in registering account",
                "detail": get_exception_detail(e)
            })



class LoginAPI(generics.GenericAPIView):
    permission_classes = (permissions.AllowAny,)
    serializer_class = MyAuthTokenSerializer

    def post(self, request, format=None):
        try:
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            account = serializer.validated_data['account']
            login(request, account)
            #payload.delete_cookie('csrftoken')
            return Response({
                "success": True,
                "message": "Success in logging in to account",
                "data": {
                    "account": account.list()
                }
            })

        except Exception as e:
            return Response({
                "success": False,
                "message": "Error in logging in to account",
                "detail": get_exception_detail(e)
            })


class LogoutAPI(generics.GenericAPIView):

    def post(self, request):
        logout(request)
        response = Response()
        response.data = {
            "success": True,
            "message": "Success in logging out from account"
        }
        return response



# Token-based authentication
class SignupAPI(generics.GenericAPIView):
    serializer_class = RegisterSerializer
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        try:
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            # print(serializer)
            account = serializer.save()  #will go to RegisterSerializer create method
            return Response({
                "success": True,
                "message": "Success in signing up account",
                "data": {
                    "account": account.list()
                } 
            })

        except Exception as e:
            return Response({
                "success": False,
                "message": "Error in signing up account",
                "detail": get_exception_detail(e)
            })



class SigninAPI(KnoxLoginView):
    permission_classes = (permissions.AllowAny,)

    def post(self, request, format=None):
        try:
            serializer = MyAuthTokenSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            account = serializer.validated_data['account']
            login(request, account)
            payload = super(SigninAPI, self).post(request, format=None)
            payload.data.pop('user', None)
            return Response({
                "success": True,
                "message": "Success in signing in to account",
                "data": {
                    "authentication": payload.data,
                    "account": account.list()
                }
            })
        
        except Exception as e:
            return Response({
                "success": False,
                "message": "Error in signing in to account",
                "detail": get_exception_detail(e)
            })



class SignoutAPI(KnoxLogoutView):
    
    def post(self, request):
        logout(request)
        super(SignoutAPI, self).post(request, format=None)
        response = Response()
        response.data = {
            "success": True,
            "message": "Success in signing out from account"
        }
        return response



# JWT-based authentication
class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
    
    def post(self, request):
        try:
            payload = super(MyTokenObtainPairView, self).post(request, format=None)
            return Response({
                "success": True,
                "message": "Success in obtaining JWT tokens",
                "data": payload.data
            })
        
        except Exception as e:
            return Response({
                "success": False,
                "message": "Error in obtaining JWT tokens",
                "detail": get_exception_detail(e)
            })


class MyTokenRefreshView(TokenRefreshView):
    
    def post(self, request):
        try:
            payload = super(MyTokenRefreshView, self).post(request, format=None)
            return Response({
                "success": True,
                "message": "Success in refreshing JWT access token",
                "data": payload.data
            })
        
        except Exception as e:
            return Response({
                "success": False,
                "message": "Error in refreshing JWT access token",
                "detail": get_exception_detail(e)
            })




def index(request):
    return render(request, "project/index.html")


def room(request, room_name):
    return render(request, "project/room.html", {"room_name": room_name})