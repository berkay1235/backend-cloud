"""Image endpoints of Backend server 2.

The Flutter app sends the AI-generated image as multipart/form-data,
in a field called "image".
"""

import io
import logging
from pathlib import Path

from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST
from PIL import Image, UnidentifiedImageError

log = logging.getLogger("imageapi")


def app_version():
    version_file = Path(settings.BASE_DIR) / "VERSION"
    return version_file.read_text().strip() if version_file.exists() else "unknown"


def open_uploaded_image(request):
    """Return (PIL image, None) or (None, error JsonResponse)."""
    upload = request.FILES.get("image")
    if upload is None:
        return None, JsonResponse(
            {"error": "Send the image in a form field called 'image'."}, status=400
        )
    try:
        img = Image.open(upload)
        img.load()
    except (UnidentifiedImageError, OSError):
        return None, JsonResponse(
            {"error": "The file is not a valid image."}, status=400
        )
    log.info(
        "Received %s: %s, %dx%d, %d bytes",
        upload.name,
        img.format,
        img.width,
        img.height,
        upload.size,
    )
    return img, None


@require_GET
def index(request):
    return JsonResponse({"service": "backend-cloud", "version": app_version()})


@csrf_exempt
@require_POST
def get_resolution(request):
    img, error = open_uploaded_image(request)
    if error:
        return error
    data = {
        "width": img.width,
        "height": img.height,
        "resolution": f"{img.width}x{img.height}",
        "format": img.format,
        "mode": img.mode,
    }
    log.info("Resolution -> %s", data["resolution"])
    return JsonResponse(data)


@csrf_exempt
@require_POST
def convert_grayscale(request):
    img, error = open_uploaded_image(request)
    if error:
        return error
    gray = img.convert("L")
    buf = io.BytesIO()
    gray.save(buf, format="PNG")
    log.info("Grayscale -> %dx%d PNG, %d bytes", gray.width, gray.height, buf.tell())
    return HttpResponse(buf.getvalue(), content_type="image/png")
