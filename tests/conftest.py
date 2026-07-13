import pytest


@pytest.fixture
def sample_pdf_path():
    return "/home/kanshu/Downloads/keph101.pdf"


@pytest.fixture
def sample_image():
    import numpy as np
    return np.zeros((848, 658, 3), dtype=np.uint8)
