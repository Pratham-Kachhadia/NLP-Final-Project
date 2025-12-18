import csv
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from evaluation.metrics import compute_metrics, print_metrics_table

INPUT = "results/parser_results.csv"

def main():
    if not os.path.exists(INPUT):
        print(f"❌ Error: {INPUT} not found!")
        print("Please run parser/parser_inference.py first.")
        return
    
    y_true, y_pred = [], []

    with open(INPUT, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            y_true.append(int(row["gold_error"]))
            y_pred.append(int(row["pred_error"]))

    metrics = compute_metrics(y_true, y_pred)
    print_metrics_table(metrics, "Probabilistic Parser")
    
    return metrics

if __name__ == "__main__":
    main()
