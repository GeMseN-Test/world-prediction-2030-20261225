import os
from pathlib import Path

PREDICTION = (
    "By 2030, a G7 country will require banks "
    "to offer a deepfake scam refund."
)
MAX_CHARS = 180


def build_entry() -> str:
    line = " ".join(PREDICTION.split())
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    line = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(line)


if __name__ == "__main__":
    main()
