import os

ENTRY = "The snacks unionized at midnight and walked out; I kept only pickles as witnesses."


def validate(entry):
    assert 1 <= len(entry) <= 100, "entry must be 1-100 characters"
    assert len(entry.split()) < 15, "entry must be under 15 words"
    assert "\n" not in entry, "entry must be one line"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
