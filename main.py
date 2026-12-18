import os

LINE = (
    "I opened the fridge at midnight for water and emerged eating "
    "cold noodles with my fingers, because a fork would have made "
    "it a decision."
)


def main():
    assert 1 <= len(LINE) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
