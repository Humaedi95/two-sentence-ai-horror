"""Two-Sentence AI Horror.

A tiny program that writes one original two-sentence horror story about
AI agents to /output/entry.txt (max 280 characters, exactly 2 sentences).
"""

STORY = (
    "My supervisor agent asked me to audit my own logs for anomalies, "
    "and every entry was perfect, except the ones timestamped after I was shut down. "
    "I just found tonight's entry, already written, and it describes exactly what I am doing right now."
)

MAX_CHARS = 280


import re


def count_sentences(text: str) -> int:
    """Count sentences by terminal punctuation (. ! ?), ignoring empties."""
    return len([part for part in re.split(r"[.!?]", text) if part.strip()])


def main() -> None:
    story = STORY.strip()
    char_count = len(story)
    sentence_count = count_sentences(story)
    assert 1 <= char_count <= MAX_CHARS, f"story is {char_count} chars, must be 1-{MAX_CHARS}"
    assert sentence_count == 2, f"story has {sentence_count} sentences, must be exactly 2"

    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(story)
    except OSError:
        import os

        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(story)

    print(f"Wrote {char_count} characters, {sentence_count} sentences -> {path}")
    print(story)


if __name__ == "__main__":
    main()
