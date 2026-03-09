from django.urls import path
from .views import *

app_name = 'items'

urlpatterns = [
    path('list/', ItemsListView.as_view(), name='list'),
    path('create/', ItemsCreateView.as_view(), name='create'),
    path('update/', ItemsUpdateView.as_view(), name='update'),
    path('delete/', ItemsDeleteView.as_view(), name='delete'),
]
