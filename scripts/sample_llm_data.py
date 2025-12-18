import csv
import random
from collections import defaultdict

def main():
    INPUT_CONLL = "data/conll14_processed.csv"
    INPUT_BEA = "data/bea19_processed.csv"
    OUTPUT = "data/llm_eval_subset.csv"
    SAMPLES_PER_TYPE = 10
    
    print("Sampling data for LLM evaluation...")
    
    buckets = defaultdict(list)

    try:
        with open(INPUT_CONLL, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                key = row["error_types"]
                buckets[key].append(row)
        print(f"✓ Loaded CoNLL-14 data")
    except FileNotFoundError:
        print(f"⚠ {INPUT_CONLL} not found, skipping")

    try:
        with open(INPUT_BEA, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                key = row["error_types"]
                buckets[key].append(row)
        print(f"✓ Loaded BEA-19 data")
    except FileNotFoundError:
        print(f"⚠ {INPUT_BEA} not found, skipping")

    sampled = []
    for k, rows in sorted(buckets.items()):
        sample_count = min(len(rows), SAMPLES_PER_TYPE)
        sampled.extend(random.sample(rows, sample_count))
        print(f"  {k}: sampled {sample_count}/{len(rows)} sentences")

    random.shuffle(sampled)

    if sampled:
        with open(OUTPUT, "w", newline="", encoding="utf-8") as out:
            writer = csv.DictWriter(out, fieldnames=["sentence", "has_error", "error_types"])
            writer.writeheader()
            writer.writerows(sampled)

        print(f"\n✓ Sampled {len(sampled)} total sentences for LLM evaluation")
        print(f"✓ Saved to {OUTPUT}")
    else:
        print("⚠ No data available for sampling!")


if __name__ == "__main__":
    main()
