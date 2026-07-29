from django.urls import path
from . import views


urlpatterns = [

    # Server URL opens Register page
    path("", views.signup, name="signup"),

    # Login page
    path("login/", views.login_view, name="login"),

    # Ecommerce Home
    path("home/", views.home, name="home"),

    # Logout
    path("logout/", views.logout_view, name="logout"),

]