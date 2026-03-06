from django.urls import path
from .views import UsersRegistrationView, UsersLoginView, UserProfileView

urlpatterns = [
    path('register/', UsersRegistrationView.as_view()),
    path('login/', UsersLoginView.as_view()),
    path('profile/', UserProfileView.as_view()),
]
