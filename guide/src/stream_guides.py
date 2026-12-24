# -*- coding: utf-8 -*-
"""Chapter narratives in reading order derived dynamically from guide/content/."""
from pathlib import Path
from loader import load_content

_store = load_content(Path(__file__).resolve().parent.parent)

stream_guides = [
    {
        "lead": ch["lead"],
        "beats": [
            {
                "id": b["id"],
                "slug": b["related_risks"][0] if b["related_risks"] else b["id"],
                "short_title": b["short_title"],
                "kicker": b["kicker"],
                "title": b["title"],
                "scene": b["scene"],
                "insight": b["insight"],
                "move": b["move"],
                "related_risks": list(b["related_risks"]),
            }
            for b in ch["beats"]
        ],
        "takeaway_title": ch["takeaway_title"],
        "takeaways": list(ch["takeaways"]),
        "boundary": ch["boundary"],
    }
    for ch in _store.chapters
]
