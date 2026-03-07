from django.urls import path
from .views import *

urlpatterns = [
    path('add/', AddItemView.as_view()),
]
