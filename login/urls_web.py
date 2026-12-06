from django.urls import path
from . import web_views

urlpatterns = [
    path("", web_views.landing, name="landing"),
    path("login/", web_views.login_web, name="web_login"),
    path("registro/", web_views.registro_web, name="web_registro"),
    path("inicio/estudiante/", web_views.inicio_estudiante, name="inicio_estudiante"),
    path("inicio/docente/", web_views.inicio_docente, name="inicio_docente"),
    path("logout/", web_views.logout_web, name="web_logout"),
]
