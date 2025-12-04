from django.shortcuts import render
from django.http import HttpResponse

def utilisateurs_view(request):
    return render(request, 'utilisateurs/liste.html')

def creer_view(request):
    return HttpResponse("Page de creation d'utilisateurs")