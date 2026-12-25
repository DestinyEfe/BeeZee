from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .permissions import IsProfileOwner
from .serializers import ProfileSerializer

class UserProfile(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated, IsProfileOwner]

    def get_object(self):
        return self.request.user.profile