# Cloudinary

LibrePago utiliza Cloudinary para almacenar y optimizar las imágenes de comprobantes de pago.

## Dependencia

El SDK oficial está fijado en `backend/requirements.txt`:

```text
cloudinary==1.49.0
```

## Variables de entorno

Configurar en `backend/.env` (no se versiona):

```env
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
```

Los valores se obtienen desde el panel de Cloudinary. No deben escribirse en el código ni en la documentación.

`backend/.env.example` contiene las mismas claves vacías como referencia.

## Configuración

`backend/config/cloudinary.py` define `configure_cloudinary()`, que se ejecuta al cargar `backend/config/settings.py`:

- Lee las tres variables de entorno.
- Configura el SDK con `secure=True` para generar URLs HTTPS.

En `settings.py` también se define:

```python
CLOUDINARY_COMPROBANTE_TRANSFORMATION = {
    "width": 1600,
    "crop": "limit",
    "quality": "auto",
    "fetch_format": "auto",
}
```

Esto aplica al generar la URL de entrega:

- Ancho máximo de 1600 px sin recortar la imagen (`crop="limit"`).
- Compresión automática (`quality="auto"`).
- Formato moderno automático según el navegador (`fetch_format="auto"`).

## Helper de URL optimizada

`backend/pagos/utils.py` expone:

```python
build_optimized_image_url(public_id)
```

La función toma la transformación configurada y devuelve la URL HTTPS optimizada de Cloudinary. Se utilizará al serializar el comprobante cuando se implemente el modelo `Pago`.

## Alcance actual

- No se implementó todavía el modelo `Pago` ni la carga de comprobantes.
- No se definieron validaciones de formato o tamaño de archivo.
- Las pruebas de esta configuración no realizan peticiones reales a Cloudinary.

## Pruebas

Las pruebas están en `backend/pagos/tests/test_cloudinary_config.py`:

- Lectura de variables de entorno con `configure_cloudinary()`.
- Transformación configurada en `settings.py`.
- Aplicación de la transformación en `build_optimized_image_url()`.

Ejecución (desde `backend/`):

```bash
pytest pagos
```
