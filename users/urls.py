from django.urls import path
from .views import UsersRegistrationView

urlpatterns = [
    path('register/', UsersRegistrationView.as_view())
]
