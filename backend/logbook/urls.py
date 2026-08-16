from django.contrib.auth import views as auth_views
from django.urls import path

from .views import dashboard, health_check, signup

urlpatterns = [
    path("health/", health_check, name="health_check"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="login"), name="logout"),
    path("signup/", signup, name="signup"),
    path("dashboard/", dashboard, name="dashboard"),
]
