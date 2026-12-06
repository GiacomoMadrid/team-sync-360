import os
import sys

print("[1] Iniciando script...", flush=True)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

print(f"[2] BASE_DIR: {BASE_DIR}", flush=True)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "teamsync.settings")

import django

django.setup()

print("[3] Django inicializado correctamente", flush=True)

from login.models import Usuario

print("[4] Modelo Usuario importado correctamente", flush=True)
print(f"[5] Usuarios actuales: {Usuario.objects.count()}", flush=True)

from django.db import transaction

DOCENTES = [
    {
        "nombres": "María Fernanda",
        "apellido_p": "García",
        "apellido_m": "Torres",
        "email": "docente1@unmsm.edu.pe",
    },
    {
        "nombres": "Carlos Alberto",
        "apellido_p": "Mendoza",
        "apellido_m": "Rojas",
        "email": "docente2@unmsm.edu.pe",
    },
]

ESTUDIANTES = [
    ("Ana Lucía", "Ramírez", "Flores"),
    ("Diego Alejandro", "Castillo", "Vargas"),
    ("Valeria", "Fernández", "Paredes"),
    ("Sebastián", "Torres", "Guzmán"),
    ("Camila", "Herrera", "Salazar"),
    ("Mateo", "Vásquez", "Reyes"),
    ("Luciana", "Morales", "Cárdenas"),
    ("Gabriel", "Rojas", "Medina"),
    ("Daniela", "Sánchez", "Ponce"),
    ("Andrés", "Navarro", "Campos"),
]


def crear_usuario(datos, password, es_docente):
    email = datos["email"]

    usuario = Usuario.objects.filter(email=email).first()

    if usuario:
        if usuario.is_superuser:
            print(f"Se omitió {email}: es superusuario.")
            return False

        usuario.es_docente = es_docente
        usuario.save()

        print(f"Ya existía: {email}")
        return False

    Usuario.objects.create_user(
        nombres=datos["nombres"],
        apellido_p=datos["apellido_p"],
        apellido_m=datos["apellido_m"],
        email=email,
        password=password,
    )

    if es_docente:
        usuario = Usuario.objects.get(email=email)
        usuario.es_docente = True
        usuario.save()

    print(f"Creado: {email}")
    return True


@transaction.atomic
def main():
    creados = 0
    existentes = 0

    for docente in DOCENTES:
        if crear_usuario(docente, "Docente1234#", True):
            creados += 1
        else:
            existentes += 1

    for i, estudiante in enumerate(ESTUDIANTES, start=3):
        nombres, apellido_p, apellido_m = estudiante

        datos = {
            "nombres": nombres,
            "apellido_p": apellido_p,
            "apellido_m": apellido_m,
            "email": f"alum00{i}@unmsm.edu.pe",
        }

        if crear_usuario(datos, "Alumno1234#", False):
            creados += 1
        else:
            existentes += 1

    print("\nCarga de datos de demostración finalizada.")
    print(f"Usuarios creados: {creados}")
    print(f"Usuarios existentes: {existentes}")


if __name__ == "__main__":
    main()
