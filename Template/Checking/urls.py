from django.urls import path
from . import views

urlpatterns = [
    path('', views.Books_view, name='Books_list'),  # or any other view
]
