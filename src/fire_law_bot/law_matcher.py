import json
import math
import re
import urllib.error
import urllib.request
from .law_loader import load_fire_laws


class FireLawMatcher:
    def __init__(
        self,
        data_path: str,
        model_name: str = "jhgan/ko-sroberta-multitask",
        timeout: int = 5,
    ):
        self.model_name = model_name
        self.timeout = timeout
        self.laws = load_fire_laws(data_path)
        self.law_texts = [
            f"{item['law_name']} {item['article']} {' '.join(item.get('keywords', []))} {item['content']}"
            for item in self.laws
        ]

    @staticmethod
    def _tokenize(text: str) -> list[str]:
        tokens = re.findall(r"[가-힣a-zA-Z0-9]+", text.lower())
        return [t for t in tokens if len(t) >= 2] or tokens

    def _cosine_similarity(self, vec_a: list[float], vec_b: list[float]) -> float:
        dot = sum(a * b for a, b in zip(vec_a, vec_b))
        norm_a = math.sqrt(sum(a * a for a in vec_a))
        norm_b = math.sqrt(sum(b * b for b in vec_b))
        if norm_a == 0.0 or norm_b == 0.0:
            return 0.0
        return dot / (norm_a * norm_b)

    def _fetch_hf_embeddings(self, texts: list[str]) -> list[list[float]] | None:
        url = f"https://router.huggingface.co/hf-inference/pipeline/feature-extraction/{self.model_name}"
        payload = json.dumps({"inputs": texts, "options": {"wait_for_model": True}}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            if isinstance(data, list) and len(data) == len(texts):
                vectors = []
                for item in data:
                    # 토큰 임베딩(2D)인 경우 평균 풀링
                    if item and isinstance(item[0], list):
                        dim = len(item[0])
                        pooled = [sum(tok[i] for tok in item) / len(item) for i in range(dim)]
                        vectors.append(pooled)
                    elif item and isinstance(item[0], (int, float)):
                        vectors.append([float(x) for x in item])
                    else:
                        return None
                return vectors
        except (urllib.error.URLError, TimeoutError, ValueError, KeyError, TypeError):
            return None
        return None

    def _lexical_scores(self, query: str) -> list[float]:
        q_tokens = set(self._tokenize(query))
        if not q_tokens:
            return [0.0 for _ in self.law_texts]

        scores = []
        for law, doc_text in zip(self.laws, self.law_texts):
            doc_tokens = self._tokenize(doc_text)
            keyword_tokens = set(
                t for kw in law.get("keywords", []) for t in self._tokenize(str(kw))
            )
            doc_set = set(doc_tokens)
            overlap = len(q_tokens & doc_set)
            kw_bonus = 0.25 * len(q_tokens & keyword_tokens)
            score = (overlap + kw_bonus) / math.sqrt(len(q_tokens) * max(len(doc_set), 1))
            scores.append(min(round(score, 4), 0.9999))
        return scores

    def match(self, query: str, top_k: int = 2) -> list[dict]:
        if not query or not query.strip():
            return []

        clean_query = query.strip()
        embeddings = self._fetch_hf_embeddings([clean_query] + self.law_texts)

        if embeddings and len(embeddings) == len(self.law_texts) + 1:
            q_emb = embeddings[0]
            doc_embs = embeddings[1:]
            scores = [round(self._cosine_similarity(q_emb, d_emb), 4) for d_emb in doc_embs]
        else:
            scores = self._lexical_scores(clean_query)

        ranked_indices = sorted(range(len(self.laws)), key=lambda i: scores[i], reverse=True)[:top_k]

        results = []
        for idx in ranked_indices:
            item = self.laws[idx].copy()
            item["similarity"] = scores[idx]
            results.append(item)
        return results