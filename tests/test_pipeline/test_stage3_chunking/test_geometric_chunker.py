from app.pipeline.stage3_chunking.sliding_window import SlidingWindowChunker


def test_sliding_window_small():
    chunker = SlidingWindowChunker(token_limit=100)
    text = "Hello world"
    chunks = chunker.chunk(text)
    assert len(chunks) == 1
    assert chunks[0] == text


def test_sliding_window_splits():
    chunker = SlidingWindowChunker(token_limit=10, overlap=2)
    text = "this is a longer text that should be split into multiple chunks for testing"
    chunks = chunker.chunk(text)
    assert len(chunks) > 1


def test_sliding_window_overlap():
    chunker = SlidingWindowChunker(token_limit=10, overlap=3)
    text = "the quick brown fox jumps over the lazy dog near the bank of the river and then some more words to force a split"
    chunks = chunker.chunk(text)
    assert len(chunks) >= 2
