from rest_framework.viewsets import ModelViewSet
from .models import *
from .serializers import *
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status


class DistrictViewSet(ModelViewSet):
    queryset         = District.objects.all()
    serializer_class = DistrictSerializer



class PlaceViewSet(ModelViewSet):
    queryset         = Place.objects.select_related('district')
    serializer_class = PlaceSerializer


class LocationViewSet(ModelViewSet):
    queryset = Location.objects.select_related('place')
    serializer_class = LocationSerializer



class UserViewSet(ModelViewSet):
    queryset = User.objects.select_related('location__place__district')
    serializer_class = UserSerializer

     # ----- login logic reused here -----
    @action(detail=False, methods=['post'], url_path='login')
    def login(self, request):
        email    = request.data.get('email')
        password = request.data.get('password')

        user = self.queryset.filter(
            user_email=email,
            user_password=password
        ).first()

        if user:
            return Response({
                'role': 'user',
                'id':   user.user_id,
                'name': user.user_name,
                'message':'Login successful'
            }, status=status.HTTP_200_OK)

        return Response({'message': 'Invalid email or password'},
                        status=status.HTTP_401_UNAUTHORIZED)