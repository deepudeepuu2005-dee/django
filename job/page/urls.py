from django.urls import path
from . import views

app_name = 'page'

urlpatterns = [
    path('', views.develop, name='develop'),
]
