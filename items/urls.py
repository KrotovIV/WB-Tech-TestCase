from django.urls import path
from .views import *

urlpatterns = [
    path('list/', ItemsListView.as_view()),
    path('create/', ItemsCreateView.as_view())
]
