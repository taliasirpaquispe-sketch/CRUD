from rest_framework import routers
from .viewsets import ItemViewSet, UserViewSet
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r'items', ItemViewSet, basename='item')
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    path('', include(router.urls)),
]
