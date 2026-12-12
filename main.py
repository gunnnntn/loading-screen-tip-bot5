import os

LINE = (
    "Tip: Leave clean dishes in the dishwasher for three days and "
    "congratulations, you own an expensive cabinet with a rinse cycle."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
