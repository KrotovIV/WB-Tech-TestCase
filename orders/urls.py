from django.urls import path
from .views import *

app_name = 'orders'

urlpatterns = [
    path('create/', CreateOrderView.as_view(), name='create'),
    path('list/', OrderListView.as_view(), name='list'),
]
