from django.urls import path
from instamart.views import *


app_name='anything'
urlpatterns = [
    path('instamart/',instamart,name='instamart')
    
]            
    