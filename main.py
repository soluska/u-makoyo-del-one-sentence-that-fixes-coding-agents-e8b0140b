"""Write one paste-ready system-prompt sentence for coding agents.

Reads the sentence from a constant, creates /output if needed, and
writes the sentence (with one trailing newline) to /output/entry.txt.
Standard library only, deterministic, no network access.
"""

SENTENCE = (
    "Before calling any function, grep its real definition in this repo; "
    "never invent an API, and run the tests before saying done, naming "
    "anything you could not verify."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    import os

    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError(
            f"sentence must be 1-200 characters, got {len(SENTENCE)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
