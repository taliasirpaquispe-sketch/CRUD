Proyecto Django básico (CRUD) listo para usar en Visual Studio Code.

Instrucciones rápidas:

1. Abrir VS Code y abrir la carpeta del proyecto (la carpeta raíz contiene manage.py).
2. Crear un entorno virtual (recomendado) y activarlo:
   - Windows (PowerShell):
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
   - Windows (cmd):
     python -m venv .venv
     .\.venv\Scripts\activate
   - Linux / macOS:
     python3 -m venv .venv
     source .venv/bin/activate

3. Instalar dependencias:
   pip install -r requirements.txt

4. Aplicar migraciones:
   python manage.py migrate

5. (Opcional) Crear superusuario para acceder al admin:
   python manage.py createsuperuser

6. Ejecutar servidor de desarrollo:
   python manage.py runserver

7. Abrir en el navegador:
   http://127.0.0.1:8000/

Estructura:
- manage.py
- mi_proyecto/ (settings, urls, wsgi, asgi)
- core/ (app con modelo Item y vistas CRUD)
- templates/ (plantillas Bootstrap)
- static/ (assets)
- requirements.txt

Observaciones:
- El proyecto usa sqlite3 por defecto, no necesita configuración de base de datos.
- Si prefieres MySQL o Postgres, actualiza mi_proyecto/settings.py y .env según corresponda.


---
## API REST (Django REST Framework)
- Endpoints disponibles:
  - /api/items/  (CRUD items)
  - /api/users/  (lectura solo admin)
- Para acceder a las APIs protegidas que requieren autenticación, crea un superusuario y usa el token o sesión.

## React frontend (carpeta `frontend/`)
- Aplicación React simple incluida como scaffold. Para instalar y ejecutar (requiere Node.js):
  ```bash
  cd frontend
  npm install
  npm start
  ```
- El frontend hace peticiones a `/api/items/` para listar/crear items.

## Tests
- Ejecutar tests con:
  ```bash
  python manage.py test
  ```

## Documentación
- Se incluye la guía adjunta proporcionada por el usuario en `docs/GuíaLaravelPrimer Proyecto.pdf`.
