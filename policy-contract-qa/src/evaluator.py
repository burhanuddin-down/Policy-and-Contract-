import json
from pathlib import Path

def load_questions(path="data/evaluation/questions.json"):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def score_results(rows):
    total = len(rows)
    answerable = [r for r in rows if r["answerable"]]
    unanswerable = [r for r in rows if not r["answerable"]]
    correct_answerable = sum(bool(r["correct"]) for r in answerable)
    correct_rejections = sum(bool(r["correct_rejection"]) for r in unanswerable)
    hallucinations = sum(bool(r["hallucinated"]) for r in rows)
    return {
        "total_questions": total,
        "answerable_accuracy_percent": round(100 * correct_answerable / len(answerable), 2) if answerable else 0,
        "unanswerable_correct_rejection_percent": round(100 * correct_rejections / len(unanswerable), 2) if unanswerable else 0,
        "hallucination_rate_percent": round(100 * hallucinations / total, 2) if total else 0
    }
