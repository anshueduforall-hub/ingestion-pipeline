from app.models.abstractions.text_extractor import TextExtractor
from app.models.registry import ModelRegistry


class PdfplumberExtractor(TextExtractor):
    def extract(self, page, bbox: tuple[float, float, float, float]) -> str:
        cropped = page.within_bbox(bbox)
        text = cropped.extract_text()
        return text.strip() if text else ""


ModelRegistry.register_extractor("pdfplumber", PdfplumberExtractor)
