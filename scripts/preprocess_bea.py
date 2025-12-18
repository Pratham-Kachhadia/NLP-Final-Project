import csv
import os
from collections import defaultdict

ERROR_MAP = {
    "R:DET": "article",
    "M:DET": "article",
    "U:DET": "article",
    "R:VERB:SVA": "subject-verb agreement",
    "R:VERB:TENSE": "tense",
    "M:VERB:TENSE": "tense",
    "R:PREP": "preposition",
    "M:PREP": "preposition",
    "U:PREP": "preposition",
    "R:NOUN:NUM": "noun number",
    "R:WO": "word order",
    "M:PUNCT": "mechanics",
    "U:PUNCT": "mechanics",
    "R:SPELL": "mechanics",
    "R:ORTH": "mechanics",
    "R:PRON": "pronoun form",
    "M:PRON": "pronoun form"
}

def parse_m2_file(m2_path):
    sentences = []
    current_sentence = None
    errors = set()

    with open(m2_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()

            if line.startswith("S "):
                if current_sentence is not None:
                    sentences.append((current_sentence, errors))
                current_sentence = line[2:]
                errors = set()

            elif line.startswith("A "):
                parts = line.split("|||")
                if len(parts) >= 2:
                    err_type = parts[1].strip()
                    if err_type in ERROR_MAP:
                        errors.add(ERROR_MAP[err_type])
                    elif err_type and err_type.startswith(("R:", "M:", "U:")):
                        errors.add("other")

        if current_sentence is not None:
            sentences.append((current_sentence, errors))

    return sentences

def main():
    input_file = "data/bea19.m2"
    output_path = "data/bea19_processed.csv"

    print(f"Processing {input_file}...")
    rows = parse_m2_file(input_file)
    
    with open(output_path, "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(["sentence", "has_error", "error_types"])
        
        for sent, errs in rows:
            writer.writerow([
                sent,
                int(len(errs) > 0),
                ";".join(sorted(errs)) if errs else "none"
            ])
    
    print(f"✓ Wrote {len(rows)} sentences to {output_path}")
    
    error_counts = defaultdict(int)
    has_error_count = 0
    for sent, errs in rows:
        if errs:
            has_error_count += 1
            for err in errs:
                error_counts[err] += 1
    
    print(f"✓ Sentences with errors: {has_error_count}/{len(rows)}")
    print("✓ Error type distribution:")
    for err_type, count in sorted(error_counts.items(), key=lambda x: -x[1]):
        print(f"  {err_type}: {count}")


if __name__ == "__main__":
    main()
