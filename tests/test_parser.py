import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from tos_scraper import fetch_and_chunk_tos

def test_tos_chunker_fallback():
    # If URL is invalid, should fail gracefully and return empty list
    chunks = fetch_and_chunk_tos("http://invalid.tos.xyz123")
    assert len(chunks) == 0
 Maroon
