from django.shortcuts import render
from django.http import HttpResponse
from core.models import Video
import random  
# Create your views here.

def test_view(request):
    return HttpResponse("<h1>Тестовая страница</h1>")

def index_view(request):
    values = list(Video.objects.all())
    random.shuffle(values)
    data = {"videos": values}
    return render(request, 'index.html', data)
