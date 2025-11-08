from django.db import models
from django.utils import timezone
from geopy.distance import distance

class Truck(models.Model):
    name = models.CharField(max_length=100)
    lat = models.FloatField()
    lon = models.FloatField()
    last_updated = models.DateTimeField(default=timezone.now)

class WeatherEvent(models.Model):
    EVENT_TYPES = [('storm','Storm'),('tornado','Tornado'),('hail','Hail')]
    event_type = models.CharField(max_length=50, choices=EVENT_TYPES)
    severity = models.CharField(max_length=20)
    lat = models.FloatField()
    lon = models.FloatField()
    radius_km = models.FloatField()
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(default=timezone.now)

class Alert(models.Model):
    truck = models.ForeignKey(Truck, on_delete=models.CASCADE)
    event = models.ForeignKey(WeatherEvent, on_delete=models.CASCADE)
    message = models.TextField()
    acknowledged = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    @staticmethod
    def generate_alerts():
        for event in WeatherEvent.objects.all():
            for truck in Truck.objects.all():
                d = distance((event.lat, event.lon), (truck.lat, truck.lon)).km
                if d <= event.radius_km:
                    msg = f"{event.event_type.upper()} warning ({event.severity}) near {truck.name}"
                    Alert.objects.get_or_create(truck=truck, event=event, defaults={'message': msg})
