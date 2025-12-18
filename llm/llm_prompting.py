ERROR_TYPES = [
    "article",
    "subject-verb agreement",
    "preposition",
    "tense",
    "word order",
    "other"
]

def zero_shot_prompt(sentence):
    return f"""
Decide whether the following sentence contains a grammatical error.
If yes, name the error type from this list:
{", ".join(ERROR_TYPES)}.

Sentence: "{sentence}"

Answer format:
Error: Yes/No
Type: <type or none>
""".strip()


def few_shot_prompt(sentence):
    return f"""
Decide whether the following sentence contains a grammatical error.

Examples:
Sentence: "She go to school every day."
Error: Yes
Type: subject-verb agreement

Sentence: "I bought a new book yesterday."
Error: No
Type: none

Sentence: "He arrived to the station late."
Error: Yes
Type: preposition

Now analyze the sentence below.

Sentence: "{sentence}"
Error:
""".strip()
