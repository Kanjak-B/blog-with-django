from django.http import HttpResponse
from django.shortcuts import render

def home_view(request):
    # return HttpResponse('Hello world !')
    return render(request, 'home.html')

def contact_view(request):
    # return HttpResponse('Contact me')
    return render(request, 'contact.html')