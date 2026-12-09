# TeamSync360

Plataforma web de apoyo a la organización del trabajo académico colaborativo.

TeamSync360 busca facilitar la formación de equipos de trabajo, el seguimiento de actividades académicas y la identificación de oportunidades de mejora en el aprendizaje, mediante información organizada y recomendaciones de apoyo.

Este proyecto ha sido desarrollado como parte de un proyecto académico.

---

## 1. Tecnologías utilizadas

El proyecto utiliza las siguientes tecnologías:

| Tecnología | Uso |
|---|---|
| Python 3.12 | Lenguaje de programación del backend. |
| Django 6.1.3 | Framework web. |
| PostgreSQL | Sistema gestor de base de datos. |
| Docker | Ejecución de los servicios del proyecto. |
| Docker Compose | Administración de los contenedores. |
| HTML y CSS | Construcción de las interfaces web. |
| Visual Studio Code | Editor de código recomendado. |
| Git y GitHub | Control de versiones y alojamiento del repositorio. |

**Importante:** La aplicación utiliza Django Templates para renderizar las páginas web. No es necesario instalar Node.js, React, Angular ni Vue para ejecutar el proyecto.

---

# 2. Requisitos previos

Antes de comenzar, instala los siguientes programas.

## 2.1. Instalar Python

1. Ingresa a la página oficial:

   https://www.python.org/downloads/

2. Descarga Python 3.12 para Windows.
3. Ejecuta el instalador.
4. Durante la instalación, marca la opción:

   `Add Python to PATH`

5. Continúa con la instalación.

Para comprobar que Python se instaló correctamente, abre una terminal (CMD o PowerShell) y ejecuta:

```bash
python --version
```

Deberías obtener una versión de Python 3.12.x.

También comprueba que pip esté disponible:

```bash
python -m pip --version
```

## 2.2. Instalar Visual Studio Code

1. Ingresa a:

   https://code.visualstudio.com/

2. Descarga Visual Studio Code para Windows.
3. Ejecuta el instalador y completa la instalación.

Se recomienda instalar las siguientes extensiones:

- **Python**, de Microsoft.
- **Pylance**, de Microsoft.
- **Docker**, de Microsoft.

Las extensiones son útiles para editar código, detectar errores y trabajar con los contenedores.

## 2.3. Instalar Git

1. Ingresa a:

   https://git-scm.com/downloads/win

2. Descarga Git para Windows.
3. Ejecuta el instalador.
4. Puedes conservar las opciones predeterminadas.

Comprueba la instalación:

```bash
git --version
```

## 2.4. Instalar Docker Desktop

Docker permite ejecutar Django y PostgreSQL sin tener que configurar manualmente todos sus componentes en Windows.

1. Ingresa a:

   https://www.docker.com/products/docker-desktop/

2. Descarga Docker Desktop para Windows.
3. Ejecuta el instalador.
4. Si el instalador ofrece la opción de utilizar WSL 2, selecciona esa alternativa.
5. Reinicia Windows si el instalador lo solicita.
6. Abre Docker Desktop y espera a que indique que el motor de Docker está funcionando.

Si WSL 2 todavía no está instalado, abre PowerShell como administrador y ejecuta:

```powershell
wsl --install
```

**Reinicia el equipo cuando corresponda.**

Tras el reinicio, abre una CMD y comprueba que Docker esté funcionando:

```bash
docker --version
docker compose version
```

**Importante:** Docker Desktop debe estar abierto y ejecutándose antes de utilizar los comandos Docker.

---

# 3. Descargar el proyecto

Una vez instalados los programas anteriores, descarga el repositorio.

Abre CMD, PowerShell o la terminal de Visual Studio Code y ubícate en la carpeta donde deseas guardar el proyecto.

Por ejemplo:

```powershell
cd C:\GIT
```

Clona el repositorio:

```bash
git clone git@github.com:GiacomoMadrid/team-sync-360.git
```

Reemplaza `git@github.com:GiacomoMadrid/team-sync-360.git` por la dirección HTTPS del repositorio de GitHub.

Ingresa a la carpeta descargada:

```bash
cd team-sync-360
```

Abre el proyecto en Visual Studio Code:

```bash
code .
```

La estructura general del proyecto contiene, entre otros elementos:

```text
team-sync-360/
│
├── login/
├── cursos/
├── diagnosticos/
├── equipos/
├── apoyo/
├── tareas/
│
├── scripts/
│   └── seed_data_demo.py
│
├── templates/
│   ├── estudiante/
│   └── docente/
│
├── static/
│
├── teamsync/
│
├── manage.py
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env.example
└── README.md
```

La estructura puede contener otros archivos y directorios adicionales.

---

# 4. Configurar las variables de entorno (.env)

El proyecto utiliza variables de entorno para configurar aspectos como la conexión a PostgreSQL y los parámetros de ejecución.

En la raíz del proyecto encontrarás el archivo:

```text
.env.example
```

Este archivo contiene una plantilla de configuración.

Debes crear una copia llamada `.env`.

Puedes hacerlo desde PowerShell:

```powershell
Copy-Item .env.example .env
```

También puedes duplicar el archivo manualmente desde Visual Studio Code o el explorador de archivos.

La estructura debe quedar así:

```text
team-sync-360/
│
├── .env
├── .env.example
├── docker-compose.yml
└── ...
```

Abre `.env` y revisa las variables de configuración.

**No reemplaces los nombres de las variables ni inventes otras.** Conserva las variables definidas en `.env.example` y completa los valores que correspondan.

Consideraciones:

- Utiliza una contraseña para PostgreSQL.
- Revisa que los datos de conexión coincidan con la configuración de Docker Compose.
- No compartas el archivo `.env` públicamente.
- No subas contraseñas ni claves privadas a GitHub.
- El archivo `.env` debe permanecer excluido del repositorio mediante `.gitignore`.

---

# 5. Crear el entorno virtual de Python (opcional)

El proyecto se ejecuta mediante Docker, por lo que el entorno virtual local no es obligatorio para levantar la aplicación.

Sin embargo, se recomienda crearlo para que cada integrante pueda trabajar con Python desde Visual Studio Code, instalar herramientas de desarrollo y analizar el código.

Desde la raíz del proyecto ejecuta:

### 5.1. Instalar virtualenv

```bash
python -m pip install virtualenv
```

### 5.2. Crear el entorno virtual

```bash
python -m virtualenv venv
```

Esto creará una carpeta llamada `venv`.

### 5.3. Activar el entorno virtual

En CMD:

```cmd
.\venv\Scripts\activate
```

Cuando el entorno esté activo, la terminal mostrará algo similar a:

```text
(venv) C:\GIT\team-sync-360>
```

### 5.4. Instalar las dependencias

Con el entorno virtual activado:

```bash
python -m pip install --upgrade pip
```

Instala las dependencias del proyecto:

```bash
pip install -r requirements.txt
```

Esto instalará las bibliotecas Python declaradas en `requirements.txt`.

---

# 6. Construir los contenedores

Antes de iniciar la aplicación, asegúrate de que Docker Desktop esté abierto.

Desde la raíz del proyecto, donde se encuentra `docker-compose.yml`, ejecuta:

```bash
docker compose build
```

Este comando construye las imágenes necesarias para ejecutar los servicios.

Durante este proceso Docker puede descargar imágenes base y dependencias. Por ello, la primera construcción requiere conexión a Internet.

Espera a que termine correctamente.

---

# 7. Levantar los servicios

Para iniciar los contenedores ejecuta:

```bash
docker compose up -d
```

El parámetro `-d` permite ejecutar los servicios en segundo plano.

El proyecto utiliza principalmente:

- **web:** aplicación Django.
- **db:** base de datos PostgreSQL.

Comprueba que los contenedores estén funcionando:

```bash
docker compose ps
```

Los servicios deben aparecer con estado activo (`Up`).

Si necesitas revisar los mensajes de ejecución:

```bash
docker compose logs
```

Para consultar únicamente los registros de Django:

```bash
docker compose logs web
```

Para consultar los registros de PostgreSQL:

```bash
docker compose logs db
```

---

# 8. Aplicar las migraciones de la base de datos

Django utiliza migraciones para crear y actualizar la estructura de las tablas de PostgreSQL.

Después de levantar los contenedores, genera las migraciones mediante el comando:

```bash
docker compose exec web python manage.py makemigrations
```

Ahora, aplica las migraciones pendientes con el comando:

```bash
docker compose exec web python manage.py migrate
```

Si todo funciona correctamente, Django mostrará las operaciones aplicadas.

**Importante:** Las migraciones crean o modifican la estructura de la base de datos. No crean automáticamente los usuarios de demostración.

---

# 9. Crear el superadministrador

Para acceder al panel administrativo de Django es necesario contar con un superusuario.

Ejecuta:

```bash
docker compose exec web python scripts/seed_data.py
```

Este comando creará el superusuario con las credenciales. Las credenciales serán mostradas por la consola (correo y contraseña).

Para acceder al panel de administración de Django, ingresa al siguiente enlace (con el servicio levantado).

http://localhost:8000/admin/

**Importante:** Las credenciales mostradas son únicamente **PARA FINES EDUCATIVOS** y en un **ENTORNO CONTROLADO Y DE APRENDIZAJE**, no se recomiendan usar credenciales así de inseguras en entornos reales bajo ninguna circunstancia.

---

# 10. Cargar los datos de demostración (Seeds)

El proyecto incluye un script para generar usuarios de demostración.

Este script crea cuentas de docentes y estudiantes que permiten recorrer las interfaces de ambos perfiles sin tener que registrar manualmente cada usuario.

Ejecuta:

```bash
docker compose exec web python scripts/seed_data_demo.py
```

Espera a que finalice la ejecución.

El script está diseñado para evitar duplicar usuarios existentes cuando se ejecuta nuevamente.

## 10.1. Cuentas de docentes

| Correo electrónico | Contraseña |
|---|---|
| docente1@unmsm.edu.pe | Docente1234# |
| docente2@unmsm.edu.pe | Docente1234# |

## 10.2. Cuentas de estudiantes

Las cuentas de estudiantes siguen esta numeración:

| Correo electrónico | Contraseña |
|---|---|
| alum003@unmsm.edu.pe | Alumno1234# |
| alum004@unmsm.edu.pe | Alumno1234# |
| alum005@unmsm.edu.pe | Alumno1234# |
| alum006@unmsm.edu.pe | Alumno1234# |
| alum007@unmsm.edu.pe | Alumno1234# |
| alum008@unmsm.edu.pe | Alumno1234# |
| alum009@unmsm.edu.pe | Alumno1234# |
| alum0010@unmsm.edu.pe | Alumno1234# |
| alum0011@unmsm.edu.pe | Alumno1234# |
| alum0012@unmsm.edu.pe | Alumno1234# |

**Recomendación:** Utiliza las cuentas de demostración para explorar las interfaces de estudiante y docente.

---

# 11. Verificar la instalación

Antes de abrir el navegador, puedes comprobar que Django no detecte problemas de configuración.

Ejecuta:

```bash
docker compose exec web python manage.py check
```

Si todo está correctamente configurado, aparecerá:

```text
System check identified no issues (0 silenced).
```

Comprueba nuevamente que los contenedores estén activos:

```bash
docker compose ps
```

---

# 12. Iniciar sesión y utilizar TeamSync360

¡Listo! Si completaste correctamente los pasos anteriores, ya puedes ingresar a la aplicación.

Abre tu navegador y visita:

**http://localhost:8000/**

Desde la página principal podrás acceder a las opciones de inicio de sesión y registro.

Puedes utilizar las cuentas de demostración para recorrer los distintos espacios:

- **Estudiante:** permite visualizar el panel, perfil, cursos y equipos.
- **Docente:** permite visualizar el panel, cursos, diagnósticos y recomendaciones.
- **Superadministrador:** permite acceder al panel administrativo de Django desde `/admin/`.

---

# 13. Comandos útiles de Docker

Estos son algunos comandos que pueden resultar útiles durante el desarrollo.

| Comando | Descripción |
|---|---|
| `docker compose up -d` | Inicia los servicios. |
| `docker compose down` | Detiene y elimina los contenedores. |
| `docker compose ps` | Muestra el estado de los servicios. |
| `docker compose build` | Construye las imágenes. |
| `docker compose up -d --build` | Construye y levanta los servicios. |
| `docker compose logs` | Muestra los registros de los servicios. |
| `docker compose logs web` | Muestra los registros de Django. |
| `docker compose exec web python manage.py check` | Comprueba la configuración de Django. |
| `docker compose exec web python manage.py migrate` | Aplica las migraciones. |
| `docker compose exec web python manage.py createsuperuser` | Crea un superusuario. |
| `docker compose exec web python manage.py shell` | Abre la consola interactiva de Django. |

## 13.1. Detener el proyecto

Para detener los contenedores:

```bash
docker compose down
```

Esto detiene y elimina los contenedores, pero conserva los volúmenes de datos declarados en Docker Compose.

Cuando quieras volver a ejecutar el proyecto:

```bash
docker compose up -d
```

## 13.2. Actualizar el proyecto desde GitHub

Si hay nuevos cambios en el repositorio, ejecuta:

```bash
git pull
```

Después, reconstruye y levanta los servicios:

```bash
docker compose up -d --build
```

Finalmente, aplica las migraciones:

```bash
docker compose exec web python manage.py migrate
```

No es necesario volver a ejecutar las seeds en cada actualización.

Los usuarios y demás datos persistidos se conservan en el volumen de PostgreSQL mientras no se elimine dicho volumen.

## 13.3. Acceder a la consola de Django

Si necesitas consultar datos o realizar pruebas:

```bash
docker compose exec web python manage.py shell
```

Por ejemplo, para consultar los usuarios registrados:

```python
from login.models import Usuario

print(Usuario.objects.count())

print(
    list(
        Usuario.objects.values_list("email", flat=True)
    )
)
```

Para salir:

```python
exit()
```

---

# 14. Problemas frecuentes

## Error: Docker no está ejecutándose

**Posible causa:** Docker Desktop está cerrado o su motor todavía no ha terminado de iniciar.

**Solución:**

1. Abre Docker Desktop.
2. Espera a que termine de iniciar.
3. Vuelve a ejecutar:

```bash
docker compose up -d
```

## Error: No se puede conectar a PostgreSQL

**Posible causa:** El contenedor de PostgreSQL todavía no está disponible o las variables de conexión están incorrectas.

**Solución:**

Consulta el estado de los servicios:

```bash
docker compose ps
```

Revisa los registros:

```bash
docker compose logs db
```

Comprueba también las variables del archivo `.env`.

## Error: No se encuentra el archivo .env

**Posible causa:** No se creó el archivo a partir de `.env.example`.

**Solución:**

Desde la raíz del proyecto ejecuta:

```powershell
Copy-Item .env.example .env
```

Después completa los valores necesarios.

## Error: No se puede iniciar sesión con las cuentas de demostración

**Posible causa:** No se ejecutó la seed de usuarios o se está utilizando una base de datos diferente.

**Solución:**

Ejecuta:

```bash
docker compose exec web python -u scripts/seed_data_demo.py
```

Si el problema persiste, comprueba los usuarios existentes mediante la consola de Django.

## Error: TemplateDoesNotExist

**Posible causa:** Una plantilla no se encuentra en la ruta indicada por una vista o por una plantilla heredada.

**Solución:**

Comprueba que los archivos estén ubicados dentro de `templates/` y que las instrucciones `{% extends %}` utilicen la ruta correcta.

Por ejemplo:

```django
{% extends "estudiante/base_estudiante.html" %}
```

## Error: No se encuentra un módulo de Python

**Posible causa:** Las dependencias no se instalaron o la imagen de Docker no se reconstruyó después de modificar `requirements.txt`.

**Solución:**

```bash
docker compose up -d --build
```

Si estás trabajando directamente en tu entorno virtual local, comprueba que esté activado e instala las dependencias:

```bash
pip install -r requirements.txt
```

---

# 15. Consideraciones importantes

## Base de datos independiente por dispositivo

Cada integrante tendrá su propia instancia de PostgreSQL y sus propios datos locales.

Por ejemplo, si un integrante crea una cuenta en su computadora, esa cuenta no aparecerá automáticamente en la base de datos de otro integrante.

GitHub sincroniza el código del proyecto, no la información almacenada en PostgreSQL.

Por ello, cada integrante debe ejecutar las migraciones y las seeds al configurar el proyecto por primera vez.

## No eliminar los volúmenes de Docker

Evita ejecutar:

```bash
docker compose down -v
```

Este comando elimina también los volúmenes asociados al proyecto y puede provocar la pérdida de los datos almacenados en PostgreSQL.

Si solamente deseas detener la aplicación, utiliza:

```bash
docker compose down
```

## Funcionamiento sin Internet

Una vez descargadas las imágenes de Docker, instaladas las dependencias y construidos los contenedores, el proyecto puede ejecutarse sin conexión a Internet.

Sin embargo, los recursos externos (por ejemplo, fuentes o bibliotecas cargadas desde CDN) y cualquier servicio remoto no estarán disponibles sin conexión.

Se recomienda realizar una prueba sin Internet antes de una exposición o presentación.

## Alcance actual del prototipo

TeamSync360 es un prototipo académico.

La autenticación, el registro de usuarios y la gestión de sesiones utilizan Django y PostgreSQL.

En cambio, los cursos, equipos, tareas, diagnósticos, estadísticas y recomendaciones que aparecen en las interfaces son información meramente demostrativa. No representan todavía un sistema académico completo con persistencia de todos esos módulos. Sin embargo, la estructura del backend está construida para un futuro crecimiento de la app.

---

# 16. Orden resumido de instalación

Si ya tienes instalados Python, Git, Visual Studio Code y Docker Desktop, el procedimiento para preparar el proyecto se resume en:

```bash
# 1. Clonar el repositorio
git clone git@github.com:GiacomoMadrid/team-sync-360.git

# 2. Ingresar al proyecto
cd team-sync-360

# 3. Crear el archivo de variables de entorno
```

En PowerShell:

```powershell
Copy-Item .env.example .env
```

Completa el archivo `.env` antes de continuar.

Después:

```bash
# 4. Construir las imágenes
docker compose build

# 5. Levantar los contenedores
docker compose up -d

# 6. Generar migraciones
docker compose exec web python manage.py makemigrations

# 7. Aplicar migraciones
docker compose exec web python manage.py migrate

# 8. Crear el superadministrador
docker compose exec web python scripts/seed_data.py

# 9. Crear los usuarios de demostración
docker compose exec web python scripts/seed_data_demo.py

# 10. Comprobar la configuración
docker compose exec web python manage.py check
```

Finalmente, abre:

http://localhost:8000/

**¡Bienvenido a TeamSync360!**

```
# Para detener el servicio usaremos:

docker compose down
```