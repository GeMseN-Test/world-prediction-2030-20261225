import os
from pathlib import Path

LINE = "By 2030, a G7 country will require banks to offer a deepfake scam refund."

def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE.strip())

if __name__ == "__main__":
    main()
