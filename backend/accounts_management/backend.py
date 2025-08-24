from django.contrib.auth import get_user_model
from django.contrib.auth.backends import BaseBackend
from django.db.models import Q


class PhoneNumberUsernameAuthBackend(BaseBackend):
    """
    This custom authentication backend allows users to log in with
    either their username or their phone number.
    
    It extends Django's BaseBackend.
    """
    def authenticate(self, request, username=None, password=None, **kwargs):
        """
        The core authentication method. It attempts to find a user by
        username or phone number and then checks the password.
        """
        # Get the custom user model.
        UserModel = get_user_model()
        try:
            # We use a Q object to perform a search across multiple fields
            # (username or phone_number) in a single query.
            user = UserModel.objects.get(Q(username=username) | Q(phone_number=username))
            
            # Check the password. Django's built-in check_password handles
            # hashing and comparison securely.
            if user.check_password(password): #type:ignore
                return user
        except UserModel.DoesNotExist:
            # No user was found with that username or phone number.
            return None
        return None

    def get_user(self, user_id):
        """
        This method is required by the backend to retrieve a user
        object from a user ID stored in the session.
        """
        UserModel = get_user_model()
        try:
            return UserModel.objects.get(pk=user_id)
        except UserModel.DoesNotExist:
            return None
