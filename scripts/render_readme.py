#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.path.insert(0, str(Path(__file__).resolve().parent))
from schema import (  # noqa: E402
    CATALOG_PATH,
    CATEGORIES,
    README_PATH,
    load_json,
    sanitize_item,
    utc_today,
)

STATUS_BADGE = {
    "active": "Active",
    "pivoted": "Pivoted",
    "slowing": "Slowing",
    "stale": "Stale",
    "archived": "Archived",
    "acquired": "Acquired",
    "research": "Paper",
    "case-study": "Case Study",
}

LOCAL_BADGE = {
    "yes": "Yes",
    "hybrid": "Hybrid",
    "no": "Cloud",
    "n/a": "—",
}


def md_escape(text: str) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def format_stars(item: Dict[str, Any]) -> str:
    stars = item.get("stars")
    metric = (item.get("metric_label") or "").strip()
    if isinstance(stars, int):
        base = f"{stars:,}★"
        return f"{base} ({md_escape(metric)})" if metric else base
    return md_escape(metric) if metric else "—"


def format_links(item: Dict[str, Any]) -> str:
    title = md_escape(item["title"])
    url = item["url"]
    out = f"**[{title}]({url})**" if url else f"**{title}**"
    sec_url = item.get("secondary_url") or ""
    sec_label = item.get("secondary_label") or "Link"
    if sec_url:
        out += f" · [{md_escape(sec_label)}]({sec_url})"
    return out


def sort_items(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    def key_fn(it: Dict[str, Any]):
        stars = it.get("stars")
        has_stars = 0 if isinstance(stars, int) else 1
        star_val = -(stars or 0)
        date_val = it.get("discovered_at") or ""
        return (has_stars, star_val, "" if has_stars == 0 else date_val, it["title"].lower())

    # For evidence/papers without stars, sort newest first then title
    with_stars = sorted([i for i in items if isinstance(i.get("stars"), int)], key=lambda x: (-int(x["stars"]), x["title"].lower()))
    without_stars = sorted([i for i in items if not isinstance(i.get("stars"), int)], key=lambda x: (x.get("discovered_at") or "", x["title"].lower()), reverse=True)
    return with_stars + without_stars


def render_readme_text(catalog: Dict[str, Any]) -> str:
    raw_items = catalog.get("items") or []
    items = [sanitize_item(i) for i in raw_items]
    updated_at = catalog.get("updated_at") or utc_today()

    by_cat: Dict[str, List[Dict[str, Any]]] = {c["id"]: [] for c in CATEGORIES}
    for it in items:
        by_cat[it["category"]].append(it)
    for cid in by_cat:
        by_cat[cid] = sort_items(by_cat[cid])

    total = len(items)
    lines: List[str] = [
        "# Awesome Personal Context",
        "",
        "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) "
        "[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE) "
        f"![Entries](https://img.shields.io/badge/Reviewed_Entries-{total}-111111) "
        f"![Last Updated](https://img.shields.io/badge/Updated-{updated_at.replace('-', '--')}-444444)",
        "",
        "A strictly curated, human-reviewed catalog of **pure Personal Context** systems — from multi-channel personal capture and local-first memory engines to downstream consumption evidence and honest failure modes.",
        "",
        "> **Transparency Note**: Maintained as an open, neutral market research catalog by the [Raw Memory](https://rawmemory.app) team. Every entry is manually reviewed before publication; Raw Memory itself is listed under the exact same objective criteria as every other project.",
        "",
        "---",
        "",
        "## Strict Scope & Exclusion Policy",
        "",
        "Most \"context\" and \"memory\" lists mix in general agent frameworks, chat apps, and RAG tutorials. This catalog enforces a hard boundary:",
        "",
        "- **Included**: Personal data capture & lifelogging, dedicated memory/context storage & retrieval engines, personal knowledge/code context compilers, context protocols & diagnostics, empirical **context consumption** evidence, and documented **failure modes / pivots / graveyards**.",
        "- **Excluded**: General-purpose AI agent runtimes & desktop AI OSes (e.g., OpenClaw, Claude Code, Hermes, Rowboat), generic workflow orchestrators (n8n), generic web scrapers, and marketing pages without primary sources.",
        "",
        "---",
        "",
        "## Contents",
        "",
    ]

    for cat in CATEGORIES:
        cnt = len(by_cat[cat["id"]])
        anchor = cat["title"].lower().replace("&", "").replace("(", "").replace(")", "").replace(",", "").replace(" ", "-")
        while "--" in anchor:
            anchor = anchor.replace("--", "-")
        lines.append(f"- [{cat['title']}](#{anchor}) ({cnt}) — {cat['zh']}")

    lines.extend(["", "---", ""])

    for cat in CATEGORIES:
        cid = cat["id"]
        cat_items = by_cat[cid]
        lines.append(f"## {cat['title']}")
        lines.append("")
        lines.append(f"*{cat['desc']}*")
        lines.append("")

        if not cat_items:
            lines.append("_Pending initial human review batch._")
            lines.append("")
            continue

        if cat["table_style"] == "project":
            lines.append("| Project | Signal | Local-First | Storage / Channels | Status | Summary & Objective Note |")
            lines.append("| :--- | ---: | :---: | :--- | :---: | :--- |")
            for it in cat_items:
                proj = format_links(it)
                signal = format_stars(it)
                local = LOCAL_BADGE.get(it["local_first"], "—")
                meta_parts = [p for p in [it.get("channels"), it.get("storage")] if p]
                meta = md_escape(" · ".join(meta_parts)) if meta_parts else "—"
                st = STATUS_BADGE.get(it["status"], it["status"])
                note_parts = [p for p in [md_escape(it["summary"])] if p]
                if it.get("why_it_matters"):
                    note_parts.append(f"**Note**: {md_escape(it['why_it_matters'])}")
                lines.append(f"| {proj} | {signal} | {local} | {meta} | {st} | {' '.join(note_parts)} |")
        else:
            lines.append("| Source / Case | Signal / Date | Type | Status | Core Finding & Takeaway |")
            lines.append("| :--- | ---: | :---: | :---: | :--- |")
            for it in cat_items:
                proj = format_links(it)
                signal = format_stars(it)
                disc = md_escape(it.get("discovered_at") or "")
                if signal == "—":
                    signal = disc or "—"
                elif disc and it["kind"] in {"paper", "hn", "article"} and disc not in signal:
                    signal = f"{signal} · {disc}"
                kind_label = it["kind"].upper() if it["kind"] == "hn" else it["kind"].capitalize()
                st = STATUS_BADGE.get(it["status"], it["status"])
                note_parts = [p for p in [md_escape(it["summary"])] if p]
                if it.get("why_it_matters"):
                    note_parts.append(f"**Takeaway**: {md_escape(it['why_it_matters'])}")
                lines.append(f"| {proj} | {signal} | {kind_label} | {st} | {' '.join(note_parts)} |")

        lines.append("")

    lines.extend(
        [
            "---",
            "",
            "## Machine-Readable Catalog & Contributing",
            "",
            "- **Structured JSON**: Every reviewed entry is also available in [`data/catalog.json`](data/catalog.json) for researchers and agents.",
            "- **How this list is updated**: Weekday automated discovery scans GitHub, Hacker News, and arXiv for candidate projects and papers, filters out non-context agent runtimes, and queues candidates for manual human review before anything is merged.",
            "- **Submit an entry**: See [`CONTRIBUTING.md`](CONTRIBUTING.md). Please edit `data/catalog.json` and run `python3 scripts/render_readme.py`.",
            "",
        ]
    )
    return "\n".join(lines)


def render_to_disk(catalog_path: Path = CATALOG_PATH, readme_path: Path = README_PATH) -> str:
    catalog = load_json(catalog_path, {"schema_version": 1, "updated_at": utc_today(), "items": []})
    text = render_readme_text(catalog)
    readme_path.write_text(text, encoding="utf-8")
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description="Render README.md deterministically from data/catalog.json.")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if README.md is out of date.")
    args = parser.parse_args()

    catalog = load_json(CATALOG_PATH, {"schema_version": 1, "updated_at": utc_today(), "items": []})
    expected = render_readme_text(catalog)
    if args.check:
        current = README_PATH.read_text(encoding="utf-8") if README_PATH.exists() else ""
        if current != expected:
            print("README.md is out of sync with data/catalog.json. Run python3 scripts/render_readme.py.", file=sys.stderr)
            return 1
        print("README.md is in sync.")
        return 0

    README_PATH.write_text(expected, encoding="utf-8")
    print(f"Rendered {README_PATH} ({len(catalog.get('items') or [])} entries).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
