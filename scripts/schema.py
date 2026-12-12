from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
from urllib.parse import urlparse, urlunparse

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
CATALOG_PATH = DATA_DIR / "catalog.json"
README_PATH = REPO_ROOT / "README.md"
REVIEW_STATE_DIR = REPO_ROOT / ".review-state"
INBOX_PATH = REVIEW_STATE_DIR / "inbox.json"
REJECTED_PATH = REVIEW_STATE_DIR / "rejected.json"
RUNS_LOG_PATH = REVIEW_STATE_DIR / "runs.jsonl"

CATEGORIES: List[Dict[str, str]] = [
    {
        "id": "capture",
        "title": "Capture & Lifelogging",
        "zh": "个人多通道采集与 Lifelogging",
        "desc": "Collecting raw personal context across screen, audio/meetings, browser history, location, messaging, bookmarks, and wearables.",
        "table_style": "project",
    },
    {
        "id": "memory",
        "title": "Pure Context & Memory Engines",
        "zh": "纯 Context / Memory 存储、建模与检索引擎",
        "desc": "Dedicated personal and cross-agent memory layers: local Markdown/SQLite stores, bi-temporal knowledge graphs, decay, and hybrid retrieval.",
        "table_style": "project",
    },
    {
        "id": "compilers",
        "title": "Knowledge, Wiki & Code Context Compilers",
        "zh": "知识库、Wiki 与代码 Context 编译器",
        "desc": "Compiling personal notes, docs, databases, and repositories into clean, high-signal, token-efficient LLM context.",
        "table_style": "project",
    },
    {
        "id": "protocols",
        "title": "Context Protocols, Compression & Diagnostics",
        "zh": "Context 协议、Token 压缩与退化诊断",
        "desc": "User-owned context specifications, MCP-to-CLI schema compression, and tools for diagnosing context rot.",
        "table_style": "project",
    },
    {
        "id": "consumption",
        "title": "Holistic Context Consumption (Scenarios & Evidence)",
        "zh": "基于全面 Context 的下游消费场景与实证",
        "desc": "Peer-reviewed papers, benchmarks, and real products proving what comprehensive personal context unlocks once captured.",
        "table_style": "evidence",
    },
    {
        "id": "enterprise",
        "title": "Enterprise & Data Context Layers (Reference)",
        "zh": "企业与数据语义上下文层（对照参考）",
        "desc": "Governed semantic context layers at organization scale — useful reference points for citations, permissions, and monetization.",
        "table_style": "project",
    },
    {
        "id": "graveyard",
        "title": "Graveyard, Pivots & Failure Modes",
        "zh": "停更墓地、关键转型与现实反噬案例",
        "desc": "Archived projects, strategic pivots, privacy trust failures, and empirical backlash studies — honest counter-evidence on why personal context fails.",
        "table_style": "evidence",
    },
]

CATEGORY_IDS = {c["id"] for c in CATEGORIES}
CATEGORY_MAP = {c["id"]: c for c in CATEGORIES}

STAGES: List[Dict[str, str]] = [
    {
        "id": "collect",
        "code": "01",
        "title": "Collect Context",
        "zh": "01 · 收集 Context",
        "short": "Collect",
        "desc": "Capture raw personal signals across screen, audio, meetings, browser, location, bookmarks, and wearables.",
    },
    {
        "id": "distill",
        "code": "02",
        "title": "Distill Memory",
        "zh": "02 · 沉淀 Memory",
        "short": "Distill",
        "desc": "Compile and store raw streams into durable memory: Markdown, SQLite, graphs, wikis, profiles, and packs.",
    },
    {
        "id": "consume",
        "code": "03",
        "title": "Consume Memory",
        "zh": "03 · 消费 Memory",
        "short": "Consume",
        "desc": "Turn stored memory into utility: hybrid recall, MCP/CLI serving, proactive push, overlays, and ranking.",
    },
    {
        "id": "update",
        "code": "04",
        "title": "Update Memory",
        "zh": "04 · 更新 Memory",
        "short": "Update",
        "desc": "Keep memory accurate over time: bi-temporal invalidation, decay, Git diff versioning, self-evolution, and rot diagnostics.",
    },
]

STAGE_ORDER = [s["id"] for s in STAGES]
STAGE_IDS = set(STAGE_ORDER)
STAGE_MAP = {s["id"]: s for s in STAGES}

VALID_KINDS = {"github", "paper", "hn", "product", "spec", "article"}
VALID_LOCAL_FIRST = {"yes", "hybrid", "no", "n/a"}
VALID_STATUSES = {
    "active",
    "pivoted",
    "slowing",
    "stale",
    "archived",
    "acquired",
    "research",
    "case-study",
}

# Explicit non-context general agent runtimes / workflow engines / scrapers to exclude automatically.
EXCLUDED_GITHUB_REPOS = {
    "openclaw/openclaw",
    "nousresearch/hermes-agent",
    "anthropics/claude-code",
    "obra/superpowers",
    "n8n-io/n8n",
    "rowboatlabs/rowboat",
    "redplanethq/core",
    "stablyai/orca",
    "firecrawl/firecrawl",
    "morluto/rea",
    "tobi/try",
    "najmuzzaman-mohammad/gawkbot",
    "langchain-ai/langchain",
    "microsoft/autogen",
    "crewaiinc/crewai",
    "run-llama/llama_index",
    "langgenius/dify",
    "open-webui/open-webui",
    "all-hands-ai/openhands",
    "cline/cline",
    "continuedev/continue",
    "getcursor/cursor",
    "bytedance/deer-flow",
    "agno-agi/agno",
    "pydantic/pydantic-ai",
    "openai/codex",
    "google-gemini/gemini-cli",
    "anomalyco/opencode",
    "deepmyst/mysti",
    "synth-inc/onit",
    "significant-gravitas/autogpt",
    "affaan-m/everything-claude-code",
}

NON_CONTEXT_KEYWORDS = [
    "workflow automation platform",
    "personal ai os",
    "reverse engineer anything",
    "coding agent cli",
    "agentic skills framework",
    "multi-agent orchestration framework",
    "autonomous coding agent",
    "claude desktop alternative",
    "chatgpt desktop",
    "claude code config",
    "autonomous ai agents",
    "build, deploy, and run ai agents",
]


def utc_today() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def normalize_url(raw_url: str) -> str:
    url = (raw_url or "").strip()
    if not url:
        return ""
    parsed = urlparse(url)
    scheme = (parsed.scheme or "https").lower()
    netloc = parsed.netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    path = parsed.path.rstrip("/")
    # Canonicalize arXiv version suffixes (/abs/2611.13457v2 -> /abs/2611.13457)
    if netloc == "arxiv.org":
        path = re.sub(r"v\d+$", "", path)
        scheme = "https"
    # Canonicalize GitHub repo URLs
    if netloc == "github.com":
        parts = [p for p in path.split("/") if p]
        if len(parts) >= 2:
            path = f"/{parts[0].lower()}/{parts[1].lower()}"
    query = parsed.query if netloc == "news.ycombinator.com" else ""
    return urlunparse((scheme, netloc, path, "", query, ""))


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", (text or "").strip().lower()).strip("-")
    return s[:64] or "item"


def extract_github_repo(url: str) -> str:
    parsed = urlparse((url or "").strip())
    if parsed.netloc.lower() not in {"github.com", "www.github.com"}:
        return ""
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) >= 2 and parts[0].lower() not in {"orgs", "topics", "search", "sponsors"}:
        return f"{parts[0]}/{parts[1].removesuffix('.git')}"
    return ""


def is_excluded_candidate(repo: str, title: str, desc: str) -> Tuple[bool, str]:
    repo_l = (repo or "").strip().lower()
    if repo_l and repo_l in EXCLUDED_GITHUB_REPOS:
        return True, f"Excluded non-context repo: {repo}"
    blob = f"{title} {desc}".lower()
    for kw in NON_CONTEXT_KEYWORDS:
        if kw in blob:
            return True, f"Matched non-context exclusion keyword: {kw}"
    return False, ""


def infer_stages(category: str, title: str, desc: str) -> List[str]:
    blob = f"{title} {desc}".lower()
    found: List[str] = []
    if category == "capture" or any(k in blob for k in ["capture", "record", "lifelog", "gps", "bookmark", "meeting note", "wearable", "screen history", "time tracker", "observer"]):
        found.append("collect")
    if category in {"memory", "compilers", "enterprise"} or any(k in blob for k in ["memory", "knowledge graph", "wiki", "markdown", "profile", "storage", "compile", "packs your entire"]):
        found.append("distill")
    if category in {"consumption", "protocols"} or any(k in blob for k in ["search", "retriev", "recall", "mcp", "proactive", "ranking", "overlay", "query", "inject", "assistant", "benchmark"]):
        found.append("consume")
    if any(k in blob for k in ["self-evolving", "self-improving", "forgetting", "decay", "bi-temporal", "temporal", "git based", "diff", "context rot", "context-rot", "learns", "consolidat", "revok", "evolv"]):
        found.append("update")
    if not found:
        if category == "capture":
            found = ["collect"]
        elif category == "consumption":
            found = ["consume"]
        elif category == "protocols":
            found = ["consume"]
        else:
            found = ["distill"]
    return [s for s in STAGE_ORDER if s in set(found)]


def sanitize_item(raw: Dict[str, Any], *, keep_review_fields: bool = False) -> Dict[str, Any]:
    url = str(raw.get("url") or "").strip()
    repo = str(raw.get("repo") or extract_github_repo(url)).strip()
    title = str(raw.get("title") or (repo.split("/")[-1] if repo else "Untitled")).strip()
    category = str(raw.get("category") or "memory").strip().lower()
    if category not in CATEGORY_IDS:
        category = "memory"

    kind = str(raw.get("kind") or ("github" if repo else "article")).strip().lower()
    if kind not in VALID_KINDS:
        kind = "article"

    local_first = str(raw.get("local_first") or ("n/a" if kind in {"paper", "article", "hn"} else "hybrid")).strip().lower()
    if local_first not in VALID_LOCAL_FIRST:
        local_first = "n/a"

    status = str(raw.get("status") or ("research" if kind == "paper" else "active")).strip().lower()
    if status not in VALID_STATUSES:
        status = "active"

    stars_val = raw.get("stars")
    stars: Optional[int]
    if stars_val is None or stars_val == "":
        stars = None
    else:
        try:
            stars = int(stars_val)
        except (TypeError, ValueError):
            stars = None

    raw_stages = raw.get("stages")
    if isinstance(raw_stages, list):
        cleaned_stages = [s for s in STAGE_ORDER if s in {str(x).strip().lower() for x in raw_stages}]
    else:
        cleaned_stages = []
    if not cleaned_stages:
        cleaned_stages = infer_stages(category, title, str(raw.get("summary") or ""))

    item_id = str(raw.get("id") or slugify(repo or title)).strip()
    item: Dict[str, Any] = {
        "id": item_id,
        "title": title,
        "repo": repo,
        "url": url,
        "secondary_url": str(raw.get("secondary_url") or "").strip(),
        "secondary_label": str(raw.get("secondary_label") or "").strip(),
        "category": category,
        "stages": cleaned_stages,
        "kind": kind,
        "summary": str(raw.get("summary") or "").strip(),
        "why_it_matters": str(raw.get("why_it_matters") or "").strip(),
        "channels": str(raw.get("channels") or "").strip(),
        "local_first": local_first,
        "storage": str(raw.get("storage") or "").strip(),
        "license": str(raw.get("license") or "").strip(),
        "status": status,
        "stars": stars,
        "metric_label": str(raw.get("metric_label") or "").strip(),
        "source_type": str(raw.get("source_type") or kind).strip(),
        "discovered_at": str(raw.get("discovered_at") or utc_today()).strip(),
    }
    if raw.get("published_at"):
        item["published_at"] = str(raw["published_at"]).strip()
    if keep_review_fields:
        review_status = str(raw.get("review_status") or "pending").strip().lower()
        if review_status not in {"pending", "approved", "rejected"}:
            review_status = "pending"
        item["review_status"] = review_status
        flags = raw.get("red_flags")
        item["red_flags"] = [str(f).strip() for f in flags if str(f).strip()] if isinstance(flags, list) else []
        item["reviewer_note"] = str(raw.get("reviewer_note") or "").strip()
    return item


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json_atomic(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".{os.getpid()}.tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write("\n")
    tmp.replace(path)


def ensure_review_state_files() -> None:
    REVIEW_STATE_DIR.mkdir(parents=True, exist_ok=True)
    if not INBOX_PATH.exists():
        save_json_atomic(INBOX_PATH, {"schema_version": 1, "updated_at": utc_now_iso(), "items": []})
    if not REJECTED_PATH.exists():
        save_json_atomic(REJECTED_PATH, {"schema_version": 1, "updated_at": utc_now_iso(), "items": []})
