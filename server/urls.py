from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

from django.conf.urls.static import static
from django.conf import settings

router = DefaultRouter()
router.register(r'districts', DistrictViewSet)
router.register(r'places', PlaceViewSet)   # add this line
router.register(r'locations', LocationViewSet)
router.register(r'users', UserViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)