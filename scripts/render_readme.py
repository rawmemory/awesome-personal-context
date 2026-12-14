#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_board import render_board_svg, truncate  # noqa: E402
from schema import (  # noqa: E402
    CATALOG_PATH,
    CATEGORIES,
    README_PATH,
    REPO_ROOT,
    STAGES,
    load_json,
    sanitize_item,
    utc_today,
)

README_ZH_PATH = REPO_ROOT / "README.zh-CN.md"
BOARD_SVG_PATH = REPO_ROOT / "assets" / "context-loop-board.svg"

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


def format_stage_pills(stages: List[str]) -> str:
    s_set = set(stages or [])
    labels = [f"`{st['code']}`" for st in STAGES if st["id"] in s_set]
    return " ".join(labels) if labels else "—"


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
    with_stars = sorted(
        [i for i in items if isinstance(i.get("stars"), int)],
        key=lambda x: (-int(x["stars"]), x["title"].lower()),
    )
    without_stars = sorted(
        [i for i in items if not isinstance(i.get("stars"), int)],
        key=lambda x: (x.get("discovered_at") or "", x["title"].lower()),
        reverse=True,
    )
    return with_stars + without_stars


def render_readme_text(catalog: Dict[str, Any], lang: str = "en") -> str:
    items = [sanitize_item(i) for i in (catalog.get("items") or [])]
    updated_at = catalog.get("updated_at") or utc_today()

    by_cat: Dict[str, List[Dict[str, Any]]] = {c["id"]: [] for c in CATEGORIES}
    stage_counts: Dict[str, int] = {s["id"]: 0 for s in STAGES}
    for it in items:
        by_cat[it["category"]].append(it)
        for s in it.get("stages") or []:
            if s in stage_counts:
                stage_counts[s] += 1
    for cid in by_cat:
        by_cat[cid] = sort_items(by_cat[cid])

    total = len(items)
    zh = lang == "zh"

    if zh:
        lines: List[str] = [
            '<p align="center">',
            '  <a href="https://github.com/rawmemory/awesome-personal-context">',
            '    <picture>',
            '      <source media="(prefers-color-scheme: dark)" srcset="assets/awesome-personal-context-banner-dark.png" />',
            '      <source media="(prefers-color-scheme: light)" srcset="assets/awesome-personal-context-banner-light.png" />',
            '      <img src="assets/awesome-personal-context-banner.png" alt="Awesome Personal Context — 四阶段个人上下文精选图谱" width="100%" />',
            '    </picture>',
            '  </a>',
            '</p>',
            "",
            '<h1 align="center">Awesome Personal Context · 个人上下文精选图谱</h1>',
            "",
            '<p align="center">',
            '  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome" /></a>',
            '  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg" alt="License: CC0-1.0" /></a>',
            f'  <img src="https://img.shields.io/badge/Reviewed_Entries-{total}-10b981.svg" alt="Reviewed Entries" />',
            f'  <img src="https://img.shields.io/badge/Updated-{updated_at.replace("-", "--")}-1f2937.svg" alt="Last Updated" />',
            '</p>',
            "",
            '<p align="center">',
            '  <a href="README.md">English</a> · <strong>简体中文</strong> · '
            '<a href="https://github.com/rawmemory">Raw Memory 组织</a> · '
            '<a href="data/catalog.json">结构化 JSON</a> · '
            '<a href="https://github.com/rawmemory/awesome-personal-context/issues/new?template=submit_entry.yml">提交条目</a> · '
            '<a href="CONTRIBUTING.md">贡献指南</a>',
            '</p>',
            "",
            "一份严格人工审核、**只收纯 Personal Context** 的开源图谱，围绕 **「01 收集 Context → 02 沉淀 Memory → 03 消费 Memory → 04 更新 Memory」** 四大闭环板块持续追踪竞品、消费实证与反面教训。",
            "",
            "> **透明声明**：由 [Raw Memory](https://rawmemory.app) 团队作为中立开放研究库持续维护。每条数据均经人工把关后入库，Raw Memory 本身与所有同行按完全相同的客观标准收录。",
            "",
            "---",
            "",
            "## 四板块闭环全景看板（自动生成）",
            "",
            "![Personal Context 4-Stage Closed-Loop Board](assets/context-loop-board.svg)",
            "",
            "| 板块 | 英文 | 已覆盖条目 | 核心职责 |",
            "| :--- | :--- | ---: | :--- |",
        ]
        for st in STAGES:
            lines.append(f"| **{st['zh']}** | {st['title']} | {stage_counts[st['id']]} | {st['desc']} |")
        lines.extend([
            "",
            "> 表格中的 **Loop** 列标注该项目覆盖的闭环阶段：`01` 收集 Context · `02` 沉淀 Memory · `03` 消费 Memory · `04` 更新 Memory。",
            "",
            "---",
            "",
            "## 严格收录与剔除边界",
            "",
            "- **收录**：个人多通道采集、纯记忆/上下文引擎、知识/Wiki/代码上下文编译器、个人上下文协议与退化诊断、下游消费实证论文/产品、停更墓地与反面案例。",
            "- **剔除**：通用 AI Agent 运行时与桌面 AI OS（如 OpenClaw、Claude Code、Hermes、Rowboat）、通用工作流编排（n8n）、通用爬虫、无一手源头的营销页。",
            "",
            "---",
            "",
            "## 分类目录",
            "",
        ])
    else:
        lines = [
            '<p align="center">',
            '  <a href="https://github.com/rawmemory/awesome-personal-context">',
            '    <picture>',
            '      <source media="(prefers-color-scheme: dark)" srcset="assets/awesome-personal-context-banner-dark.png" />',
            '      <source media="(prefers-color-scheme: light)" srcset="assets/awesome-personal-context-banner-light.png" />',
            '      <img src="assets/awesome-personal-context-banner.png" alt="Awesome Personal Context — 4-Stage Curated Catalog" width="100%" />',
            '    </picture>',
            '  </a>',
            '</p>',
            "",
            '<h1 align="center">Awesome Personal Context</h1>',
            "",
            '<p align="center">',
            '  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome" /></a>',
            '  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg" alt="License: CC0-1.0" /></a>',
            f'  <img src="https://img.shields.io/badge/Reviewed_Entries-{total}-10b981.svg" alt="Reviewed Entries" />',
            f'  <img src="https://img.shields.io/badge/Updated-{updated_at.replace("-", "--")}-1f2937.svg" alt="Last Updated" />',
            '</p>',
            "",
            '<p align="center">',
            '  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a> · '
            '<a href="https://github.com/rawmemory">Raw Memory Org</a> · '
            '<a href="data/catalog.json">Catalog JSON</a> · '
            '<a href="https://github.com/rawmemory/awesome-personal-context/issues/new?template=submit_entry.yml">Submit Entry</a> · '
            '<a href="CONTRIBUTING.md">Contributing</a>',
            '</p>',
            "",
            "A strictly curated, human-reviewed catalog of **pure Personal Context** systems — mapped across the **4-stage Personal Memory Loop (`Collect Context → Distill Memory → Consume Memory → Update Memory`)**, including downstream consumption evidence and honest failure modes.",
            "",
            "> **Transparency Note**: Maintained as an open, neutral research catalog by the [Raw Memory](https://rawmemory.app) team. Every entry is manually reviewed before publication; Raw Memory itself is listed under the exact same objective criteria as every other project.",
            "",
            "---",
            "",
            "## 4-Stage Closed-Loop Landscape",
            "",
            "![Personal Context 4-Stage Closed-Loop Board](assets/context-loop-board.svg)",
            "",
            "| Stage | Systems Covered | Focus |",
            "| :--- | ---: | :--- |",
        ]
        for st in STAGES:
            lines.append(f"| **`{st['code']}` · {st['title']}** | {stage_counts[st['id']]} | {st['desc']} |")
        lines.extend([
            "",
            "> In the tables below, the **Loop** column shows which stages each entry covers: `01` Collect · `02` Distill · `03` Consume · `04` Update.",
            "",
            "---",
            "",
            "## Strict Scope & Exclusion Policy",
            "",
            'Most "context" and "memory" lists mix in general agent frameworks, chat apps, and RAG tutorials. This catalog enforces a hard boundary:',
            "",
            "- **Included**: Personal data capture & lifelogging, dedicated memory/context storage & retrieval engines, personal knowledge/code context compilers, context protocols & diagnostics, empirical **context consumption** evidence, and documented **failure modes / pivots / graveyards**.",
            "- **Excluded**: General-purpose AI agent runtimes & desktop AI OSes (e.g., OpenClaw, Claude Code, Hermes, Rowboat), generic workflow orchestrators (n8n), generic web scrapers, and marketing pages without primary sources.",
            "",
            "---",
            "",
            "## Contents",
            "",
        ])

    for cat in CATEGORIES:
        cnt = len(by_cat[cat["id"]])
        anchor = cat["title"].lower().replace("&", "").replace("(", "").replace(")", "").replace(",", "").replace(" ", "-")
        while "--" in anchor:
            anchor = anchor.replace("--", "-")
        label = f"{cat['title']}（{cat['zh']}）" if zh else cat["title"]
        lines.append(f"- [{label}](#{anchor}) ({cnt})")

    recent = sorted(
        items,
        key=lambda x: (x.get("published_at") or x.get("discovered_at") or "", int(x.get("stars") or 0)),
        reverse=True,
    )[:6]
    if recent:
        lines.extend(["", "---", "", "## Recently Reviewed Highlights" if not zh else "## 最新入库精选", ""])
        for it in recent:
            sig = format_stars(it)
            loop_str = format_stage_pills(it.get("stages") or [])
            lines.append(f"- {format_links(it)} ({sig} · {loop_str}) — {md_escape(truncate(it['summary'], 120))}")

    lines.extend(["", "---", ""])

    for cat in CATEGORIES:
        cid = cat["id"]
        cat_items = by_cat[cid]
        lines.append(f"## {cat['title']}")
        lines.append("")
        lines.append(f"*{cat['zh']} — {cat['desc']}*" if zh else f"*{cat['desc']}*")
        lines.append("")

        if not cat_items:
            lines.append("_Pending initial human review batch._")
            lines.append("")
            continue

        if cat["table_style"] == "project":
            lines.append("| Project | Signal | Loop | Local-First | Storage / Channels | Status | Summary & Objective Note |")
            lines.append("| :--- | ---: | :---: | :---: | :--- | :---: | :--- |")
            for it in cat_items:
                proj = format_links(it)
                signal = format_stars(it)
                loop_str = format_stage_pills(it.get("stages") or [])
                local = LOCAL_BADGE.get(it["local_first"], "—")
                meta_parts = [p for p in [it.get("channels"), it.get("storage")] if p]
                meta = md_escape(" · ".join(meta_parts)) if meta_parts else "—"
                st = STATUS_BADGE.get(it["status"], it["status"])
                note_parts = [p for p in [md_escape(it["summary"])] if p]
                if it.get("why_it_matters"):
                    note_parts.append(f"**Note**: {md_escape(it['why_it_matters'])}")
                lines.append(f"| {proj} | {signal} | {loop_str} | {local} | {meta} | {st} | {' '.join(note_parts)} |")
        else:
            lines.append("| Source / Case | Signal / Date | Loop | Type | Status | Core Finding & Takeaway |")
            lines.append("| :--- | ---: | :---: | :---: | :---: | :--- |")
            for it in cat_items:
                proj = format_links(it)
                signal = format_stars(it)
                disc = md_escape(it.get("discovered_at") or "")
                if signal == "—":
                    signal = disc or "—"
                elif disc and it["kind"] in {"paper", "hn", "article"} and disc not in signal:
                    signal = f"{signal} · {disc}"
                loop_str = format_stage_pills(it.get("stages") or [])
                kind_label = it["kind"].upper() if it["kind"] == "hn" else it["kind"].capitalize()
                st = STATUS_BADGE.get(it["status"], it["status"])
                note_parts = [p for p in [md_escape(it["summary"])] if p]
                if it.get("why_it_matters"):
                    note_parts.append(f"**Takeaway**: {md_escape(it['why_it_matters'])}")
                lines.append(f"| {proj} | {signal} | {loop_str} | {kind_label} | {st} | {' '.join(note_parts)} |")

        lines.append("")

    if zh:
        lines.extend([
            "---",
            "",
            "## 结构化数据与贡献",
            "",
            "- **机器可读 JSON**：所有已审核条目同步保存在 [`data/catalog.json`](data/catalog.json)，包含每条目的四板块 `stages` 映射，方便 Agent 或脚本直接消费。",
            "- **更新机制**：工作日自动化定时扫描 GitHub、Hacker News 与 arXiv/OpenAlex，自动过滤通用 Agent 杂音并进入本地审核工作台，所有条目必须经人工把关后才会合入发布。",
            "- **提交 PR**：详见 [`CONTRIBUTING.md`](CONTRIBUTING.md)，修改 `data/catalog.json` 后运行 `python3 scripts/render_readme.py` 即可同步刷新双语 README 与四板块 SVG 看板。",
            "",
        ])
    else:
        lines.extend([
            "---",
            "",
            "## Machine-Readable Catalog & Contributing",
            "",
            "- **Structured JSON**: Every reviewed entry (including its 4-stage `stages` mapping) is available in [`data/catalog.json`](data/catalog.json) for researchers and agents.",
            "- **How this list is updated**: Weekday automated discovery scans GitHub, Hacker News, and arXiv/OpenAlex, filters out general agent runtimes, and queues candidates for manual human review before anything is merged.",
            "- **Submit an entry**: See [`CONTRIBUTING.md`](CONTRIBUTING.md). Edit `data/catalog.json` and run `python3 scripts/render_readme.py` to regenerate the SVG board and bilingual READMEs.",
            "",
        ])
    if zh:
        lines.extend([
            "---",
            "",
            "## 维护组织 · Raw Memory 开源生态",
            "",
            "| 仓库 | 定位 | 说明 |",
            "| :--- | :---: | :--- |",
            "| **[rawmemory/awesome-personal-context](https://github.com/rawmemory/awesome-personal-context)** | 中立研究图谱 | 严格人工审核的纯个人上下文生态目录 *（当前仓库）* |",
            "| **[rawmemory/raw-memory](https://github.com/rawmemory/raw-memory)** | 核心引擎 + App | 本地优先个人记忆引擎、`Raw Memory.app`、CLI/MCP 与 Touch ID Vault |",
            "| **[rawmemory/record-for-agent-skill](https://github.com/rawmemory/record-for-agent-skill)** | 官方语音 Skill | 零 API 离线转写与双因子说话人识别 Skill |",
            "",
        ])
    else:
        lines.extend([
            "---",
            "",
            "## Maintained by Raw Memory",
            "",
            "| Repository | Role | Description |",
            "| :--- | :---: | :--- |",
            "| **[rawmemory/awesome-personal-context](https://github.com/rawmemory/awesome-personal-context)** | Open Research | Neutral, human-reviewed Personal Context catalog *(you are here)* |",
            "| **[rawmemory/raw-memory](https://github.com/rawmemory/raw-memory)** | Core + App | Local-first personal memory engine, `Raw Memory.app`, CLI/MCP &amp; Touch ID Vault |",
            "| **[rawmemory/record-for-agent-skill](https://github.com/rawmemory/record-for-agent-skill)** | Official Skill | Zero-API offline transcription &amp; dual-factor speaker diarization skill |",
            "",
        ])
    return "\n".join(lines)


def render_to_disk(
    catalog_path: Path = CATALOG_PATH,
    readme_path: Path = README_PATH,
    readme_zh_path: Optional[Path] = None,
    svg_path: Optional[Path] = None,
) -> str:
    catalog = load_json(catalog_path, {"schema_version": 1, "updated_at": utc_today(), "items": []})
    en_text = render_readme_text(catalog, lang="en")
    readme_path.write_text(en_text, encoding="utf-8")

    zh_target = readme_zh_path if readme_zh_path is not None else (readme_path.parent / "README.zh-CN.md")
    zh_target.write_text(render_readme_text(catalog, lang="zh"), encoding="utf-8")

    svg_target = svg_path if svg_path is not None else (readme_path.parent / "assets" / "context-loop-board.svg")
    svg_target.parent.mkdir(parents=True, exist_ok=True)
    svg_target.write_text(render_board_svg(catalog), encoding="utf-8")
    return en_text


def main() -> int:
    parser = argparse.ArgumentParser(description="Render bilingual READMEs and 4-stage SVG board from data/catalog.json.")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if generated files are out of date.")
    args = parser.parse_args()

    catalog = load_json(CATALOG_PATH, {"schema_version": 1, "updated_at": utc_today(), "items": []})
    expected_en = render_readme_text(catalog, lang="en")
    expected_zh = render_readme_text(catalog, lang="zh")
    expected_svg = render_board_svg(catalog)

    if args.check:
        checks = [
            (README_PATH, expected_en),
            (README_ZH_PATH, expected_zh),
            (BOARD_SVG_PATH, expected_svg),
        ]
        stale = [p.name for p, exp in checks if (p.read_text(encoding="utf-8") if p.exists() else "") != exp]
        if stale:
            print(f"Out of sync: {', '.join(stale)}. Run python3 scripts/render_readme.py.", file=sys.stderr)
            return 1
        print("README.md, README.zh-CN.md, and assets/context-loop-board.svg are in sync.")
        return 0

    render_to_disk(CATALOG_PATH, README_PATH, README_ZH_PATH, BOARD_SVG_PATH)
    print(f"Rendered README.md, README.zh-CN.md, and assets/context-loop-board.svg ({len(catalog.get('items') or [])} entries).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
