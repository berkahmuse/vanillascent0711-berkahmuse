#!/usr/bin/env python3
"""Write the vanilla-coffee dry scent jar recipe to /output/entry.txt."""
import os
from pathlib import Path

ENTRY = """Velvet Vanilla-Coffee Dry Jar (no flame or simmering)
Mix 120g uncooked long-grain rice, 40g coarse dark-roast coffee, 1 vanilla pod (3g) split, seeds scraped in, pod chopped 5mm, 5g cocoa powder, 5g dried orange peel, 6 crushed cloves, 1/2 tsp cinnamon.
1. Dry-toast rice on low 3 minutes until warm, not browned; cool 10 minutes.
2. Stir all in a clean 350ml glass jar, seal, cure 48 hours, shaking twice daily.
3. Open in the room, or put half in a muslin sachet. Shake every 2-3 days; lasts 4-6 weeks. Add 10g fresh coffee for a final week, then replace.
Scent: orange-clove lifts creamy vanilla over roasted coffee and cocoa, like a luxury cafe; rice slowly buffers each note so none dominates. Room only: never on skin, eaten, burned, or heated; keep from children and pets."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
