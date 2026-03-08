from django.urls import path
from .views import *

urlpatterns = [
    path('add/', AddItemView.as_view()),
    path('update/', UpdateCartItemView.as_view()),
    path('remove/', RemoveItemView.as_view()),
    path('clear/', ClearCartView.as_view()),
    path('', CartListView.as_view()),  # /cart/
]
