from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Truck, WeatherEvent, Alert
from .serializers import TruckSerializer, WeatherEventSerializer, AlertSerializer

class TruckViewSet(viewsets.ModelViewSet):
    queryset = Truck.objects.all()
    serializer_class = TruckSerializer

class WeatherEventViewSet(viewsets.ModelViewSet):
    queryset = WeatherEvent.objects.all()
    serializer_class = WeatherEventSerializer

    @action(detail=False, methods=['post'])
    def generate_alerts(self, request):
        Alert.generate_alerts()
        return Response({'status': 'Alerts generated'})

class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all().order_by('-created_at')
    serializer_class = AlertSerializer

    @action(detail=True, methods=['post'])
    def acknowledge(self, request, pk=None):
        alert = self.get_object()
        alert.acknowledged = True
        alert.save()
        return Response({'status': 'Acknowledged'})
