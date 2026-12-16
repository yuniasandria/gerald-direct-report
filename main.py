import os

LINE = (
    "I named the office plant Gerald on Monday; five days later HR gave "
    "him a desk calendar and listed him as my direct report."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
