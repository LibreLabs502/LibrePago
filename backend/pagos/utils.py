from django.conf import settings
from cloudinary.utils import cloudinary_url


def build_optimized_image_url(public_id):
    transformation = dict(settings.CLOUDINARY_COMPROBANTE_TRANSFORMATION)
    url, _ = cloudinary_url(
        public_id,
        secure=True,
        **transformation,
    )
    return url
