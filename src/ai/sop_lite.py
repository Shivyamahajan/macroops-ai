import time
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class LiteSOPAssistant:
    def __init__(self, min_sim=0.12):
        self.min_sim = min_sim
        self.documents = []
        kb_dir = Path("data/knowledge_base")

        for path in sorted(kb_dir.glob("*.txt")):
            text = path.read_text(encoding="utf-8")
            self.documents.append({
                "source": path.name,
                "title": path.stem,
                "text": text
            })

        if not self.documents:
            raise FileNotFoundError(
                f"No SOP documents found in {kb_dir}"
            )

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )
        self.matrix = self.vectorizer.fit_transform(
            [doc["text"] for doc in self.documents]
        )

    def ask(self, question):
        start = time.perf_counter()
        query = self.vectorizer.transform([question])
        scores = cosine_similarity(query, self.matrix)[0]
        best_idx = int(scores.argmax())
        best_score = float(scores[best_idx])
        doc = self.documents[best_idx]

        if best_score < self.min_sim:
            return {
                "answer": "No matching procedure found in the SOPs.",
                "mode": "no_match",
                "sources": [],
                "passages": [],
                "latency_ms": (time.perf_counter() - start) * 1000
            }

        return {
            "answer": doc["text"],
            "mode": "retrieval_only",
            "sources": [doc["source"]],
            "passages": [{
                "text": doc["text"],
                "source": doc["source"],
                "title": doc["title"],
                "distance": 1 - best_score
            }],
            "latency_ms": (time.perf_counter() - start) * 1000
        }
