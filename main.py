import os
from pathlib import Path

ENTRY = (
    "Sizzle canned tuna in chili crisp 2 minutes until crisp-edged, pile "
    "over microwave rice with edamame, soy, sesame and a fried egg: "
    "smoky, crunchy, runny-yolked, 40g protein in 5."
)
LIMIT = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
