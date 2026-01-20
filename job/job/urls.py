from django.urls import path, include
from visitor import views

urlpatterns = [
    path('', views.form_page, name='form'),
    path('result/', views.result_page, name='result'),
    path('page/', include('page.urls')),
    path("movies/", include("movies.urls")),
]

