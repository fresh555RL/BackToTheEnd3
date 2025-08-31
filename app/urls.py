from  django.urls import path
from . import views


urlpatterns = [
    path("", views.home, name = "home"),
    path("list", views.list, name="list"),
    path("login", views.sign_up, name="login"),
    path("registration", views.registry, name="registry"),
    path("profile", views.profile,name="profile"),
    path("logout", views.logout_view, name = "logout")
]