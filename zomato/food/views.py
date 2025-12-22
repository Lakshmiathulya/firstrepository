from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def items(request):
    return render(request,'food.html')

def items2(request):
    return HttpResponse('Zomato')
