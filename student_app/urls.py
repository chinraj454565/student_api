from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import StudentView, StudentFormView
from rest_framework.authtoken.views import obtain_auth_token

route=DefaultRouter()
route.register("studentapi", StudentView, basename="studentapi")

urlpatterns = [
    path("", include(route.urls)),
    path("studentform/", StudentFormView.as_view(), name="jinja"),
    path("token/generate/", obtain_auth_token, name="token-genearate"),
]











