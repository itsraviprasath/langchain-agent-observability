import time
import pandas as pd
from eval.data import EVAL_DATASET
from app.eval_llm import run_eval_llm


def is_correct(answer: str, expected: str) -> bool:
    return expected.lower() in answer.lower()


results = []

for item in EVAL_DATASET:
    start = time.time()
    answer = run_eval_llm(item["question"])
    latency = time.time() - start

    correctness = is_correct(answer, item["expected"])
    hallucination = "unknown" not in answer.lower() and "cannot" not in answer.lower() \
        if "Unknown" in item["expected"] else False

    results.append({
        "question": item["question"],
        "answer": answer,
        "expected": item["expected"],
        "correct": correctness,
        "latency_sec": round(latency, 2),
        "hallucinated": hallucination
    })


df = pd.DataFrame(results)
print(df)

df.to_csv("eval/results.csv", index=False)
