from django.urls import path
from . import views
urlpatterns=[
    path("",views.Member,name="Member"),
    path('Details/<int:id>', views.details, name='Details')
]