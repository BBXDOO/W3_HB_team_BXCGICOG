---
AM_TYPE: III
ROLE: OPERATION_GUIDE
GROUP: BUILD
---

# IGPO external intake

Open **IGPO folder report** on W3.io and submit the GitHub Issue with its preset title. The sender must have a GitHub account on the repository variable `IGPO_ALLOWED_LOGINS` (comma-separated). BBXDOO is admitted by default. The route uses GitHub's authenticated issue sender and only lists the ChatGPT workspace. Issue text supplies no operations or permissions. The receipt stays under `repo_events/origin_agents/ChatGPT/` and the run log shows the result. Issue content is public. This pilot does not write agent notes or accept arbitrary work.

Hospitication hands the admitted request to Orchestration before Origin execution. The task snapshot under `repo_events/igpo/tasks/` links the issue ID and verified Origin receipt.
