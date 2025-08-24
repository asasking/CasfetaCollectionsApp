from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.db import transaction

# Get the custom user model. This ensures compatibility.
User = get_user_model()


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer to handle user registration with an additional phone_number field.
    """
    # Define a write-only password field for security.
    # The password will not be sent back in the response.
    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )
    
    # Optional: You can add password confirmation, though it's often handled
    # on the frontend. This shows how to do it on the backend.
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        # The fields that the API will accept for registration.
        # This should match your custom user model fields.
        fields = ('username', 'email', 'phone_number', 'password', 'password2')
        # This ensures the password is not displayed in the browsable API.
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, attrs):
        """
        Custom validation to ensure both password fields match.
        """
        # Check if the passwords match. If not, raise a validation error.
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        return attrs

    def create(self, validated_data):
        """
        Creates and returns a new user instance, given the validated data.
        This method is called by the API view's save() method.
        """
        # Pop the password2 field as it's not part of the User model.
        validated_data.pop('password2')
        
        # Use a transaction to ensure atomicity. If any part of the save fails,
        # the entire operation is rolled back.
        with transaction.atomic():
            # Use the User model's create_user helper method.
            # This handles password hashing automatically.
            user = User.objects.create_user(
                username=validated_data['username'],
                email=validated_data['email'],
                password=validated_data['password'],
                phone_number=validated_data['phone_number']
            )

        return user
