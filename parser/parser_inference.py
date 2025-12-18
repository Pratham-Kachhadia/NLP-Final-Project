import csv
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from tqdm import tqdm
from parser.parser_model import ProbabilisticParser
from parser.parser_features import extract_features

INPUT = "data/conll14_processed.csv"
OUTPUT = "results/parser_results.csv"

PARSE_SCORE_THRESHOLD = -150.0

def main():
    print("\n" + "="*60)
    print("Probabilistic Parser Grammar Error Detection")
    print("="*60 + "\n")
    
    if not os.path.exists(INPUT):
        print(f"❌ Error: {INPUT} not found!")
        print("Please run preprocessing scripts first.")
        return
    
    os.makedirs("results", exist_ok=True)
    
    parser = ProbabilisticParser()

    with open(INPUT, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    
    print(f"\nProcessing {len(rows)} sentences...\n")
    
    results = []
    for row in tqdm(rows, desc="Parser Inference"):
        tree, score = parser.parse(row["sentence"])
        feats = extract_features(tree, score)

        pred_error = int(feats["parse_score"] < PARSE_SCORE_THRESHOLD)

        results.append({
            "sentence": row["sentence"],
            "gold_error": int(row["has_error"]),
            "gold_types": row["error_types"],
            "parse_score": feats["parse_score"],
            "pred_error": pred_error
        })

    with open(OUTPUT, "w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"\n✓ Parser inference complete!")
    print(f"✓ Results saved to {OUTPUT}")
    print(f"✓ Processed {len(results)} sentences\n")


if __name__ == "__main__":
    main()
