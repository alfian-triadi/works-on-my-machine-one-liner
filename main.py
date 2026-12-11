"""It Works on My Machine: one excuse line, at most 200 characters."""

import os

LINE = (
    "It works on my machine, where the database is three rows — test, "
    "test2, FINAL_v7_REAL — the cache never expires, and nobody "
    "double-clicks Pay at 2:30 a.m. Jakarta time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
