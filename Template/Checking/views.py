from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from Checking.models import Books

# Create your views here.
def Books_view(request):
    Books_list=Books.objects.all().values()
    template=loader.get_template("base.html")
    context={
        'Books_list':Books_list,
    }
    return HttpResponse(template.render(context, request))
