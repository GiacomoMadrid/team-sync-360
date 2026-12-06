from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms_web import RegistroForm


def _url_inicio(usuario):
    return "inicio_docente" if usuario.es_docente else "inicio_estudiante"


def landing(request):
    """Página pública de presentación del proyecto."""
    return render(request, "landing.html")


def login_web(request):
    """Inicio de sesión web mediante sesiones Django."""
    if request.user.is_authenticated:
        return redirect(_url_inicio(request.user))

    siguiente = request.POST.get("next") or request.GET.get("next", "")

    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        password = request.POST.get("password", "")
        usuario = authenticate(request, email=email, password=password)

        if usuario is not None and usuario.is_active:
            login(request, usuario)

            if siguiente and url_has_allowed_host_and_scheme(
                siguiente,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(siguiente)

            return redirect(_url_inicio(usuario))

        messages.error(request, "Correo electrónico o contraseña incorrectos.")

    return render(request, "login.html", {"next": siguiente})


def registro_web(request):
    """Registra una cuenta de estudiante y exige el consentimiento."""
    if request.user.is_authenticated:
        return redirect(_url_inicio(request.user))

    form = RegistroForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        usuario = form.crear_usuario()
        login(request, usuario, backend="django.contrib.auth.backends.ModelBackend")
        messages.success(request, "Tu cuenta fue creada correctamente.")
        return redirect(_url_inicio(usuario))

    return render(request, "registro.html", {"form": form})


@login_required(login_url="web_login")
def inicio_estudiante(request):
    if request.user.es_docente:
        return redirect("inicio_docente")

    # Información de demostración: no procede de módulos funcionales.
    contexto = {
        "cursos": [
            {"nombre": "Física I", "codigo": "FIS-101", "progreso": 72, "estado": "En curso", "color": "blue"},
            {"nombre": "Matemática Básica", "codigo": "MAT-100", "progreso": 54, "estado": "En curso", "color": "teal"},
            {"nombre": "Introducción a la Programación", "codigo": "INF-102", "progreso": 88, "estado": "En curso", "color": "coral"},
        ],
        "tareas_pendientes": [
            {"titulo": "Resolver práctica de vectores", "curso": "Física I", "fecha": "Mañana"},
            {"titulo": "Avance del proyecto grupal", "curso": "Introducción a la Programación", "fecha": "12 dic."},
            {"titulo": "Repasar funciones", "curso": "Matemática Básica", "fecha": "15 dic."},
        ],
        "equipo": {"nombre": "Equipo Delta", "integrantes": 4, "compatibilidad": 92},
    }
    return render(request, "estudiante/inicio.html", contexto)


@login_required(login_url="web_login")
def inicio_docente(request):
    if not request.user.es_docente:
        return redirect("inicio_estudiante")

    # Información de demostración: no procede de módulos funcionales.
    contexto = {
        "resumen": {"cursos": 3, "estudiantes": 86, "diagnosticos": 2, "alertas": 2},
        "cursos": [
            {"nombre": "Física I", "codigo": "FIS-101", "estudiantes": 32, "participacion": 84, "atencion": "Revisar vectores"},
            {"nombre": "Matemática Básica", "codigo": "MAT-100", "estudiantes": 28, "participacion": 76, "atencion": "Revisar funciones"},
            {"nombre": "Introducción a la Programación", "codigo": "INF-102", "estudiantes": 26, "participacion": 91, "atencion": "Sin alertas destacadas"},
        ],
        "temas": [
            {"nombre": "Gráficas", "porcentaje": 30, "estado": "Requiere atención", "color": "coral"},
            {"nombre": "Vectores", "porcentaje": 38, "estado": "Requiere atención", "color": "coral"},
            {"nombre": "Trigonometría", "porcentaje": 64, "estado": "En seguimiento", "color": "blue"},
            {"nombre": "Operaciones", "porcentaje": 86, "estado": "Buen resultado", "color": "teal"},
        ],
    }
    return render(request, "docente/inicio.html", contexto)


@login_required(login_url="web_login")
@require_POST
def logout_web(request):
    logout(request)
    return redirect("web_login")
