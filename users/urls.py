from django.urls import path
from .views import UsersRegistrationView, UsersLoginView

urlpatterns = [
    path('register/', UsersRegistrationView.as_view()),
    path('login/', UsersLoginView.as_view())
]
