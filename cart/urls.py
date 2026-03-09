from django.urls import path
from .views import *

app_name = 'cart'

urlpatterns = [
    path('add/', AddItemView.as_view(), name='add'),
    path('update/', UpdateCartItemView.as_view(), name='update'),
    path('remove/', RemoveItemView.as_view(), name='remove'),
    path('clear/', ClearCartView.as_view(), name='clear'),
    path('', CartListView.as_view(), name='list'),
]
