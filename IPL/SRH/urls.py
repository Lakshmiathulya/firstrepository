from django.urls import path
from SRH.views import captain

urlpatterns = [
    path('captain/', captain, name='captain'),
]