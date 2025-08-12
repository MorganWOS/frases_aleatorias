from django.urls import path
from . import views

app_name = 'frases'

urlpatterns = [
    path('', views.frase),
]
