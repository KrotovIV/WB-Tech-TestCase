from django.urls import path
from .views import TestUsersView, UsersRegistrationView

urlpatterns = [
    path('users/', TestUsersView.as_view()),
    path('register/', UsersRegistrationView.as_view())
]
