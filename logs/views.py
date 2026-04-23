from rest_framework import viewsets, filters
from .models import Server, Log, Alert
from .serializers import ServerSerializer, LogSerializer, AlertSerializer

class ServerViewSet(viewsets.ModelViewSet):
    queryset = Server.objects.all()
    serializer_class = ServerSerializer

class LogViewSet(viewsets.ModelViewSet):
    queryset = Log.objects.all().order_by('-created_at')
    serializer_class = LogSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['level', 'message', 'source']

class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all().order_by('-triggered_at')
    serializer_class = AlertSerializer