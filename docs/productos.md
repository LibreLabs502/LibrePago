# Módulo `productos`

Responsable de registrar los productos conectados a LibrePago y la información necesaria para identificarlos y comunicarse con su API.

La administración de productos se realiza exclusivamente mediante la API para el frontend de LibrePago. `Producto` no está registrado en Django Admin.

## Modelo `Producto`

| Campo | Tipo | Reglas |
|---|---|---|
| `nombre` | `CharField(max_length=100)` | Obligatorio y único. |
| `codigo` | `SlugField(max_length=100)` | Único, generado automáticamente, no editable y estable. |
| `descripcion` | `TextField` | Opcional; vacío por defecto. |
| `url_base` | `URLField` | Opcional; vacío por defecto. |
| `activo` | `BooleanField` | `True` por defecto. |
| `creado_en` | `DateTimeField` | Se asigna automáticamente al crear. |
| `actualizado_en` | `DateTimeField` | Se actualiza automáticamente al guardar. |

### Generación de `codigo`

- Se genera automáticamente a partir de `nombre` usando `slugify`.
- Ejemplo: `nombre="Libre Drop"` genera `codigo="libre-drop"`.
- Si el código ya existe, se añade un sufijo numérico (`-2`, `-3`, etc.).
- Una vez creado el producto, el código no cambia aunque se modifique `nombre`.
- Si `nombre` no contiene caracteres válidos para generar un slug, la validación falla con un error en `nombre`.

## API de productos

Prefijo: `/productos/`.

Autenticación: JWT en `Authorization: Bearer <access>`.

| Método | URL | Descripción | Permiso |
|---|---|---|---|
| `GET` | `/productos/` | Listar productos. | Staff o superusuario |
| `POST` | `/productos/` | Crear producto. | Staff o superusuario |
| `GET` | `/productos/<id>/` | Consultar producto. | Staff o superusuario |
| `PUT` | `/productos/<id>/` | Editar producto completamente. | Staff o superusuario |
| `PATCH` | `/productos/<id>/` | Editar producto parcialmente. | Staff o superusuario |
| `POST` | `/productos/<id>/desactivar/` | Desactivar producto (`activo=False`). | Staff o superusuario |
| `DELETE` | `/productos/<id>/` | Eliminar producto. | Solo superusuario |

Errores de acceso:

- Sin autenticación: `401 Unauthorized`.
- Usuario autenticado sin `is_staff` ni `is_superuser`: `403 Forbidden`.
- Staff intentando eliminar: `403 Forbidden`.

### Campos del serializer

- Editables en creación/edición: `nombre`, `descripcion`, `url_base`.
- Solo lectura: `id`, `codigo`, `activo`, `creado_en`, `actualizado_en`.
- `codigo` se ignora si se envía en la petición.
- `activo` solo cambia mediante la acción `desactivar/`.

### Crear producto

`POST /productos/`

```json
{
  "nombre": "Libre Drop",
  "descripcion": "Producto de LibreLabs",
  "url_base": "https://drop.example.com"
}
```

Respuesta `201 Created`:

```json
{
  "id": 1,
  "nombre": "Libre Drop",
  "codigo": "libre-drop",
  "descripcion": "Producto de LibreLabs",
  "url_base": "https://drop.example.com",
  "activo": true,
  "creado_en": "2026-12-30T00:00:00Z",
  "actualizado_en": "2026-12-30T00:00:00Z"
}
```

### Editar producto

`PUT /productos/<id>/` o `PATCH /productos/<id>/`

Acepta los mismos campos editables: `nombre`, `descripcion`, `url_base`. Cambiar `nombre` no modifica `codigo`.

### Desactivar producto

`POST /productos/<id>/desactivar/`

Establece `activo=False` y devuelve el producto actualizado. Es idempotente.

### Eliminar producto

`DELETE /productos/<id>/`

Exclusivo para superusuarios. Respuesta `204 No Content`.

## Alcance actual

- No se incluye todavía la consulta de pagos pendientes de un producto.
- No se incluye todavía la protección de eliminación por pagos u otros registros asociados.
- Ambas se añadirán cuando se implemente el modelo `Pago` en la aplicación `pagos`.
- No se definen credenciales de productos ni URLs o endpoints de notificación.

## Pruebas

Las pruebas están en `backend/productos/tests/`:

- `test_models.py`: generación y estabilidad de `codigo`, colisiones, unicidad de `nombre` y valores por defecto.
- `test_serializers.py`: validaciones, `codigo` de solo lectura y `activo` no editable.
- `test_permissions.py`: acceso por roles (anónimo, usuario normal, staff y superusuario).
- `test_views.py`: listado, consulta, creación, edición, desactivación y eliminación.

Ejecución (desde `backend/`):

```bash
pytest productos
```
