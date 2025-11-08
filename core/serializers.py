from rest_framework import serializers
from .models import Truck, WeatherEvent, Alert

class TruckSerializer(serializers.ModelSerializer):
    class Meta:
        model = Truck
        fields = '__all__'

class WeatherEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeatherEvent
        fields = '__all__'

class AlertSerializer(serializers.ModelSerializer):
    truck = TruckSerializer(read_only=True)
    event = WeatherEventSerializer(read_only=True)
    class Meta:
        model = Alert
        fields = '__all__'
