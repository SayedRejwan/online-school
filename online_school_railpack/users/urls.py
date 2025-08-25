from django.urls import path
from .views import RegisterView, VerifyEmailView, LogoutView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView
urlpatterns=[
 path('register/', RegisterView.as_view()),
 path('verify-email/', VerifyEmailView.as_view()),
 path('jwt/create/', TokenObtainPairView.as_view()),
 path('jwt/refresh/', TokenRefreshView.as_view()),
 path('jwt/verify/', TokenVerifyView.as_view()),
 path('logout/', LogoutView.as_view()),
]
