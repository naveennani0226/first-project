from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def naveen(request):
    return render(request,'naveen.html')