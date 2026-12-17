#!/usr/bin/env python3
"""Save the Burnt Rice: three-step kitchen rescue (<=280 chars)."""
import os

TEXT = (
    "1. Off heat, lid on, rest 5 minutes: steam loosens the top layer "
    "without stirring scorch upward.\n"
    "2. Spoon only pale, fluffy rice into a warm bowl, stopping well "
    "above the crust. Never scrape.\n"
    "3. Cover with a clean damp towel 5 minutes to trap burnt smell; "
    "fluff gently, serve."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"wrote {out} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
