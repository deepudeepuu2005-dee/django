from django.shortcuts import render
from django.http import HttpResponse

def develop(request):
    return render(request,'pag.html')
