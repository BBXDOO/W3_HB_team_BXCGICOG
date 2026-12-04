---
AM_TYPE: III
ROLE: USAGE
DERIVED_FROM:
  - HBISOCITY/README.md
  - HBISOCITY/Testcity/README.md
---
# Testcity usage
From repo root: `python -m http.server 8765 --bind 127.0.0.1 --directory HBISOCITY/Testcity`. Open http://127.0.0.1:8765 in Android browser. No dependencies. Select a building to inspect it; use road buttons to move from the current position. Reset clears local in-memory journey history. Zoom is centered; zoom out to see all buildings. No credentials, external runtime requests or persistent writes. Source links open Airtable only when clicked.

Reusable parts: nodes array (id, name, x, y, role), roads array (route number, endpoint A, endpoint B), adjacent() and travel() functions. Preserve original route identifiers when adapting.

Verification: eight nodes, nine distinct roads, valid endpoints, connected graph checked in connector JavaScript before commit. Browser rendering, touch, and Android WebView not tested. The Workbench Android probe targets another app; adapt in a separate project if needed. No original tool modified.
