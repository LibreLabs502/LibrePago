import cloudinary
import pytest
from django.conf import settings

from config.cloudinary import configure_cloudinary
from pagos.utils import build_optimized_image_url


def test_configure_cloudinary_lee_variables_de_entorno(monkeypatch):
    with monkeypatch.context() as context:
        context.setenv("CLOUDINARY_CLOUD_NAME", "demo-cloud")
        context.setenv("CLOUDINARY_API_KEY", "demo-key")
        context.setenv("CLOUDINARY_API_SECRET", "demo-secret")

        configure_cloudinary()

        config = cloudinary.config()
        assert config.cloud_name == "demo-cloud"
        assert config.api_key == "demo-key"
        assert config.api_secret == "demo-secret"
        assert config.secure is True

    configure_cloudinary()


def test_transformacion_de_comprobante_configurada():
    assert settings.CLOUDINARY_COMPROBANTE_TRANSFORMATION == {
        "width": 1600,
        "crop": "limit",
        "quality": "auto",
        "fetch_format": "auto",
    }


def test_build_optimized_image_url_aplica_transformacion(monkeypatch):
    llamadas = {}

    def fake_cloudinary_url(source, **options):
        llamadas["source"] = source
        llamadas["options"] = options
        return ("https://res.cloudinary.com/demo/image/upload/w_1600/test", {})

    monkeypatch.setattr("pagos.utils.cloudinary_url", fake_cloudinary_url)

    url = build_optimized_image_url("pagos/comprobantes/test")

    assert url == "https://res.cloudinary.com/demo/image/upload/w_1600/test"
    assert llamadas["source"] == "pagos/comprobantes/test"
    assert llamadas["options"] == {
        "secure": True,
        "width": 1600,
        "crop": "limit",
        "quality": "auto",
        "fetch_format": "auto",
    }
