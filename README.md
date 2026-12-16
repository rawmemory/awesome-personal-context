<p align="center">
  <a href="https://github.com/rawmemory/awesome-personal-context">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/awesome-personal-context-banner-dark.png" />
      <source media="(prefers-color-scheme: light)" srcset="assets/awesome-personal-context-banner-light.png" />
      <img src="assets/awesome-personal-context-banner.png" alt="Awesome Personal Context — 4-Stage Curated Catalog" width="100%" />
    </picture>
  </a>
</p>

<h1 align="center">Awesome Personal Context</h1>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg" alt="License: CC0-1.0" /></a>
  <img src="https://img.shields.io/badge/Reviewed_Entries-76-10b981.svg" alt="Reviewed Entries" />
  <img src="https://img.shields.io/badge/Updated-2026--12--16-1f2937.svg" alt="Last Updated" />
</p>

<p align="center">
  <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="https://github.com/rawmemory">Raw Memory Org</a> · <a href="data/catalog.json">Catalog JSON</a> · <a href="https://github.com/rawmemory/awesome-personal-context/issues/new?template=submit_entry.yml">Submit Entry</a> · <a href="CONTRIBUTING.md">Contributing</a>
</p>

A strictly curated, human-reviewed catalog of **pure Personal Context** systems — mapped across the **4-stage Personal Memory Loop (`Collect Context → Distill Memory → Consume Memory → Update Memory`)**, including downstream consumption evidence and honest failure modes.

> **Transparency Note**: Maintained as an open, neutral research catalog by the [Raw Memory](https://rawmemory.app) team. Every entry is manually reviewed before publication; Raw Memory itself is listed under the exact same objective criteria as every other project.

---

## 4-Stage Closed-Loop Landscape

![Personal Context 4-Stage Closed-Loop Board](assets/context-loop-board.svg)

| Stage | Systems Covered | Focus |
| :--- | ---: | :--- |
| **`01` · Collect Context** | 25 | Capture raw personal signals across screen, audio, meetings, browser, location, bookmarks, and wearables. |
| **`02` · Distill Memory** | 53 | Compile and store raw streams into durable memory: Markdown, SQLite, graphs, wikis, profiles, and packs. |
| **`03` · Consume Memory** | 51 | Turn stored memory into utility: hybrid recall, MCP/CLI serving, proactive push, overlays, and ranking. |
| **`04` · Update Memory** | 25 | Keep memory accurate over time: bi-temporal invalidation, decay, Git diff versioning, self-evolution, and rot diagnostics. |

> In the tables below, the **Loop** column shows which stages each entry covers: `01` Collect · `02` Distill · `03` Consume · `04` Update.

---

## Strict Scope & Exclusion Policy

Most "context" and "memory" lists mix in general agent frameworks, chat apps, and RAG tutorials. This catalog enforces a hard boundary:

- **Included**: Personal data capture & lifelogging, dedicated memory/context storage & retrieval engines, personal knowledge/code context compilers, context protocols & diagnostics, empirical **context consumption** evidence, and documented **failure modes / pivots / graveyards**.
- **Excluded**: General-purpose AI agent runtimes & desktop AI OSes (e.g., OpenClaw, Claude Code, Hermes, Rowboat), generic workflow orchestrators (n8n), generic web scrapers, and marketing pages without primary sources.

---

## Contents

- [Capture & Lifelogging](#capture-lifelogging) (13)
- [Pure Context & Memory Engines](#pure-context-memory-engines) (30)
- [Knowledge, Wiki & Code Context Compilers](#knowledge-wiki-code-context-compilers) (12)
- [Context Protocols, Compression & Diagnostics](#context-protocols-compression-diagnostics) (3)
- [Holistic Context Consumption (Scenarios & Evidence)](#holistic-context-consumption-scenarios-evidence) (10)
- [Enterprise & Data Context Layers (Reference)](#enterprise-data-context-layers-reference) (5)
- [Graveyard, Pivots & Failure Modes](#graveyard-pivots-failure-modes) (3)

---

## Recently Reviewed Highlights

- **[openknowledge](https://github.com/inkeep/openknowledge)** · [Site](https://openknowledge.ai) (5,008★ · `02`) — Beautiful, AI-native markdown IDE and LLM wiki
- **[note67](https://github.com/ZapYap-com/note67)** · [Site](https://note67.com) (230★ · `01` `03`) — A private, local meeting notes assistant. Capture audio, transcribe locally with Whisper, and generate AI-powered summa…
- **[memexa](https://github.com/labazhou2024/memexa)** · [Site](https://memexa.cn) (62★ · `02`) — A traceable personal memory layer that carries verified state across apps, models, and AI agents.
- **[TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)** · [Site](https://tencentdb-agent-memory.com/) (31,511★ · `02`) — TencentDB Agent Memory is a team-level memory hub for AI Agents — turning conversations, docs, and code into four reusa…
- **[claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian)** · [Site](skool.com/ai-marketing-hub-pro) (17,167★ · `02`) — Self-organizing AI second brain for Obsidian + Claude Code. Drop any source and Claude reads, links, and files it into…
- **[billion-context](https://github.com/ranxianglei/billion-context)** (9,423★ · `02`) — A context-compression plugin for month-long single sessions (billions of tokens)  and small context windows (a 100K con…

---

## Capture & Lifelogging

*Collecting raw personal context across screen, audio/meetings, browser history, location, messaging, bookmarks, and wearables.*

| Project | Signal | Loop | Local-First | Storage / Channels | Status | Summary & Objective Note |
| :--- | ---: | :---: | :---: | :--- | :---: | :--- |
| **[Karakeep](https://github.com/karakeep-app/karakeep)** · [Site](https://karakeep.com) | 31,271★ | `01` `02` | Yes | Links / Notes / Images · Self-hosted DB | Active | A self-hostable bookmark-everything app (links, notes and images) with AI-based automatic tagging and full text search **Note**: Open-source benchmark for active bookmark-everything personal context capture with AI auto-tagging. |
| **[Screenpipe](https://github.com/screenpipe/screenpipe)** · [YC S26 HN (88 pts)](https://news.ycombinator.com/item?id=49024620) | 22,785★ | `01` `03` | Yes | 24/7 Screen OCR + Audio · Local SQLite | Pivoted | YC (S26) \| Screenpipe finds the work worth automating \| Continuously record computer work locally, discover recurring workflows, and hand the result to any agent you already use. **Note**: Pivoted in YC S26 from raw screen-search capture to recurring workflow discovery for agents — strong evidence that capture-only struggles to retain. |
| **[ActivityWatch](https://github.com/ActivityWatch/activitywatch)** · [Site](https://activitywatch.net/) | 20,099★ | `01` | Yes | Active Window / App Focus · Local SQLite | Active | The best free and open-source automated time tracker. Cross-platform, extensible, privacy-focused. **Note**: Zero-hype, battle-tested local desktop activity telemetry collector. |
| **[Omi](https://github.com/BasedHardware/omi)** · [Site](https://omi.me) | 14,184★ | `01` `03` | Hybrid | Wearable Audio + Screen · Mobile / Cloud | Active | AI that sees your screen, listens to your conversations and tells you what to do **Note**: Leading open-source ambient wearable capture hardware for offline conversations. |
| **[Dawarich](https://github.com/Freika/dawarich)** · [Site](https://dawarich.app) | 11,144★ | `01` | Yes | GPS / Location History · Self-hosted Postgres | Active | Your favorite self-hostable alternative to Google Timeline (Google Location History) **Note**: Self-hosted Google Timeline replacement; proves physical-location context sovereignty has real pull. |
| **[Windrecorder](https://github.com/yuka-friends/Windrecorder)** | 3,989★ | `01` `03` | Yes | Screen Video + OCR · Local Video + DB | Active | Windrecorder is a memory search app by records everything on your screen in small size, to let you rewind what you have seen, query through OCR text or image description, and get activity statistics, like Microsoft's Windows Recall or Rewind. **Note**: Compact local visual memory rewind (Windows Recall style), focused on personal lookup rather than multi-agent serving. |
| **[OpenRecall](https://github.com/openrecall/openrecall)** | 2,988★ | `01` `03` | Yes | Desktop Screenshots + OCR · Local Embeddings | Slowing | OpenRecall is a fully open-source, privacy-first alternative to proprietary solutions like Microsoft's Windows Recall. With OpenRecall, you can easily access your digital history, enhancing your memory and productivity without compromising your privacy. **Note**: Privacy-first open alternative to Windows Recall; slowing commit cadence. |
| **[Promnesia](https://github.com/karlicoss/promnesia)** · [Site](https://beepb00p.xyz/promnesia.html) | 1,920★ | `01` `03` | Yes | Browser Overlay over Personal History · Local SQLite | Active | Another piece of your extended mind **Note**: Rare example of zero-prompt in-situ consumption: surfaces where you previously read or discussed the exact URL you are visiting. |
| **[Overland-iOS](https://github.com/aaronpk/Overland-iOS)** · [Site](https://overland.p3k.app) | 756★ | `01` | Yes | iOS Background GPS · Self-hosted Endpoint | Active | 📌 GPS logger for iOS devices **Note**: Lightweight open-source iOS background location sensor. |
| **[ScreenMind](https://github.com/ayushh0110/ScreenMind)** · [Site](https://screenmind.space/) | 251★ | `01` `02` `03` | Yes | — | Active | AI-powered screen memory — captures, analyzes, and lets you search/chat your screen history. Powered by Gemma 4 . 100% local, 100% private. |
| **[note67](https://github.com/ZapYap-com/note67)** · [Site](https://note67.com) | 230★ | `01` `03` | Hybrid | — | Active | A private, local meeting notes assistant. Capture audio, transcribe locally with Whisper, and generate AI-powered summaries — all on your device. |
| **[Granola (Desktop + Apple Watch)](https://www.granola.ai/blog/granola-for-apple-watch)** · [HN](https://news.ycombinator.com/item?id=49089026) | — | `01` `02` | Hybrid | Meetings + Apple Watch · Commercial Cloud + Local Audio | Active | Botless meeting notepad combining sparse user bullet notes with local system audio — expanded in July 2026 to offline Apple Watch voice capture. **Note**: Commercial proof that augmenting user intent (rough notes) with ambient audio outperforms raw full-transcript dumps. |
| **[Hyprnote (YC S25)](https://news.ycombinator.com/item?id=44725306)** | Launch HN 270 pts | `01` `02` | Yes | Local Meetings · Local | Active | Open-source local-first AI meeting notetaker (Launch HN 270 pts / 180 comments). **Note**: Strong HN reception validates privacy-sensitive meeting capture without bots. |

## Pure Context & Memory Engines

*Dedicated personal and cross-agent memory layers: local Markdown/SQLite stores, bi-temporal knowledge graphs, decay, and hybrid retrieval.*

| Project | Signal | Loop | Local-First | Storage / Channels | Status | Summary & Objective Note |
| :--- | ---: | :---: | :---: | :--- | :---: | :--- |
| **[claude-mem](https://github.com/thedotmack/claude-mem)** · [Site](https://claude-mem.ai) | 123,034★ | `01` `02` `03` `04` | Yes | Coding Agent Sessions · Local Compressed Context | Active | Persistent Context Across Sessions for Every Agent –  Captures everything your agent does during sessions, compresses it with AI, and injects relevant context back into future sessions. Works with Claude Code, OpenClaw, Codex, Gemini, Hermes, Copilot, OpenCode + More **Note**: Category leader (122k★) for cross-session coding agent memory (Claude Code, Codex, Gemini, OpenClaw); focused on agent sessions rather than personal life channels. |
| **[Hindsight](https://github.com/hindsightai/hindsight)** · [Site](https://hindsight.ai/oss) | 73,705★ | `02` `03` `04` | Hybrid | Agent Memory Engine · Self-learning Memory Store | Active | Hindsight: Agent Memory That Learns **Note**: Major MIT-licensed contender (68k★) positioned as 'Agent Memory That Learns' — key peer to benchmark. |
| **[Mem0](https://github.com/mem0ai/mem0)** · [Site](https://mem0.ai) | 70,539★ | `02` `03` `04` | Hybrid | Developer SDK / API · Vector + Graph | Active | The Memory Layer for AI Agents - Drop-in memory infrastructure for AI agents and apps. Context that persists. Built for production. **Note**: Default B2D memory layer mindshare (70k★), primarily developer infrastructure rather than an end-user personal capture desktop app. |
| **[OpenViking](https://github.com/volcengine/OpenViking)** · [Site](https://openviking.ai) | 43,707★ | `02` `03` `04` | Hybrid | Memory + Knowledge + Skills · Context Database | Active | Self-evolving Context Database for AI Agents. Unify Agent Memory, Knowledge RAG and Skills. **Note**: ByteDance Volcengine's open-source context database unifying memory, RAG, and skills. |
| **[Cognee](https://github.com/topoteretes/cognee)** · [Site](https://www.cognee.ai) | 34,021★ | `02` `03` | Hybrid | Docs / Agent Pipelines · Knowledge Graph + Vector | Active | Cognee is the open-source AI memory platform for agents. Give your AI agents persistent long-term memory with small models for free **Note**: Mature Extract-Cognify-Load (ECL) graph memory platform emphasizing small-model efficiency. |
| **[Graphiti (Zep)](https://github.com/getzep/graphiti)** · [Site](https://help.getzep.com/graphiti) | 33,581★ | `02` `03` `04` | Hybrid | Real-time Temporal Events · Bi-temporal Knowledge Graph | Active | Build Real-Time Knowledge Graphs for AI Agents **Note**: Reference architecture for bi-temporal fact validity and superseding outdated personal facts. |
| **[Supermemory](https://github.com/supermemoryai/supermemory)** · [Site](https://supermemory.ai/docs) | 32,213★ | `01` `02` `03` | Yes | Web / Docs / Connectors · Local or Cloud Memory API | Active | Memory and context engine + app that is extremely fast, scalable, and can be run fully locally. The Memory API for the AI era. **Note**: Expanded from cloud personal second-brain into a fully local MIT memory engine + app (32k★). |
| **[qmd](https://github.com/tobi/qmd)** | 32,079★ | `03` | Yes | Local Docs / Notes / Meetings · Local Hybrid CLI Index | Active | mini cli search engine for your docs, knowledge bases, meeting notes, whatever. Tracking current sota approaches while being all local **Note**: By Shopify CEO Tobi Lütke (32k★ MIT) — proves strong developer pull for ultra-light, all-local hybrid search CLI over personal notes. |
| **[Letta (ex-MemGPT)](https://github.com/letta-ai/letta)** · [Site](https://docs.letta.com/) | 25,743★ | `02` `03` `04` | Hybrid | Tiered Agent Memory · Paged State / DB | Active | Platform for stateful agents: AI with advanced memory that can learn and self-improve over time. **Note**: Pioneered OS-style virtual context paging; evolved into a broader stateful agent platform. |
| **[Memvid](https://github.com/memvid/memvid)** · [Site](https://www.memvid.com) | 17,461★ | `02` `03` | Yes | Portable Memory File · Single-file Portable Store | Active | Memory layer for AI Agents. Replace complex RAG pipelines with a serverless, single-file memory layer. Give your agents instant retrieval and long-term memory. **Note**: Serverless single-file memory packaging narrative resonated strongly (17k★). |
| **[memU](https://github.com/NevaMind-AI/memU)** · [Site](https://memu.pro) | 14,676★ | `02` `03` `04` | Hybrid | — | Active | Personal memory across agents |
| **[EverOS](https://github.com/EverMind-AI/EverOS)** · [Site](https://evermind.ai/everos) | 14,099★ | `02` `03` `04` | Yes | Cross-Agent / Apps / Workflows · Markdown-native Local | Active | One portable memory layer for every AI agent: local-first, Markdown-native, user-owned, and self-evolving across apps, tools, and workflows. **Note**: 14k★ Apache-2.0 direct peer: local-first, Markdown-native, user-owned, portable self-evolving memory layer across agents. |
| **[MemOS](https://github.com/MemTensor/MemOS)** · [Site](https://memos.openmem.net) | 12,650★ | `02` `03` `04` | Hybrid | LLM & Agent Memory OS · Hybrid Retrieval + Skill Reuse | Active | Self-evolving memory OS for LLM & AI Agents: ultra-persistent memory, hybrid-retrieval, and cross-task skill reuse, with 35.24% token savings and DeepSeek Harness support. **Note**: Research-backed Memory OS claiming 35.24% token savings via hybrid retrieval and cross-task reuse. |
| **[Honcho](https://github.com/plastic-labs/honcho)** · [Site](https://honcho.dev/docs) | 8,507★ | `02` `04` | Hybrid | User Theory-of-Mind Modeling · Stateful Peer Model | Active | Memory library for building stateful agents **Note**: Differentiates by modeling implicit user psychology and preferences rather than raw factual logs. |
| **[Basic Memory](https://github.com/basicmachines-co/basic-memory)** · [Site](https://basicmemory.com) | 4,956★ | `02` `03` | Yes | Local Markdown + MCP · Markdown + SQLite Graph | Active | AI conversations that actually remember. Never re-explain your project to your AI again. Join our Discord: https://discord.gg/tyvKNccgqN **Note**: Clean local Markdown + MCP semantic graph ('Never re-explain your project to your AI again'). |
| **[Agent Beacon](https://github.com/Asymptote-Labs/agent-beacon)** · [Site](https://beacon.sh) | 4,499★ | `02` `03` `04` | Yes | Cross-Harness Agent Memory · Self-improving Local Layer | Active | The cross-harness, self-improving memory layer for AI agents. Join our community: https://discord.com/invite/zdNChS2fBu **Note**: MIT-licensed cross-harness memory layer bridging multiple coding/agent clients. |
| **[MemMachine](https://github.com/MemMachine/MemMachine)** · [Site](https://memmachine.ai) | 3,105★ | `02` `03` | Hybrid | — | Active | Universal memory layer for AI Agents. It provides scalable, extensible, and interoperable memory storage and retrieval to streamline AI agent state management for next-generation autonomous systems. |
| **[memsearch](https://github.com/zilliztech/memsearch)** · [Site](https://zilliztech.github.io/memsearch/) | 3,060★ | `02` `03` | Hybrid | — | Active | A persistent, unified memory layer for all your AI agents (e.g. Claude Code, Codex, DSH), backed by Markdown and Milvus. |
| **[Memobase](https://github.com/memodb-io/memobase)** · [Site](https://memobase.dev) | 2,978★ | `02` `04` | Hybrid | User Profile API · Structured Profile DB | Active | Profile-based long-term user memory backend built for structured persona persistence across LLM applications. **Note**: Structured user-profile alternative to flat chunk RAG. |
| **[memorix](https://github.com/AVIDS2/memorix)** · [Site](https://mem.rglens.com) | 990★ | `02` `03` | Hybrid | — | Active | Open-source cross-agent memory layer for coding agents via MCP. Compatible with Claude Code, Codex, Cursor, Windsurf, Gemini CLI, Antigravity, OpenClaw, Hermes Agent, Oh-my-Pi, Pi, Copilot, Kiro, OpenCode, and Trae. |
| **[iai-personal-memory-engine](https://github.com/CodeAbra/iai-personal-memory-engine)** | 933★ | `02` `04` | Hybrid | — | Active | A cyber brain for your AI. It never forgets a detail, remembers exactly what you said, and learns how you work over time. Free, local, works with Cursor, Claude Code, Codex, OpenClaw, Hermes and more. MIT. |
| **[Motorhead](https://github.com/getmetal/motorhead)** · [Site](https://getmetal.io) | 916★ | `02` `03` | Hybrid | Conversation Summarization · Rust Server / Redis | Active | 🧠 Motorhead is a memory and information retrieval server for LLMs. **Note**: Minimalist Rust memory & incremental summarization server for LLMs. |
| **[DiffMem](https://github.com/Growth-Kinetics/DiffMem)** | 910★ | `02` `04` | Yes | Git-Versioned Memory · Git Diffs | Active | Git Based Memory Storage for Conversational AI Agent **Note**: Uses Git commits/diffs for auditable, rollbackable conversational agent memory. |
| **[YourMemory](https://github.com/sachitrafa/YourMemory)** · [Site](https://yourmemoryai.xyz/) | 278★ | `02` `04` | Hybrid | Forgetting-Curve Decay · Decay-Weighted Memory | Active | Agentic AI memory with Ebbinghaus forgetting curve decay. +16pp better recall than Mem0 on LoCoMo. **Note**: Applies Ebbinghaus forgetting-curve decay; claims +16pp recall gain over Mem0 on LoCoMo. |
| **[link](https://github.com/gowtham0992/link)** · [Site](https://gowtham0992.github.io/link/) | 232★ | `02` `03` | Hybrid | — | Active | Local personal memory for LLM agents |
| **[mem-labs-workspace](https://github.com/cherquiaaron6-pixel/mem-labs-workspace)** | 119★ | `02` `03` | Hybrid | — | Active | Mem Labs Workspace: Searchable Personal Memory and Tagging for Windows |
| **[EverMe](https://github.com/EverMind-AI/EverMe)** · [Site](https://evermind.ai/everme) | 87★ | `03` `04` | Hybrid | — | Active | Open-source CLI and Agent plugin suite for EverMe — cross-device, cross-Agent personal memory for AI Agents. |
| **[memexa](https://github.com/labazhou2024/memexa)** · [Site](https://memexa.cn) | 62★ | `02` | Hybrid | — | Active | A traceable personal memory layer that carries verified state across apps, models, and AI agents. |
| **[Raw Memory](https://github.com/rawmemory/raw-memory)** · [Site](https://rawmemory.app) | 2★ | `01` `02` `03` `04` | Yes | Multi-channel Desktop + Vault · Local SQLite + Markdown + Vault | Active | Local-first personal raw data capture and evidence-gated AI memory engine (L0–L4 tiered vault, Touch ID blind grants, Hybrid BM25+RRF, 47-token CLI / Lite MCP). **Note**: Maintainer's own project — listed under identical objective criteria; combines multi-channel personal capture with tiered privacy vault. |
| **[Hyperspell](https://www.hyperspell.com)** · [GitHub Org](https://github.com/orgs/hyperspell/repositories) | — | `01` `02` `03` | Cloud | Gmail / Slack / Notion / Cal · Managed Cloud | Active | Cloud-connected personal context layer aggregating Gmail, Slack, Notion, and Calendar into a unified agent query API. **Note**: Representative cloud-OAuth aggregation model contrasting with local-first architectures. |

## Knowledge, Wiki & Code Context Compilers

*Compiling personal notes, docs, databases, and repositories into clean, high-signal, token-efficient LLM context.*

| Project | Signal | Loop | Local-First | Storage / Channels | Status | Summary & Objective Note |
| :--- | ---: | :---: | :---: | :--- | :---: | :--- |
| **[Khoj](https://github.com/khoj-ai/khoj)** · [Site](https://khoj.dev) | 38,442★ | `02` `03` | Yes | Personal Docs / Org / Web · Self-hosted Semantic Index | Active | Your AI second brain. Self-hostable. Get answers from the web or your docs. Build custom agents, schedule automations, do deep research. Turn any online or local LLM into your personal, autonomous AI (gpt, claude, gemini, llama, qwen, mistral). Get started - free. **Note**: Long-running self-hostable AI second brain over personal docs. |
| **[TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)** · [Site](https://tencentdb-agent-memory.com/) | 31,511★ | `02` | Hybrid | — | Active | TencentDB Agent Memory is a team-level memory hub for AI Agents — turning conversations, docs, and code into four reusable memory assets (Chat Memory, Skill, LLM-Wiki, Code-Graph) that are governed, shared, and equipped across agents and frameworks. |
| **[Repomix](https://github.com/yamadashy/repomix)** · [Site](https://repomix.com) | 29,939★ | `02` | Yes | Codebase → Single AI File · Compiled Text / XML | Active | 📦 Repomix is a powerful tool that packs your entire repository into a single, AI-friendly file. Perfect for when you need to feed your codebase to Large Language Models (LLMs) or other AI tools like Claude, ChatGPT, DeepSeek, Perplexity, Gemini, Gemma, Llama, Grok, and more. **Note**: 30k★ standard for deterministic static repository context compilation with token budgets. |
| **[claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian)** · [Site](skool.com/ai-marketing-hub-pro) | 17,167★ | `02` | Hybrid | — | Active | Self-organizing AI second brain for Obsidian + Claude Code. Drop any source and Claude reads, links, and files it into one connected knowledge graph of plain Markdown you own. AI note-taking, personal knowledge management (PKM), and an open-source Notion alternative. Based on Karpathy's LLM Wiki pattern. |
| **[billion-context](https://github.com/ranxianglei/billion-context)** | 9,423★ | `02` | Hybrid | — | Active | A context-compression plugin for month-long single sessions (billions of tokens)  and small context windows (a 100K context is enough), billion-context is all you need . |
| **[OpenKnowledge](https://github.com/inkeep/open-knowledge)** · [Show HN (381 pts)](https://news.ycombinator.com/item?id=48675435) | 5,008★ | `02` `04` | Yes | AI Markdown IDE + LLM Wiki · Markdown Wiki | Active | Beautiful, AI-native markdown IDE and LLM wiki **Note**: 381 pts on HN (Jun 2026); operationalizes the compiled LLM Wiki paradigm over plain Markdown. |
| **[openknowledge](https://github.com/inkeep/openknowledge)** · [Site](https://openknowledge.ai) | 5,008★ | `02` | Hybrid | — | Active | Beautiful, AI-native markdown IDE and LLM wiki |
| **[llm-wiki-agent](https://github.com/SamurAIGPT/llm-wiki-agent)** | 3,797★ | `02` | Hybrid | — | Active | A personal knowledge base that builds and maintains itself. Drop in sources — Claude (or Codex/Gemini) reads them, extracts knowledge, and maintains a persistent interlinked wiki. Works with Claude Code, Codex, OpenCode, Gemini CLI. No API key needed. |
| **[llm-wiki-compiler](https://github.com/atomicstrata/llm-wiki-compiler)** · [Site](https://llmwiki.atomicstrata.ai) | 2,330★ | `02` | Hybrid | — | Active | The knowledge compiler. Raw sources in, interlinked wiki out. Inspired by Karpathy's LLM Wiki pattern. |
| **[personal-context-portfolio](https://github.com/nlwhittemore/personal-context-portfolio)** | 472★ | `02` | Yes | Hand-curated Profile Docs · Markdown Folder | Active | Curated personal context Markdown portfolio template for reusing personal background across AI tools. **Note**: Shows how non-engineers manually maintain portable Markdown context dossiers across LLMs. |
| **[capsa](https://github.com/svetlovtech/capsa)** · [Site](https://svetlovtech.github.io/capsa/) | 49★ | `02` `03` | Yes | — | Active | Personal memory and knowledge base for AI agents — one person or a small team: OKF Markdown in one PostgreSQL database you run yourself, served over MCP. Search by meaning and by words with no LLM in the loop — the agent decides what becomes knowledge. An Obsidian vault imports as a bundle. Self-hosted: one binary, one database. Apache-2.0. |
| **[Karpathy's llm-wiki Pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** | — | `02` `04` | Yes | Personal Notes → Compiled Wiki · Markdown Wiki | Active | Pattern for continuously compiling raw personal reading and notes into a cross-linked Markdown wiki maintained by an LLM instead of stateless RAG. **Note**: One of the most influential 2026 architectural shifts in personal knowledge context. |

## Context Protocols, Compression & Diagnostics

*User-owned context specifications, MCP-to-CLI schema compression, and tools for diagnosing context rot.*

| Project | Signal | Loop | Local-First | Storage / Channels | Status | Summary & Objective Note |
| :--- | ---: | :---: | :---: | :--- | :---: | :--- |
| **[contextrot](https://github.com/Priyanshu-byte-coder/contextrot)** · [Site](https://priyanshu-byte-coder.github.io/contextrot/) | 161★ | `04` | Yes | Local Session Diagnostics · Local Session Logs | Active | Find out where your coding agent starts degrading. Personal context-rot analytics from your own sessions - 100% local, zero-config: uvx contextrot **Note**: Zero-config local analytics (`uvx contextrot`) showing exact turn counts where coding agent context degrades. |
| **[Personal Context MCP (lanes.sh)](https://lanes.sh/showcase/personal-context-mcp)** · [Show HN (28 pts)](https://news.ycombinator.com/item?id=49571566) | 28 pts | `03` | Yes | MCP Server · Local MCP | Case Study | Minimal personal context MCP server showcase. **Note**: Modest HN reception (28 pts / 8 comments) confirms generic 'personal MCP server' demos no longer differentiate on their own. |
| **[Human Context Protocol (HCP)](https://digitaleconomy.stanford.edu/research/human-context-protocol-hcp/)** · [Publication](https://digitaleconomy.stanford.edu/publications/robust-ai-personalization-controls-the-human-context-protocol/) | — | `03` `04` | Yes | Cross-Platform Context Governance · User-Held Spec | Active | Stanford Digital Economy Lab proposal for user-held, granularly permissioned, revocable personal context sharing across AI providers. **Note**: Foundational governance model arguing against platform lock-in of personal context. |

## Holistic Context Consumption (Scenarios & Evidence)

*Peer-reviewed papers, benchmarks, and real products proving what comprehensive personal context unlocks once captured.*

| Source / Case | Signal / Date | Loop | Type | Status | Core Finding & Takeaway |
| :--- | ---: | :---: | :---: | :---: | :--- |
| **[Learning to Write Contextualized Visual Memories for Personal AI Agents (pix2mem-agent)](https://arxiv.org/abs/2612.15489)** | arXiv:2612.15489 · 2026-12-09 | `02` `04` | Paper | Paper | Memory-writing agent that explores long-term personal photo history to connect isolated images into relational, contextualized visual memories. **Takeaway**: Shows why cross-item memory synthesis beats isolated single-file captions. |
| **[PIPA: Profile-Inferred Personalization Adaptation for Proactive Agent](https://arxiv.org/abs/2612.08826)** | arXiv:2612.08826 · 2026-12-05 | `03` `04` | Paper | Paper | Infers compact user interaction profiles from limited history to decide whether and how a proactive agent should intervene. **Takeaway**: Addresses the core UX hurdle of proactive context consumption: avoiding Clippy-style annoyance. |
| **[LifeTrail: Benchmarking Multimodal Memory, Personalization, and Proactive Assistance over Long-Horizon Real-World Life Traces](https://arxiv.org/abs/2612.09085)** | arXiv:2612.09085 · 2026-12-05 | `01` `02` `03` | Paper | Paper | Benchmarks multimodal memory, personalization, and proactive assistance over long-horizon real-world life traces. |
| **[Deep Personalization: Continuous Context Observation for Local Proactive Agents (Coco)](https://arxiv.org/abs/2611.13457)** | arXiv:2611.13457 · 2026-11-17 | `01` `03` | Paper | Paper | NVIDIA/Stanford/MIT/OpenAI study introducing Coco (a local desktop Observer Agent) and OSWorld-Persona to evaluate continuous-context proactive assistance. **Takeaway**: Directly benchmarks continuous local desktop context turning reactive chat into anticipatory help — while documenting interruption sensitivity. |
| **[LifeVal: Evaluating AI Model Performance on Personalized Agentic Consumer Tasks](https://arxiv.org/abs/2611.06687)** | arXiv:2611.06687 · 148 tasks · 2026-11-04 | `03` | Paper | Paper | Benchmark spanning 148 personalized consumer life tasks (finances, travel, admin, health) representing >$1.7T estimated annual willingness-to-pay. **Takeaway**: Quantifies the real economic ceiling of personalized life execution once personal context constraints are accurate. |
| **[Evaluating Memory Capability in Continuous Lifelog Scenario](https://arxiv.org/abs/2604.11182)** | arXiv:2604.11182 · 2026-04-13 | `01` `02` `03` | Paper | Paper | Evaluates memory engines under messy continuous ambient audio lifelogging instead of clean 1-on-1 chat benchmarks. **Takeaway**: Exposes the gap between synthetic chat memory scores and noisy real-world lifelog recall. |
| **[Contexty: Capturing and Organizing In-situ Thoughts for Context-Aware AI Support](https://arxiv.org/abs/2604.11067)** | arXiv:2604.11067 · >78% pref · 2026-04-13 | `01` `03` | Paper | Paper | KAIST KIXLAB / Berkeley / CMU (ACM UIST 2026) system capturing lightweight in-situ snippets during knowledge work so AI stays grounded in evolving user sensemaking. **Takeaway**: >78% of user-study participants preferred context-grounded AI responses over context-free prompting. |
| **[OpenLifelogQA: Open-Ended Multi-Modal Lifelog Question-Answering Dataset](https://arxiv.org/abs/2508.03583)** | arXiv:2508.03583 · 18mo · 2025-08-05 | `01` `03` | Paper | Paper | 18-month multimodal wearable lifelog QA benchmark spanning images, locations, and biometrics. **Takeaway**: Realistic long-horizon multimodal recall dataset beyond toy chat benchmarks. |
| **[HomeBrew HN — Personal Context for Content Ranking](https://www.hackernews.coffee/)** · [Show HN (129 pts)](https://news.ycombinator.com/item?id=44454305) | Show HN 129 pts | `03` | Product | Case Study | Generates a personal context profile to dynamically re-rank Hacker News feeds around what you are actually building and reading. **Takeaway**: Concrete daily attention-filtering consumption use case that requires zero prompting after setup. |
| **[ContextAgent: Context-Aware Proactive LLM Agents with Open-World Sensory Perceptions](https://arxiv.org/abs/2505.14668)** | arXiv:2505.14668 · 2025-05-20 | `01` `03` | Paper | Paper | Explores proactive LLM assistance driven by open-world sensory context streams. **Takeaway**: Early systematic benchmark for sensory-triggered proactive assistance. |

## Enterprise & Data Context Layers (Reference)

*Governed semantic context layers at organization scale — useful reference points for citations, permissions, and monetization.*

| Project | Signal | Loop | Local-First | Storage / Channels | Status | Summary & Objective Note |
| :--- | ---: | :---: | :---: | :--- | :---: | :--- |
| **[WrenAI](https://github.com/Canner/WrenAI)** · [Site](https://www.getwren.ai/en/open-core) | 18,563★ | `02` `03` | Hybrid | 20+ Data Warehouses · Semantic Context Layer | Active | GenBI (Generative BI) for AI agents, an open-source, governed text-to-SQL through an open context layer that turns natural-language questions into trusted dashboards, charts, and SQL across 20+ data sources, such as BigQuery, Snowflake, PostgreSQL, ClickHouse, Amazon Redshift, Databricks and more. **Note**: Monetizes trustworthy Text-to-SQL via governed semantics rather than raw storage. |
| **[OpenMetadata](https://github.com/open-metadata/OpenMetadata)** · [Site](https://open-metadata.org) | 16,036★ | `02` `03` `04` | Hybrid | Enterprise Data Catalog · Metadata + Lineage Graph | Active | The Open Context Layer for Data and AI ,  OpenMetadata is the open platform for building trusted data context and business semantics for humans, AI assistants, and agents. **Note**: Lineage + business semantics as auditable context for both humans and agents. |
| **[PipesHub AI](https://github.com/pipeshub-ai/pipeshub-ai)** · [Site](https://pipeshub.com) | 4,209★ | `01` `02` `03` | Hybrid | 30+ Workplace Apps → MCP · Permission-Aware Index | Active | The open-source context layer for AI agents and enterprise AI search. Permission-aware search and cited answers across 30+ sources, including Slack, Drive, Jira, GitHub and Microsoft 365, for people and agents through MCP, SDKs and built-in agents. Self-hosted or Cloud. **Note**: Reference for multi-source permission-aware retrieval with strict source citations. |
| **[ktx](https://github.com/Kaelio/ktx)** · [Site](https://docs.kaelio.com/ktx) | 1,656★ | `03` | Hybrid | Analytics DBs → Coding Agents · Executable Context Layer | Active | ktx is an executable context layer for data and analytics agents 🐙 Allow Claude Code, Codex, or other AI agents to query analytical databases accurately and with full context of your company **Note**: Attaches company analytical context directly into Claude Code and Codex. |
| **[Ontobricks](https://github.com/databrickslabs/ontobricks)** | 650★ | `02` `03` | Cloud | Unity Catalog → Ontology MCP · Dynamic Knowledge Graph | Active | A Context Factory that transforms Unity Catalog tables into a trusted, certified context layer—using open standards to build dynamic knowledge graphs and expose ontology design and reasoning to AI agents through MCP tools. **Note**: Compiles raw tables into certified ontology reasoning tools exposed over MCP. |

## Graveyard, Pivots & Failure Modes

*Archived projects, strategic pivots, privacy trust failures, and empirical backlash studies — honest counter-evidence on why personal context fails.*

| Source / Case | Signal / Date | Loop | Type | Status | Core Finding & Takeaway |
| :--- | ---: | :---: | :---: | :---: | :--- |
| **[Acontext](https://github.com/memodb-io/Acontext)** · [Site](https://acontext.io) | 3,691★ | `02` `04` | Github | Archived | Agent Skills as a Memory Layer **Takeaway**: Archived in Oct 2026 despite 3.7k★ ('Agent Skills as a Memory Layer'); sibling Memobase continues the structured user-profile path. |
| **[Memary](https://github.com/kingjulio8238/Memary)** | 2,664★ | `02` `03` | Github | Stale | The Open Source Memory Layer For Autonomous Agents **Takeaway**: Early open-source graph memory layer (2.6k★), inactive since Oct 2024. |
| **[rem](https://github.com/jasonjmcghee/rem)** · [Site](https://jasonjmcghee.github.io/rem-homepage/) | 2,488★ | `01` `03` | Github | Stale | An open source approach to locally record and enable searching everything you view on your Mac. **Takeaway**: Early open-source local Mac Rewind clone (2.5k★), inactive since May 2024 — illustrates the maintenance cliff of capture-only rewind apps. |

---

## Machine-Readable Catalog & Contributing

- **Structured JSON**: Every reviewed entry (including its 4-stage `stages` mapping) is available in [`data/catalog.json`](data/catalog.json) for researchers and agents.
- **How this list is updated**: Weekday automated discovery scans GitHub, Hacker News, and arXiv/OpenAlex, filters out general agent runtimes, and queues candidates for manual human review before anything is merged.
- **Submit an entry**: See [`CONTRIBUTING.md`](CONTRIBUTING.md). Edit `data/catalog.json` and run `python3 scripts/render_readme.py` to regenerate the SVG board and bilingual READMEs.

---

## Maintained by Raw Memory

| Repository | Role | Description |
| :--- | :---: | :--- |
| **[rawmemory/awesome-personal-context](https://github.com/rawmemory/awesome-personal-context)** | Open Research | Neutral, human-reviewed Personal Context catalog *(you are here)* |
| **[rawmemory/raw-memory](https://github.com/rawmemory/raw-memory)** | Core + App | Local-first personal memory engine, `Raw Memory.app`, CLI/MCP &amp; Touch ID Vault |
| **[rawmemory/record-for-agent-skill](https://github.com/rawmemory/record-for-agent-skill)** | Official Skill | Zero-API offline transcription &amp; dual-factor speaker diarization skill |
