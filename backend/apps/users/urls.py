from django.urls import path

from .views import CurrentUserView, LoginView, RefreshTokenView, UserRegistrationView

urlpatterns = [
    path("auth/register/", UserRegistrationView.as_view(), name="user-register"),
    path("auth/login/", LoginView.as_view(), name="token_obtain_pair"),
    path("auth/refresh/", RefreshTokenView.as_view(), name="token_refresh"),
    path("auth/me/", CurrentUserView.as_view(), name="current-user"),
]
