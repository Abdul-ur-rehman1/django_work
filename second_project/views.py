from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def services(request):
    return render(request, 'index.html')


def reviews(request):
    return render(request, 'index.html')

def projects(request):
    return render(request, 'index.html')

def contactus(request):
    return render(request, 'index.html')

        

