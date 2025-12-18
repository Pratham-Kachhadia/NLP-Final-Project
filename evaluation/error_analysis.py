import csv
from collections import defaultdict

INPUT = "results/llm_results.csv"

def main():
    stats = defaultdict(lambda: {"tp": 0, "fp": 0, "fn": 0})

    with open(INPUT, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            gold = int(row["gold_error"])
            pred = int(row["pred_error"])
            etype = row["gold_types"]

            if gold == 1 and pred == 1:
                stats[etype]["tp"] += 1
            elif gold == 0 and pred == 1:
                stats[etype]["fp"] += 1
            elif gold == 1 and pred == 0:
                stats[etype]["fn"] += 1

    print("Error-type breakdown (LLM):")
    for etype, s in stats.items():
        print(f"{etype}: {s}")

if __name__ == "__main__":
    main()
