class SlidingWindowChunker:
    def __init__(self, token_limit: int = 512, overlap: int = 64):
        self.token_limit = token_limit
        self.overlap = overlap
        self._tokenizer = None

    def _get_tokenizer(self):
        if self._tokenizer is None:
            try:
                import tiktoken
                self._tokenizer = tiktoken.get_encoding("cl100k_base")
            except ImportError:
                self._tokenizer = None
        return self._tokenizer

    def token_count(self, text: str) -> int:
        tok = self._get_tokenizer()
        if tok:
            return len(tok.encode(text))
        return len(text.split())

    def chunk(self, text: str) -> list[str]:
        tok = self._get_tokenizer()
        if tok is None:
            words = text.split()
            if len(words) <= self.token_limit:
                return [text]
            chunks = []
            start = 0
            while start < len(words):
                end = start + self.token_limit
                chunks.append(" ".join(words[start:end]))
                start = end - self.overlap
            return chunks

        tokens = tok.encode(text)
        if len(tokens) <= self.token_limit:
            return [text]

        chunks = []
        start = 0
        while start < len(tokens):
            end = start + self.token_limit
            chunk_tokens = tokens[start:end]
            chunks.append(tok.decode(chunk_tokens))
            start = end - self.overlap

        return chunks
