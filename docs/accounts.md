# Módulo `accounts`

Responsable de los usuarios internos de LibrePago y de su autenticación mediante JWT.

## Modelo `User`

Extiende `AbstractUser` de Django y reemplaza `first_name`/`last_name` por `full_name`.

| Campo | Tipo | Reglas |
|---|---|---|
| `username` | `CharField` | Obligatorio y único (heredado de `AbstractUser`). |
| `full_name` | `CharField(max_length=255)` | Obligatorio. |
| `email` | `EmailField` | Obligatorio y no único. |
| `password` | `CharField` | Se almacena con hash de Django. |
| `is_active` | `BooleanField` | Activo por defecto. |
| `is_staff` | `BooleanField` | `False` por defecto. Los usuarios creados por `register/` se crean con `True`. |
| `is_superuser` | `BooleanField` | `False` por defecto. Solo `createsuperuser` o un superusuario lo asignan. |

`AUTH_USER_MODEL = "accounts.User"`.

## Autenticación

Se utiliza `djangorestframework-simplejwt` con `username` y `password`.

- `JWTAuthentication` es la autenticación por defecto de DRF.
- El permiso por defecto de DRF es `IsAuthenticated`.
- Los tokens se envían en la cabecera `Authorization: Bearer <access>`.

## Endpoints

Todos los endpoints se exponen bajo el prefijo `/auth/`.

### `POST /auth/register/`

Crea un usuario interno. **Exclusivo para superusuarios autenticados.**

Permiso: `IsSuperUser`.

Campos de entrada:

| Campo | Obligatorio | Descripción |
|---|---|---|
| `username` | Sí | Nombre de usuario único. |
| `full_name` | Sí | Nombre completo. |
| `email` | Sí | Correo electrónico (no único). |
| `password` | Sí | Contraseña; se validan las reglas de `AUTH_PASSWORD_VALIDATORS`. |
| `confirm_password` | Sí | Debe coincidir con `password`. |

Comportamiento:

- El usuario se crea siempre con `is_staff=True` e `is_superuser=False`.
- Si la petición incluye `is_staff` o `is_superuser`, esos valores se ignoran.
- No se asignan grupos ni permisos automáticamente.
- La respuesta no incluye `password` ni `confirm_password`.

Respuesta `201 Created`:

```json
{
  "id": 2,
  "username": "nuevo_admin",
  "full_name": "Nuevo Admin",
  "email": "nuevo@example.com"
}
```

Errores:

- `400 Bad Request`: datos inválidos, contraseñas distintas, contraseña débil o usuario duplicado.
- `401 Unauthorized`: petición sin autenticación.
- `403 Forbidden`: usuario autenticado que no es superusuario.

### `POST /auth/login/`

Autentica con `username` y `password` y devuelve los tokens JWT.

```json
{
  "username": "nuevo_admin",
  "password": "ClaveSegura123!"
}
```

Respuesta `200 OK`:

```json
{
  "refresh": "<refresh_token>",
  "access": "<access_token>"
}
```

Credenciales inválidas: `401 Unauthorized`.

### `POST /auth/token/refresh/`

Renueva el token de acceso a partir del token de refresco.

```json
{
  "refresh": "<refresh_token>"
}
```

Respuesta `200 OK`:

```json
{
  "access": "<nuevo_access_token>"
}
```

## Permisos

Las clases reutilizables están en `accounts.permissions`:

- `IsStaff`: permite únicamente a usuarios autenticados con `is_staff=True`. Destinada a futuros endpoints administrativos de LibrePago.
- `IsSuperUser`: permite únicamente a usuarios autenticados con `is_superuser=True`. Se usa en `register/`.

Reglas de administración de usuarios:

- Solo los superusuarios pueden crear, modificar, eliminar o consultar usuarios desde Django Admin.
- Los usuarios staff no pueden gestionar usuarios desde Django Admin, ni siquiera su propio usuario.
- Solo los superusuarios pueden gestionar privilegios (`is_staff`, `is_superuser`, grupos y permisos) desde Django Admin.
- Los usuarios creados con `python manage.py createsuperuser` son superusuarios.
- Los usuarios creados desde `register/` o desde Django Admin por un superusuario son staff por defecto, salvo que el superusuario marque `is_superuser` en Django Admin.

## Pruebas

Las pruebas del módulo están en `backend/accounts/tests/`:

- `test_models.py`: modelo y campos obligatorios.
- `test_serializers.py`: validaciones y protección contra escalamiento de privilegios.
- `test_permissions.py`: clases `IsStaff` e `IsSuperUser`.
- `test_views.py`: registro, login, refresh y control de acceso.
- `test_admin.py`: permisos y formularios de Django Admin.

Ejecución (desde `backend/`, con `SECRET_KEY` configurada en el entorno o en `.env`):

```bash
pytest accounts
```
