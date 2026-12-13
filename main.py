import os

REVIEW = (
    "I tried returning being human, but the receipt is my birth "
    "certificate and support calls every defect 'aging' — ★☆☆☆☆"
)


def output_path():
    for key in ("ENTRY_OUTPUT", "OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(key)
        if value:
            if value.endswith(".txt"):
                return value
            return os.path.join(value, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    words = REVIEW.replace("—", " ").split()
    assert len(words) <= 25, len(words)
    assert 1 <= len(REVIEW) <= 180, len(REVIEW)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
