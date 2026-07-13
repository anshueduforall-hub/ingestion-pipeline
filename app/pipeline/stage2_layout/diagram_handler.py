from app.models.abstractions.layout_detector import BoundingBox
from app.models.registry import ModelRegistry


class DiagramHandler:
    def __init__(self, storage_backend=None):
        self.storage = storage_backend

    async def process(self, page, bbox: BoundingBox, document_id: str, page_num: int) -> tuple[str | None, str | None]:
        from PIL import Image

        pil_page = page

        x1, y1, x2, y2 = bbox.x1, bbox.y1, bbox.x2, bbox.y2
        crop = pil_page.crop((x1, y1, x2, y2))

        crop_path = f"diagrams/{document_id}/p{page_num}_({x1:.0f}_{y1:.0f}).png"

        import io
        buf = io.BytesIO()
        crop.save(buf, format="PNG")
        buf.seek(0)

        storage_url = None
        if self.storage:
            storage_url = await self.storage.upload(crop_path, buf.getvalue(), content_type="image/png")
            signed_url = await self.storage.sign_url(crop_path)
        else:
            signed_url = crop_path

        llm = ModelRegistry.get_llm("openai")
        alt_text = llm.generate_multimodal(
            image_url=signed_url,
            prompt="Describe this diagram in detail for use as alt-text in educational content. Include spatial relationships, labels, and physical quantities shown.",
        )

        return storage_url, alt_text
