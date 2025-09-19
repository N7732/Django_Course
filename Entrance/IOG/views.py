from django.http import HttpResponse
from django.template import loader
from .models import Member

def members(request):
  mymembers = members.objects.all().values()
  template = loader.get_template('All_members.html')
  context = {
    'mymembers': mymembers,
  }
  return HttpResponse(template.render(context, request))