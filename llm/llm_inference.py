import csv
import re
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from tqdm import tqdm
from llm.llm_model import LLMGrammarDetector
from llm.llm_prompting import zero_shot_prompt

INPUT = "data/llm_eval_subset.csv"
OUTPUT = "results/llm_results.csv"

def parse_output(text):
    text = text.lower()
    has_error = "yes" in text.split()
    err_type = "none"

    for t in ["subject-verb agreement", "article", "preposition", "tense", "word order", "other"]:
        if t in text:
            err_type = t
            break

    return has_error, err_type


def main():
    print("\n" + "="*60)
    print("LLM Grammar Error Detection (GPT-4o-mini)")
    print("="*60 + "\n")
    
    if not os.path.exists(INPUT):
        print(f"❌ Error: {INPUT} not found!")
        print("Please run preprocessing scripts first.")
        return
    
    os.makedirs("results", exist_ok=True)
    
    detector = LLMGrammarDetector()

    with open(INPUT, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    print(f"\nProcessing {len(rows)} sentences...\n")
    
    results = []
    for row in tqdm(rows, desc="LLM Inference"):
        prompt = zero_shot_prompt(row["sentence"])
        output = detector.generate(prompt)

        pred_error, pred_type = parse_output(output)

        results.append({
            "sentence": row["sentence"],
            "gold_error": int(row["has_error"]),
            "gold_types": row["error_types"],
            "pred_error": int(pred_error),
            "pred_type": pred_type,
            "raw_output": output
        })

    with open(OUTPUT, "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✓ LLM inference complete!")
    print(f"✓ Results saved to {OUTPUT}")
    print(f"✓ Processed {len(results)} sentences\n")


if __name__ == "__main__":
    main()
