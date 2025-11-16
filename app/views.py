from django.shortcuts import render
from .models import data

def fun(request):
    if request.method == "POST":
        name = request.POST.get('username')
        password = request.POST.get('password')
        
        data.objects.create(user_name=name, password=password)
            

    return render(request, 'layout.html')