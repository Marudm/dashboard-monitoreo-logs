from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from logs.views import ServerViewSet, LogViewSet, AlertViewSet

router = DefaultRouter()
router.register(r'servers', ServerViewSet)
router.register(r'logs', LogViewSet)
router.register(r'alerts', AlertViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]