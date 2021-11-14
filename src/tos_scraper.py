"""
Day 052 - Smart Terms of Service Reader
src/tos_scraper.py

Downloads Terms of Service pages and splits text into logical chunks.
"""

import requests
from bs4 import BeautifulSoup
from typing import List

def fetch_and_chunk_tos(url: str, chunk_size: int = 8000) -> List[str]:
    """Scrapes ToS and chunks it into character blocks to respect token boundaries."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            print(f"⚠️ Failed to load URL. Status: {response.status_code}")
            return []
            
        soup = BeautifulSoup(response.content, "html.parser")
        for s in soup(["script", "style", "nav", "footer", "header"]):
            s.decompose()
            
        text = soup.get_text(separator="\n").strip()
        
        # Simple logical text partitioner
        chunks = []
        current_chunk = []
        current_len = 0
        
        for line in text.split("\n"):
            line = line.strip()
            if not line:
                continue
                
            current_chunk.append(line)
            current_len += len(line) + 1
            
            if current_len >= chunk_size:
                chunks.append("\n".join(current_chunk))
                current_chunk = []
                current_len = 0
                
        if current_chunk:
            chunks.append("\n".join(current_chunk))
            
        return chunks
    except Exception as e:
        print(f"⚠️ Failed to scrape ToS page: {e}")
        return []
