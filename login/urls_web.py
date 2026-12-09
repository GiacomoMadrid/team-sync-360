from django.urls import path
from . import web_views

urlpatterns = [
    path("", web_views.landing, name="landing"),

    # Login
    path("login/", web_views.login_web, name="web_login"),
    path("registro/", web_views.registro_web, name="web_registro"),
    path("inicio/estudiante/", web_views.inicio_estudiante, name="inicio_estudiante"),
    path("inicio/docente/", web_views.inicio_docente, name="inicio_docente"),

    # Estudiante
    path("estudiante/perfil/", web_views.perfil_estudiante, name="estudiante_perfil"),
    path("estudiante/cursos/", web_views.cursos_estudiante, name="estudiante_cursos"),
    path("estudiante/equipos/", web_views.equipos_estudiante, name="estudiante_equipos"),
    path("estudiante/equipos/<slug:equipo_id>/", web_views.detalle_equipo_estudiante, name="estudiante_detalle_equipo"),

    # Docente
    path("docente/cursos/", web_views.cursos_docente, name="docente_cursos"),
    path("docente/diagnosticos/", web_views.diagnosticos_docente, name="docente_diagnosticos"),
    path("docente/recomendaciones/", web_views.recomendaciones_docente, name="docente_recomendaciones"),

    # Logout
    path("logout/", web_views.logout_web, name="web_logout"),
]
