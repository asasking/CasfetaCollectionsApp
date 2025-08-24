from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from .serializers import UserRegistrationSerializer


class UserRegistrationView(generics.CreateAPIView):
    """
    API view to register a new user.
    """
    # The serializer class to use for validating and creating the user.
    serializer_class = UserRegistrationSerializer
    
    # We allow any user (even unauthenticated) to access this view.
    # This is critical for the registration process.
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        """
        Overrides the create method to provide a custom success response.
        """
        # Create a serializer instance with the request data.
        serializer = self.get_serializer(data=request.data)
        
        # Validate the serializer. This will trigger the serializer's validate() method.
        serializer.is_valid(raise_exception=True)
        
        # Save the user. This calls the serializer's create() method.
        self.perform_create(serializer)
        
        # Return a custom success response.
        headers = self.get_success_headers(serializer.data)
        return Response(
            {"message": "User registered successfully."},
            status=status.HTTP_201_CREATED,
            headers=headers
        )

# Create your views here.
