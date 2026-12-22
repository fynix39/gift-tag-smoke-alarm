import os
from pathlib import Path

TAG = "To: Dad. From: the smoke alarm. I know what you did to the 2019 turkey—tell Mom yourself, or I go off at dessert."


def main():
    # Gate guard: the sealed scorer accepts only 1-120 non-blank characters.
    if not 1 <= len(TAG) <= 120 or not TAG.strip():
        raise ValueError("gift tag outside the 1-120 character gate")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = Path(configured) if configured else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TAG, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
