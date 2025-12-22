from django.urls import path
from food.views import items

app_name='anything'
urlpatterns=[
    path('items/',items,name='items')
]