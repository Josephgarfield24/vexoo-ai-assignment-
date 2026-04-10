import math
from collections import defaultdict
from difflib import SequenceMatcher

# -------------------------------
# Utility Functions
# -------------------------------

def simple_similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

def mock_summary(text):
    return text[:150]  # first 150 chars

def mock_category(text):
    if "AI" in text or "model" in text:
        return "Technology"
    elif "law" in text:
        return "Legal"
    elif "math" in text or "number" in text:
        return "Math"
    return "General"

def mock_keywords(text):
    words = text.split()
    return list(set(words[:10]))  # simple keyword extraction

# -------------------------------
# Sliding Window
# -------------------------------

def sliding_window(text, window_size=1000, overlap=200):
    chunks = []
    i = 0
    while i < len(text):
        chunks.append(text[i:i+window_size])
        i += (window_size - overlap)
    return chunks

# -------------------------------
# Knowledge Pyramid
# -------------------------------

class KnowledgePyramid:
    def __init__(self):
        self.pyramid = []

    def ingest(self, text):
        chunks = sliding_window(text)

        for chunk in chunks:
            entry = {
                "raw": chunk,
                "summary": mock_summary(chunk),
                "category": mock_category(chunk),
                "knowledge": mock_keywords(chunk)
            }
            self.pyramid.append(entry)

    def query(self, q):
        best_score = 0
        best_result = None

        for entry in self.pyramid:
            for level in entry.values():
                content = str(level)
                score = simple_similarity(q, content)

                if score > best_score:
                    best_score = score
                    best_result = content

        return best_result, best_score


# -------------------------------
# Example Run
# -------------------------------

if __name__ == "__main__":
    text = open("sample.txt").read()

    kp = KnowledgePyramid()
    kp.ingest(text)

    query = "AI models"
    result, score = kp.query(query)

    print("Query:", query)
    print("Best Match:", result)
    print("Score:", score)
