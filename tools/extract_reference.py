"""Extract the editorial map from the user's AI4S-Medicine.html reference.

Only static reference material is written to reference/; the running service
does not depend on the original temporary file.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]


def text(node) -> str:
    return " ".join(node.get_text(" ", strip=True).split()) if node else ""


def main(source: str) -> None:
    soup = BeautifulSoup(Path(source).read_text(encoding="utf-8"), "html.parser")
    body = soup.body
    out = {
        "title": text(soup.title),
        "hero": text(soup.select_one(".hero")),
        "cards": [],
        "chapters": [],
        "structure": [],
    }
    for card in body.select(".cards .card"):
        out["cards"].append(
            {
                "text": text(card)[:800],
                "links": [
                    {"href": a.get("href"), "text": text(a)}
                    for a in card.select("a")
                ],
            }
        )
    seen = set()
    for ch in body.select(".chapter"):
        out["structure"].append(
            {
                "id": ch.get("id"),
                "classes": ch.get("class"),
                "headings": [
                    f"{h.name}: {text(h)[:140]}"
                    for h in ch.find_all(["h2", "h3", "h4"])[:12]
                ],
                "topics": [
                    {"id": t.get("id"), "summary": text(t.find("summary"))[:200]}
                    for t in ch.select(".topic")
                ],
            }
        )
        for topic in ch.select(".topic"):
            open_block = topic.find("details")
            # The outer topic is normally itself a <details>.
            if topic.name == "details" and not open_block:
                open_block = topic
            papers = []
            for paper in topic.select(".paper"):
                ptitle = text(paper.find("h4"))
                if ptitle and ptitle not in seen:
                    seen.add(ptitle)
                    papers.append({"title": ptitle, "text": text(paper)[:1800]})
            if not papers:
                # Some versions use mini <details> blocks instead of .paper.
                for mini in topic.select("details.mini"):
                    ptitle = text(mini.find("summary"))
                    if ptitle and ptitle not in seen:
                        seen.add(ptitle)
                        papers.append({"title": ptitle, "text": text(mini)[:1800]})
            if topic.find("summary"):
                out["chapters"].append(
                    {
                        "id": topic.get("id"),
                        "summary": text(topic.find("summary"))[:300],
                        "papers": papers,
                    }
                )
    refdir = ROOT / "reference"
    refdir.mkdir(parents=True, exist_ok=True)
    (refdir / "reference-extract.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"hero={len(out['hero'])} cards={len(out['cards'])} chapters={len(out['chapters'])}")
    for item in out["structure"][:3]:
        print(item["id"], item["classes"], item["headings"][:6])


if __name__ == "__main__":
    main(sys.argv[1])
