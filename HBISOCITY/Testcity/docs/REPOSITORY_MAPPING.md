---
AM_TYPE: III
ROLE: REPOSITORY_MAPPING
DERIVED_FROM:
  - HBISOCITY/docs/th/01_เมืองคืออะไร.md
  - HBISOCITY/docs/th/02_โครงสร้างเมือง.md
  - HBISOCITY/docs/th/03_การไหลของเมือง.md
  - HBISOCITY/docs/th/19_ORGANIZATIONAL_MEMORY_GRAPH.md
  - w3_tool_store/w3console/README.md
---
# Testcity v0.2 — physical repository layer
Run from repo root: python HBISOCITY/Testcity/serve.py --port 8790
Open http://127.0.0.1:8790/repository.html
City v0.1 remains at /index.html. Git snapshot pinned at startup; restart to refresh. Read-only tracked regular UTF-8 files up to 512 KiB. No working-tree reads, no file execution, no Airtable writes. Git object IDs provide provenance. Directories and files are physical navigation, not automatic semantic classifications. Four semantic districts and five flows remain separate conceptual layers; no fabricated relations. W3 Console documentation informed the design; no copied implementation. Runtime and browser tests pending.

## v0.3
Isometric-style folder buildings and file rooms; clickable ancestor breadcrumbs; city entry link; four conceptual district descriptions from 02_โครงสร้างเมือง.md. No automatic semantic assignment or new roads. Visual geometry is illustrative, not canonical. v0.2 scanner and root UI observed on Android by OWNER (8494 entries, 75 root matches at 97e8865). v0.3 browser tests pending. No external tool code copied.
