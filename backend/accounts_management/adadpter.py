
from allauth.account.adapter import DefaultAccountAdapter
from django.contrib.auth import get_user_model
from django.db.models import Q

# Get the custom user model that you have extended.
User = get_user_model()


class UsernamePhoneAuthAdapter(DefaultAccountAdapter):
    """
    Custom adapter to allow authentication with either username
      or phone number.
    """

    def clean_username(self, username):
        """
        Ensures that the username field is handled correctly.
        We return it as-is to be used by the authentication process.
        """
        return username

    def get_user(self, request, username, email=None):
        """
        Overrides the default method to find a user based on either
        a username or a phone number.
        """
        if username:
            # We use a Q object to perform a case-insensitive OR lookup
            # for either the username or the phone number.
            return User.objects.filter(
                Q(username__iexact=username) | Q(phone_number__exact=username)
            ).first()
        # If no username is provided, we fall back to the default behavior.
        return super().get_user(request, username, email=email)
