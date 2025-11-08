from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from rest_framework.routers import DefaultRouter
from core.views import TruckViewSet, WeatherEventViewSet, AlertViewSet

# Create REST framework router
router = DefaultRouter()
router.register(r'trucks', TruckViewSet)
router.register(r'weather', WeatherEventViewSet)
router.register(r'alerts', AlertViewSet)

# Simple homepage view
def home(request):
    return HttpResponse(
        "<h2>Fleet Weather Alert System Running 🚚⚡</h2>"
        "<p>Use the following endpoints:</p>"
        "<ul>"
        "<li><a href='/api/trucks/'>/api/trucks/</a></li>"
        "<li><a href='/api/weather/'>/api/weather/</a></li>"
        "<li><a href='/api/alerts/'>/api/alerts/</a></li>"
        "</ul>"
    )

# All URL patterns in one place
urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
