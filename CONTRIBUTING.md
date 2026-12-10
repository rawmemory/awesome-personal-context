# Contributing to Awesome Personal Context

Thank you for contributing! This list is maintained as an **objective, strictly scoped research catalog** of pure Personal Context systems, downstream consumption evidence, and real-world failure modes.

## Strict Inclusion Rules

A project, paper, or case study **belongs here** if its primary purpose is:
1. **Personal Context Capture & Lifelogging** — screen, audio/meetings, browser history, messaging, location, bookmarks, wearables, or multi-source personal ETL.
2. **Pure Context & Memory Engines** — personal/cross-agent memory storage, temporal graphs, decay/consolidation, local Markdown/SQLite/vector retrieval.
3. **Knowledge, Wiki & Code Context Compilers** — turning notes, docs, or repos into clean, high-signal LLM context.
4. **Context Protocols, Compression & Diagnostics** — user-held context specs (e.g. HCP), MCP/CLI token compression, context-rot measurement.
5. **Holistic Context Consumption** — concrete products, demos, or peer-reviewed papers showing what comprehensive personal context unlocks once captured.
6. **Graveyard, Pivots & Failure Modes** — archived projects, major pivots, privacy incidents, or empirical studies documenting why personal context systems fail in practice.

## Strict Exclusion Rules

Please **do not submit**:
- General-purpose AI agent runtimes, desktop AI OSes, or workflow orchestrators (e.g. OpenClaw, Claude Code, Hermes, n8n, Rowboat).
- Generic RAG tutorials, generic vector databases, or thin LLM chat wrappers.
- Marketing copy without a working repository, paper, or primary source link.

## How to Submit

1. Edit `data/catalog.json` (do **not** hand-edit `README.md` directly).
2. Run `python3 scripts/render_readme.py` to regenerate `README.md`.
3. Run `python3 -m unittest discover -s tests` to verify schema and formatting.
4. Open a Pull Request with one entry per PR (or a focused group) and include a direct primary source URL.

All entries are reviewed by a human maintainer for neutrality, factual accuracy, and scope fit before merging.
