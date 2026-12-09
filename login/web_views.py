from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms_web import RegistroForm


def _url_inicio(usuario):
    return "inicio_docente" if usuario.es_docente else "inicio_estudiante"


def _solo_estudiante(request):
    if request.user.es_docente:
        return redirect("inicio_docente")
    return None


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

    contexto = {
        "active": "inicio",
        "breadcrumb": "Inicio",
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
def perfil_estudiante(request):
    respuesta = _solo_estudiante(request)
    if respuesta:
        return respuesta

    if request.method == "POST":
        messages.info(
            request,
            "Esta es una vista de demostración. Los cambios del perfil todavía no se guardan en la base de datos.",
        )

    usuario = request.user
    nombre_completo = " ".join(
        parte for parte in [
            getattr(usuario, "nombres", ""),
            getattr(usuario, "apellido_p", ""),
            getattr(usuario, "apellido_m", ""),
        ] if parte
    ).strip()

    contexto = {
        "active": "perfil",
        "breadcrumb": "Mi perfil",
        "nombre_completo": nombre_completo or usuario.email,
        "habilidades": [
            {"nombre": "Cálculo", "nivel": "Intermedio"},
            {"nombre": "Programación", "nivel": "Avanzado"},
            {"nombre": "Comunicación", "nivel": "Intermedio"},
            {"nombre": "Análisis de datos", "nivel": "Básico"},
        ],
        "dias": [
            {"nombre": "Lunes", "bloques": ["Mañana", "Tarde"]},
            {"nombre": "Martes", "bloques": ["Tarde", "Noche"]},
            {"nombre": "Miércoles", "bloques": ["Mañana"]},
            {"nombre": "Jueves", "bloques": ["Tarde"]},
            {"nombre": "Viernes", "bloques": ["Mañana", "Noche"]},
            {"nombre": "Sábado", "bloques": ["Mañana"]},
            {"nombre": "Domingo", "bloques": []},
        ],
    }
    return render(request, "estudiante/perfil.html", contexto)


@login_required(login_url="web_login")
def cursos_estudiante(request):
    respuesta = _solo_estudiante(request)
    if respuesta:
        return respuesta

    contexto = {
        "active": "cursos",
        "breadcrumb": "Mis cursos",
        "cursos": [
            {
                "nombre": "Física I", "codigo": "FIS-101",
                "docente": "Dr. Carlos Mendoza", "seccion": "Sección 2",
                "descripcion": "Fundamentos de mecánica, vectores y representación gráfica.",
                "progreso": 72, "estado": "En curso", "color": "blue",
                "temas": 8, "tareas": 3,
            },
            {
                "nombre": "Matemática Básica", "codigo": "MAT-100",
                "docente": "Mg. Andrea Salazar", "seccion": "Sección 1",
                "descripcion": "Repaso de funciones, operaciones y herramientas matemáticas.",
                "progreso": 54, "estado": "En curso", "color": "teal",
                "temas": 6, "tareas": 2,
            },
            {
                "nombre": "Introducción a la Programación", "codigo": "INF-102",
                "docente": "Ing. Luis Ramírez", "seccion": "Sección 3",
                "descripcion": "Resolución de problemas, algoritmos y fundamentos de programación.",
                "progreso": 88, "estado": "En curso", "color": "coral",
                "temas": 10, "tareas": 1,
            },
        ],
        "invitaciones": [
            {"curso": "Base de Datos I", "docente": "Mg. Patricia Rojas", "codigo": "BD-201"}
        ],
    }
    return render(request, "estudiante/cursos.html", contexto)


@login_required(login_url="web_login")
def equipos_estudiante(request):
    respuesta = _solo_estudiante(request)
    if respuesta:
        return respuesta

    contexto = {
        "active": "equipos",
        "breadcrumb": "Mis equipos",
        "equipos": [
            {
                "id": "delta", "nombre": "Equipo Delta", "curso": "Física I",
                "codigo": "FIS-101", "integrantes": 4, "compatibilidad": 92,
                "estado": "Equipo actual", "tipo": "actual",
                "descripcion": "Equipo de trabajo para el proyecto de aplicación de vectores.",
                "miembros": ["Tú", "Ana Torres", "Luis García", "Rosa Medina"],
                "razones": ["Coincidencia de horarios", "Fortalezas complementarias", "Disponibilidad equilibrada"],
            },
            {
                "id": "propuesta-a", "nombre": "Propuesta A", "curso": "Matemática Básica",
                "codigo": "MAT-100", "integrantes": 4, "compatibilidad": 87,
                "estado": "Pendiente de revisión", "tipo": "propuesta",
                "descripcion": "Alternativa sugerida considerando disponibilidad y habilidades declaradas.",
                "miembros": ["Tú", "Marco Díaz", "Lucía Vega", "Pedro León"],
                "razones": ["Coincidencia parcial de horarios", "Cobertura variada de habilidades", "Carga de disponibilidad similar"],
            },
        ],
    }
    return render(request, "estudiante/equipos.html", contexto)


@login_required(login_url="web_login")
def detalle_equipo_estudiante(request, equipo_id):
    respuesta = _solo_estudiante(request)
    if respuesta:
        return respuesta

    equipos = {
        "delta": {
            "id": "delta", "nombre": "Equipo Delta", "curso": "Física I",
            "codigo": "FIS-101", "compatibilidad": 92,
            "descripcion": "Proyecto colaborativo: aplicación de vectores a situaciones de movimiento.",
            "miembros": [
                {"nombre": "Tú", "rol": "Integrante", "iniciales": "TU", "color": "teal"},
                {"nombre": "Ana Torres", "rol": "Integrante", "iniciales": "AT", "color": "blue"},
                {"nombre": "Luis García", "rol": "Coordinador", "iniciales": "LG", "color": "coral"},
                {"nombre": "Rosa Medina", "rol": "Integrante", "iniciales": "RM", "color": "teal"},
            ],
            "tareas": [
                {"titulo": "Investigar aplicaciones de vectores", "responsable": "Ana Torres", "fecha": "10 dic. 2026", "estado": "Completada", "clase": "done"},
                {"titulo": "Desarrollar ejemplos de descomposición", "responsable": "Tú", "fecha": "12 dic. 2026", "estado": "En progreso", "clase": "progress"},
                {"titulo": "Preparar presentación del proyecto", "responsable": "Luis García", "fecha": "15 dic. 2026", "estado": "Pendiente", "clase": "pending"},
                {"titulo": "Revisar y consolidar el informe", "responsable": "Rosa Medina", "fecha": "17 dic. 2026", "estado": "Pendiente", "clase": "pending"},
            ],
        }
    }
    equipo = equipos.get(equipo_id)
    if not equipo:
        messages.error(request, "No se encontró el equipo solicitado.")
        return redirect("estudiante_equipos")

    if request.method == "POST":
        messages.info(
            request,
            "La gestión de tareas es una interacción demostrativa. Los cambios todavía no se persisten.",
        )

    return render(request, "estudiante/detalle_equipo.html", {"equipo": equipo})


@login_required(login_url="web_login")
def inicio_docente(request):
    if not request.user.es_docente:
        return redirect("inicio_estudiante")

    contexto = {
    "active": "inicio",
    "breadcrumb": "Inicio",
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
