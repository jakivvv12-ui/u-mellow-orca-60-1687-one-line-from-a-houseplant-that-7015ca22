import os

LINE = (
    "You watered me twice in March, exiled me to the dark corner "
    "for the new fern, and still call me 'the easy one.'"
)


def main():
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 160:
        raise ValueError("entry line must be 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
