from dj_rest_auth.registration.serializers import RegisterSerializer
from rest_framework import serializers
from django.db import transaction


# We inherit from the built-in RegisterSerializer to get all of its
# functionality and then add our own custom fields.
class CustomRegistrationSerializer(RegisterSerializer):
    """
    A custom registration serializer that adds a phone_number field
    to the default dj-rest-auth registration process.
    """
    # The phone_number field is added here as a CharField.
    # It will automatically be validated by Django's model field validation.
    phone_number = serializers.CharField(max_length=20, required=True)

    @transaction.atomic
    def save(self, request):
        """
        This method is a core part of the RegisterSerializer. We override it
        to handle our custom field before saving the user.
        """
        # Call the parent class's save method. This will create the user
        # with the standard fields (username, email, password).
        user = super().save(request)

        # Get the phone_number from the serializer's validated data.
        phone_number = self.validated_data.get('phone_number')
        
        # Set the phone_number on the user instance.
        user.phone_number = phone_number
        
        # Save the user instance to persist the new field.
        user.save()

        # Return the user object.
        return user