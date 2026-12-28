import os

LINE = (
    "Sorry for the slow drip: Monday's beans formed a weekend support "
    "group, and nobody has told them about the grinder yet."
)


def main() -> None:
    os.umask(0o022)
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE and "\r" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
