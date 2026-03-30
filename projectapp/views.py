from django.shortcuts import render
from django.http import HttpResponse
from .models import user, test

def index(request):
    return HttpResponse('workinsg')

def userfunc(request):
    if request.method=='POST':
        username = request.POST.get('username')
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        phone_no = request.POST.get('phone_no')
   
        
        user.objects.create(username=username, f_name=fname, l_name=lname, email=email, phone_no=phone_no)
    testdata = test.objects.all()
    testdata = user.objects.all()
    firstname = test.objects.get(username='ab')
    return render(request, 'userss.html', {'tests':testdata,'user':testdata, 'singletest': firstname })