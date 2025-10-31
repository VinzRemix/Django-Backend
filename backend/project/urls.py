from django.urls import path, include
from rest_framework_simplejwt import views as jwt_views

from . import api, views




urlpatterns = [
    
    # Session-based authentication used for website (which does use cookies)
    path('register/', views.RegisterAPI.as_view(), name='register'),
    path('login/', views.LoginAPI.as_view(), name='login'),     # Will return session
    path('logout/', views.LogoutAPI.as_view(), name='logout'),  # Delete session

    # Token-based authentication used for app (which does not uses cookies)
    # Store token in database
    # Request needs to contain header with Authorization: Token <Token> as set in settings.py
    path('signup/', views.SignupAPI.as_view(), name='signup'),
    path('signin/', views.SigninAPI.as_view(), name='signin'),      # Will return both session and token
    path('signout/', views.SignoutAPI.as_view(), name='signout'),   # Delete both session and token (the token need to add into the Authorization field in request header)

    # JSON Web Token (JWT)-based authentication used for app (which does not uses cookies)
    # Don't store token in database, simply based on the django SECRET_KEY 
    # Request needs to contain header with Authorization: Bearer <Token> as set in settings.py
    # path('token/', jwt_views.TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # path('token/refresh/', jwt_views.TokenRefreshView.as_view(), name='token_refresh'),
    path('token/', views.MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', views.MyTokenRefreshView.as_view(), name='token_refresh'),

    # Verify authentication
    path('sessionauth/', api.session_auth, name='session_auth'),    # session
    path('tokenauth/', api.token_auth, name='token_auth'),          # token or jwt, based on Authorization field in request header


    # Reset password
    path('reset_password/', include(('django_rest_passwordreset.urls', 'django_rest_passwordreset'), namespace='reset_password')),
    
    

    # Management
    path('read_project/', api.read_project, name="read_project"),
    path('read_app/', api.read_app, name="read_app"),
    path('write_app/', api.write_app, name="write_app"),
    path('read_account/', api.read_account, name="read_account"),
    path('write_account/', api.write_account, name="write_account"),
    path('delete_account/', api.delete_account, name="delete_account"),
    path('read_subscription/', api.read_subscription, name="read_subscription"),
    path('write_subscription/', api.write_subscription, name="write_subscription"),
    path('delete_subscription/', api.delete_subscription, name="delete_subscription"),


    # App
    path('init_app/', api.init_app, name="init_app"),
    path('read_version_log/', api.read_version_log, name="read_version_log"),
    path('write_version_log/', api.write_version_log, name="write_version_log"),
    path('delete_version_log/', api.delete_version_log, name="delete_version_log"),


    # Websocket
    path('chat/', views.index, name="index"),
    path("chat/<str:room_name>/", views.room, name="room"),


    # Media protection
    path('generate_secure_path_parameters/', api.generate_secure_path_parameters, name="generate_secure_path_parameters"),



    # RTMP
    path('rtmp_auth/', api.rtmp_auth, name="rtmp_auth"),


    # FUXA
    path('fuxa_auth', api.fuxa_auth, name="fuxa_auth"),
    
]