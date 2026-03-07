from django.urls import path
from .views import *

urlpatterns = [
    path('list/', ItemsListView.as_view()),
    path('create/', ItemsCreateView.as_view()),
    path('update/', ItemsUpdateView.as_view()),
    path('delete/', ItemsDeleteView.as_view()),
]
