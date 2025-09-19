from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from . models import Members


# Create your views here.
def Member(request):
    myobjects = Members.objects.all().values()
    template = loader.get_template("Base.html")
    context = {
        "Member": myobjects
    }
    return HttpResponse(template.render(context, request))
def details(request,id):
    mymember=Members.objects.get(id=id)
    template=loader.get_template("Details.html")
    context={ 
        "Member": mymember
    }
    return HttpResponse(template.render(context,request))