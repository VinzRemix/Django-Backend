from django.core import validators
from django.contrib.auth import authenticate
from django.utils.translation import gettext_lazy as _
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import *


# Register Serializer
class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ('id', 'username', 'name', 'password', 'email', 'phone', 'profile_picture', 'is_active', 'is_staff', 'is_admin')
        extra_kwargs = {'password': {'write_only': True}}

    def validate_email(self, value):
        validators.validate_email(value)
        if Account.objects.filter(email__iexact = value).exists():
            raise serializers.ValidationError("account with this email already exists.")
        return value

    def get_appIDs(self):
        appIDs = self.context['request'].data.get('appIDs')
        return appIDs

    def get_projectIDs(self):
        projectIDs = self.context['request'].data.get('projectIDs')
        return projectIDs

    def create(self, validated_data):
        # print(validated_data)
        extra_fields = validated_data.copy()
        for key, value in validated_data.items():
            if key in ['username', 'name', 'password']:
                extra_fields.pop(key, None)
        
        if self.get_appIDs() != None:
            extra_fields["appIDs"] = self.get_appIDs()
        
        if self.get_projectIDs() != None:
            extra_fields["projectIDs"] = self.get_projectIDs()

        user = Account.objects.create_user(validated_data['username'], validated_data['name'], validated_data['password'], extra_fields)

        return user



# Login Serializer
class MyAuthTokenSerializer(serializers.Serializer):
    username = serializers.CharField(
        label=_("Username"),
        write_only=True,
        required=False
    )
    email = serializers.CharField(
        label=_("Email"),
        write_only=True,
        required=False
    )
    password = serializers.CharField(
        label=_("Password"),
        style={'input_type': 'password'},
        trim_whitespace=False,
        write_only=True
    )
    token = serializers.CharField(
        label=_("Token"),
        read_only=True
    )


    def validate_email(self, value):
        validators.validate_email(value)
        return value

    def validate(self, attrs):
        username = attrs.get('username')
        email = attrs.get('email')
        password = attrs.get('password')

        if (username or email) and password:
            if username:
                account = authenticate(request=self.context.get('request'),
                                    username=username, password=password)
            if email:
                account = authenticate(request=self.context.get('request'),
                                    email=email, password=password)

            # The authenticate call simply returns None for is_active=False
            # users. (Assuming the default ModelBackend authentication
            # backend.)
            # But if use AllowAllUsersModelBackend, the authenticate call returns True for 
            # is_active=False users
            if account:
                if not account.is_active:
                    msg = _('Account is not activated.')
                    raise serializers.ValidationError(msg, code='authorization')
            if not account:
                msg = _('Unable to log in with provided credentials.')
                raise serializers.ValidationError(msg, code='authorization')
        else:
            msg = _('Must include "username or email" and "password".')
            raise serializers.ValidationError(msg, code='authorization')

        attrs['account'] = account
        return attrs
    




class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        refresh = self.get_token(self.user)
        data['refresh'] = str(refresh)
        data['access'] = str(refresh.access_token)

        # Add extra responses here
        data['account'] = self.user.list()
        return data


