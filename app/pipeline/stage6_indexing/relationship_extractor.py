from app.models.registry import ModelRegistry
from app.models.schemas import LinkType


class RelationshipExtractor:
    def __init__(self):
        self.llm = ModelRegistry.get_llm("openai")

    def extract(self, chunk_a_content: str, chunk_b_content: str) -> LinkType | None:
        prompt = (
            f"Chunk A: {chunk_a_content[:500]}\n\n"
            f"Chunk B: {chunk_b_content[:500]}\n\n"
            "Is chunk A a prerequisite for chunk B, a cross-reference, or unrelated? "
            "Answer with one word: PREREQUISITE, CROSS_REFERENCE, or NONE."
        )
        response = self.llm.generate(prompt, system="You are a content relationship analyzer.")
        response = response.strip().upper()
        if response == "PREREQUISITE":
            return LinkType.PREREQUISITE
        if response == "CROSS_REFERENCE":
            return LinkType.CROSS_REFERENCE
        return None
