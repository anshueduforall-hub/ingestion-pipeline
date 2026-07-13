from io import BytesIO

from PIL import Image


def crop_image(page_image: Image.Image, bbox: tuple[float, float, float, float]) -> Image.Image:
    return page_image.crop(bbox)


def image_to_bytes(image: Image.Image, fmt: str = "PNG") -> bytes:
    buf = BytesIO()
    image.save(buf, format=fmt)
    return buf.getvalue()
