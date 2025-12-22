from django.urls import path
from RCB.views import *
app_name = 'Anything'
urlpatterns =[
    path('captain/',captain,name='captain'),
]