from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('register/', UsersRegistrationView.as_view()),
    path('login/', UsersLoginView.as_view()),
    path('profile/', UserProfileView.as_view()),
    path('logout/', UsersLogoutView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('balance/topup/', TransactionView.as_view())
]
