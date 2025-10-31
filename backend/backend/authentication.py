from django.contrib.auth.backends import AllowAllUsersModelBackend
from project.models import Account


class MyModelBackend(AllowAllUsersModelBackend):
    """
    Custom authentication backend.

    Allows users to log in using their username or email address.
    """

    def authenticate(self, request, username=None, email=None, password=None):

        try:
            if username:
                account = Account.objects.get(username=username)
            if email:
                account = Account.objects.get(email__iexact=email)
            if account.check_password(password):
                return account
            return None
        except Account.DoesNotExist:
            return None

    def get_user(self, user_id):
        try:
            return Account.objects.get(pk=user_id)
        except Account.DoesNotExist:
            return None

