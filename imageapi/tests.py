import io

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import SimpleTestCase
from PIL import Image


def make_png(width=64, height=32):
    buf = io.BytesIO()
    Image.new("RGB", (width, height), (200, 120, 40)).save(buf, format="PNG")
    return SimpleUploadedFile("test.png", buf.getvalue(), content_type="image/png")


class ResolutionTests(SimpleTestCase):
    def test_returns_resolution(self):
        res = self.client.post("/get/resolution", {"image": make_png(64, 32)})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["resolution"], "64x32")

    def test_missing_image(self):
        res = self.client.post("/get/resolution", {})
        self.assertEqual(res.status_code, 400)


class GrayscaleTests(SimpleTestCase):
    def test_returns_grayscale_png(self):
        res = self.client.post("/convert/grayscale", {"image": make_png(40, 20)})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res["Content-Type"], "image/png")
        img = Image.open(io.BytesIO(res.content))
        self.assertEqual(img.mode, "L")
        self.assertEqual(img.size, (40, 20))
