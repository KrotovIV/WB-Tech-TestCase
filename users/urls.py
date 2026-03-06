from django.urls import path
from .views import TestUsersView

urlpatterns = [
    path('users/', TestUsersView.as_view())
]
