from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Member
# Create your views here.
def home(request):
    template=loader.get_template('home.html')
    return HttpResponse(template.render())
def list(request):
    members=Member.objects.all().values()
    template=loader.get_template('list.html')
    context={
        'members':members,
    }
    return HttpResponse(template.render(context,request))