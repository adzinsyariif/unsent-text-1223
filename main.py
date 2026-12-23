import os

TEXT = (
    "hey dad, I got that job today and sat in my car in the parking lot "
    "for ten minutes with my phone in my hand before I remembered I can't "
    "call you anymore."
)


def main():
    assert 1 <= len(TEXT) <= 240, len(TEXT)
    assert TEXT.strip() == TEXT
    # Exactly one sentence-ending mark, at the very end.
    assert sum(TEXT.count(mark) for mark in ".!?") == 1
    assert TEXT.endswith(".")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
