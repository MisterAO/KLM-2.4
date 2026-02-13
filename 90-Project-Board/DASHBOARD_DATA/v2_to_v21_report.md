# V2 → V2.1 Rebuild Report

**Generated (UTC):** 2026-02-12T05:29:32Z
**Base (V2):** `master` @ `956193437349`
**Target (V2.1):** `v2.1` @ `5e753d16013e`

## What this proves
This file is a deterministic, repo-derived summary of what changed between V2 and V2.1. It is meant to accompany the detailed audit trail in session logs, SOPs, and decision logs.

## Key audit trail locations
- SOP catalog: `40-SOPs/SOP_INDEX.md`
- Workflow SOPs (including Git+Docs sync): `40-SOPs/WORKFLOWS/`
- Cross-chat decision log: `90-Project-Board/DECISION_LOG.md`
- Session master index: `80-Sessions/INDEX.md`
- Session folders (full logs, decisions, metrics): `80-Sessions/YYYY-MM/...`
- Project tracker (what was done when): `90-Project-Board/SPRINT_TRACKER.md`

## Commits (V2 → V2.1)
```
5e753d1 chore: final v2.1 baseline before autonomous MARS audit
2db0b76 chore: update indexes and codebase reports
544e5d5 chore: snapshot all work since clean build (2026-02-11)
```

## Diff summary (stat)
```
 .env.example                                       |   18 +-
 .github/workflows/ci.yml                           |   46 +
 .github/workflows/mars-audit.yml                   |   22 +
 .gitignore                                         |   15 +
 .lci.kdl                                           |   14 +
 .vscode/tasks.json                                 |   16 +
 .../agent-workflow/AGENT_WORKFLOW_VISUALIZATION.md |  711 ++++++++++++++
 .../AGENT_JOURNALS/AGT-001/context.json            |    7 +
 .../AGENT_JOURNALS/AGT-002/context.json            |   32 +
 .../AGENT_JOURNALS/AGT-005/context.json            |    7 +
 .../AGENT_JOURNALS/AGT-008/context.json            |    7 +
 .../AGENT_JOURNALS/AGT-009/context.json            |   12 +
 30-Implementation/discord_bot/.env.example         |   24 +
 30-Implementation/discord_bot/README.md            |  940 ++++++++++++++++++
 30-Implementation/discord_bot/RUN_NOW.ps1          |  160 +++
 30-Implementation/discord_bot/ai_bot.py            |  971 +++++++++++++++++++
 30-Implementation/discord_bot/auto_bot.py          |  294 ++++++
 30-Implementation/discord_bot/bot.py               |   92 ++
 30-Implementation/discord_bot/codebase_agent.py    |  559 +++++++++++
 30-Implementation/discord_bot/cogs/system_cog.py   |   79 ++
 30-Implementation/discord_bot/dashboard_agent.py   |  875 +++++++++++++++++
 30-Implementation/discord_bot/gemini_connector.py  |  242 +++++
 30-Implementation/discord_bot/mars_commands.py     |   66 ++
 30-Implementation/discord_bot/moderator_bot.py     |  574 +++++++++++
 .../discord_bot/openrouter_connector.py            |  813 ++++++++++++++++
 30-Implementation/discord_bot/posthog_tracker.py   |  145 +++
 30-Implementation/discord_bot/quick_setup.ps1      |  222 +++++
 30-Implementation/discord_bot/requirements.txt     |   19 +
 30-Implementation/discord_bot/setup.bat            |   65 ++
 30-Implementation/discord_bot/setup.py             |  220 +++++
 30-Implementation/discord_bot/setup_log.txt        |   37 +
 30-Implementation/discord_bot/setup_server.ps1     |  536 +++++++++++
 30-Implementation/discord_bot/start_bot.py         |  116 +++
 30-Implementation/discord_bot/test_integration.py  |   53 +
 30-Implementation/discord_bot/test_token.bat       |   40 +
 30-Implementation/discord_bot/token_test.py        |    5 +
 40-SOPs/AGENTS/AGENT-BIZDEV.md                     |  723 ++++++++++++++
 40-SOPs/AGENTS/AGENT-CODESENTINEL.md               |  104 ++
 40-SOPs/AGENTS/AGENT-CREATIVE.md                   |  737 ++++++++++++++
 40-SOPs/AGENTS/AGENT-OPENCODE.md                   |   17 +-
 40-SOPs/AGENTS/MARS_COORDINATION_PROTOCOL.md       |  374 ++++++++
 40-SOPs/AGENTS/MULTI_AGENT_CHAT_PROTOCOL.md        | 1014 +++++++++++++++++++-
 40-SOPs/AGENT_REGISTRY.md                          |   18 +-
 40-SOPs/Phase-2-God-Tier/06-CI-CD-Pipeline.md      |   54 +-
 40-SOPs/Phase-2-God-Tier/09-Code-Index-MCP.md      |   76 ++
 40-SOPs/Phase-2-God-Tier/MODEL_ROUTING.md          |  415 ++++++++
 40-SOPs/SOP_INDEX.md                               |   99 +-
 60-Resources/PLAYBOOK.md                           |   19 +
 60-Resources/PLAYBOOK/02-DECISION_LOG.md           |  117 ++-
 60-Resources/PLAYBOOK/03-ROADBLOCKS.md             |   53 +-
 60-Resources/PLAYBOOK/04-COMMANDS.md               |   55 +-
 60-Resources/PLAYBOOK/07-TIPS_TRICKS.md            |   49 +-
 60-Resources/PLAYBOOK/08-MODEL_ROUTING.md          |   40 +
 60-Resources/PLAYBOOK/MARS_ARCHITECTURE_VISUAL.md  |  361 +++++++
 .../PLAYBOOK/MARS_IMPLEMENTATION_SUMMARY.md        |  393 ++++++++
 60-Resources/PLAYBOOK/MARS_READINESS_ASSESSMENT.md |  274 ++++++
 60-Resources/PLAYBOOK/MULTI_CHAT_COHESION_HUB.md   |  677 +++++++++++++
 60-Resources/PLAYBOOK/PATH_A_MARS_ROADMAP.md       |  752 +++++++++++++++
 60-Resources/PLAYBOOK/README.md                    |  111 +++
 70-Training/journal/01-daily/2026-02-11_day-5.md   |   44 +
 70-Training/journal/JOURNAL.md                     |    3 +
 .../knowledge_base/operations/DISCORD_BOT_SETUP.md |  210 ++++
 .../2026-02-11_end-of-day-checkpoint/COMMITS.md    |   65 ++
 .../2026-02-11_end-of-day-checkpoint/DECISIONS.md  |  102 ++
 .../2026-02-11_end-of-day-checkpoint/FULL_LOG.md   |   35 +
 .../2026-02-11_end-of-day-checkpoint/JOURNAL.md    |   83 ++
 .../2026-02-11_end-of-day-checkpoint/METRICS.md    |  118 +++
 .../2026-02-11_end-of-day-checkpoint/SUMMARY.md    |  301 ++++++
 .../2026-02-11_lyrics-ingestion/DECISIONS.md       |   80 ++
 .../2026-02/2026-02-11_lyrics-ingestion/SUMMARY.md |   53 +
 .../2026-02-11_model-routing-docs/CHAT_EXPORT.md   |   73 ++
 .../2026-02-11_model-routing-docs/COMMITS.md       |    3 +
 .../2026-02-11_model-routing-docs/DECISIONS.md     |   44 +
 .../2026-02-11_model-routing-docs/FULL_LOG.md      |   58 ++
 .../2026-02-11_model-routing-docs/METRICS.md       |   32 +
 .../2026-02-11_model-routing-docs/SUMMARY.md       |   32 +
 .../CHAT_EXPORT.md                                 |  101 ++
 .../2026-02-11_path-a-implementation/COMMITS.md    |  102 ++
 .../2026-02-11_path-a-implementation/DECISIONS.md  |  133 +++
 .../2026-02-11_path-a-implementation/FULL_LOG.md   |  289 ++++++
 .../2026-02-11_path-a-implementation/METRICS.md    |  187 ++++
 .../2026-02-11_path-a-implementation/SUMMARY.md    |  237 +++++
 .../2026-02-11_swarm-readiness-lockdown/COMMITS.md |   15 +
 .../DECISIONS.md                                   |   13 +
 .../FULL_LOG.md                                    |    9 +
 .../2026-02-11_swarm-readiness-lockdown/METRICS.md |   13 +
 .../2026-02-11_swarm-readiness-lockdown/SUMMARY.md |   17 +
 .../CHAT_EXPORT.md                                 |  150 +++
 .../2026-02-12_code-index-foundations/DECISIONS.md |  186 ++++
 .../2026-02-12_code-index-foundations/SUMMARY.md   |  162 ++++
 80-Sessions/2026-02/SUMMARY.md                     |   27 +
 80-Sessions/INDEX.md                               |  262 +----
 .../CICD-001_add_github_actions_ci.md              |   64 ++
 .../LCI-004_align_mcp_tool_mapping.md              |   55 ++
 .../LCI-005_tighten_lci_scope_excludes.md          |   55 ++
 .../SWARM-001_lock_swarm_readiness_gates.md        |   66 ++
 .../DOC-LCI-001_update_agents_and_playbook_docs.md |   40 +
 .../LCI-001_fix_lci_kdl_config.md                  |   40 +
 .../LCI-002_validate_status_and_warmup.md          |   41 +
 .../04-Done-Completed/LCI-003_test_mcp_startup.md  |   40 +
 ...MARS-INT-001_create_mars_mcp_bridge_scaffold.md |   40 +
 .../AGENT_JOURNALS/AGT-001_MOLT/2026-02-11.md      |  201 ++++
 .../AGENT_JOURNALS/AGT-005-HISTORIAN/2026-02-11.md |  406 ++++++++
 .../AGENT_JOURNALS/AGT-006-PM/2026-02-11.md        |  121 +++
 90-Project-Board/AGENT_JOURNALS/INDEX.md           |   94 ++
 90-Project-Board/AGENT_STATUS.md                   |   88 ++
 90-Project-Board/COLLECTIVE_HUB.md                 |  580 +++++++++++
 90-Project-Board/CROSS_CHAT_STATUS.md              |   82 ++
 .../DASHBOARD_DATA/agent_feedback.json             |   13 +
 .../DASHBOARD_DATA/codebase_change_report.md       |   78 ++
 .../DASHBOARD_DATA/codebase_change_summary.json    |   58 ++
 90-Project-Board/DASHBOARD_DATA/metrics.json       |    5 +
 .../DASHBOARD_DATA/server_configs.json             |    1 +
 .../DASHBOARD_DATA/task_assignments.json           |   12 +
 90-Project-Board/DECISION_LOG.md                   |   56 ++
 90-Project-Board/END_OF_SESSION_CHECKLIST.md       |  220 +++++
 .../HANDOFFS/TEMPLATES/HANDOFF_TEMPLATE.md         |   69 ++
 90-Project-Board/MULTI_CHAT_COHESION_HUB.md        |  686 +++++++++++++
 90-Project-Board/README.md                         |   72 +-
 90-Project-Board/SESSION_REGISTRY.md               |   53 +
 90-Project-Board/SHARED_STATE.json                 |   20 +
 90-Project-Board/SPRINT_TRACKER.md                 |   64 +-
 AGENTS.md                                          |  291 +++++-
 CHANGELOG.md                                       |    8 +
 MARS_COMMANDS_REFERENCE.md                         |  156 +++
 MARS_IMPLEMENTATION_SUMMARY.md                     |  360 +++++++
 MARS_PHASE2_COMPLETE.md                            |  257 +++++
 MARS_SUMMARY.md                                    |   83 ++
 MARS_TESTING_GUIDE.md                              |  582 +++++++++++
 README.md                                          |   52 +-
 backend/migrations/003_lyrics_tables.sql           |  113 +++
 backend/migrations/007_mars_memory.sql             |  178 ++++
 backend/src/api/auth.py                            |    2 +-
 backend/src/api/dependencies.py                    |   26 +
 backend/src/api/lyrics.py                          |  436 +++++----
 backend/src/main.py                                |    3 +-
 backend/src/mars/__init__.py                       |   70 ++
 backend/src/mars/agents/guardian.py                |  550 +++++++++++
 backend/src/mars/guardian_loop.py                  |   85 ++
 backend/src/mars/infrastructure/event_bus.py       |   51 +
 backend/src/mars/integrations/__init__.py          |    6 +
 backend/src/mars/integrations/mcp_client.py        |   90 ++
 backend/src/mars/integrations/unified_context.py   |   53 +
 backend/src/mars/memory/__init__.py                |   35 +
 backend/src/mars/memory/chroma_store.py            |  224 +++++
 backend/src/mars/memory/hybrid_store.py            |  288 ++++++
 backend/src/mars/memory/interface.py               |   50 +
 backend/src/mars/memory/lightweight_store.py       |  331 +++++++
 backend/src/mars/memory/project_brain.py           |  354 +++++++
 backend/src/mars/memory/rag_engine.py              |  170 ++++
 backend/src/mars/memory/schemas.py                 |  139 +++
 backend/src/mars/memory/supabase_bridge.py         |   69 ++
 backend/src/mars/orchestrator.py                   |  484 ++++++++++
 backend/src/mars/self_improvement.py               |  327 +++++++
 backend/src/mars/test_eventbus.py                  |    1 +
 backend/src/mars/test_mars_components.py           |   53 +
 backend/src/mars/tools/sandbox.py                  |   61 ++
 backend/src/models/lyrics.py                       |  108 ++-
 backend/src/models/user.py                         |    8 +-
 backend/src/services/gemini.py                     |   21 +-
 backend/src/ui/admin_dashboard.py                  |  246 ++---
 backend/src/utils/format_parser.py                 |  167 ++--
 docs/V21_IMPLEMENTATION_PLAN.md                    |  318 ++++++
 .../2026-02-11_end-of-day-checkpoint-export.md     |  101 ++
 .../2026-02-11_model-routing-docs-export.md        |   73 ++
 .../2026-02-12_v21_week1-foundations-export.md     |  150 +++
 package-lock.json                                  |   38 +
 package.json                                       |   19 +
 scripts/agent_docs.py                              |  206 ++++
 scripts/codebase_tracker.py                        |  153 +++
 scripts/end_of_day.py                              |  228 +++++
 scripts/end_of_day.sh                              |   42 +
 scripts/mars_audit.py                              |  169 ++++
 scripts/setup_python312.bat                        |   88 ++
 scripts/setup_python312.ps1                        |  156 +++
 scripts/update_docs.py                             |  267 ++++++
 176 files changed, 28950 insertions(+), 891 deletions(-)
```

## Diff summary (name-status)
```
M	.env.example
A	.github/workflows/ci.yml
A	.github/workflows/mars-audit.yml
M	.gitignore
A	.lci.kdl
M	.vscode/tasks.json
A	20-Architecture/diagrams/agent-workflow/AGENT_WORKFLOW_VISUALIZATION.md
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-001/context.json
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-002/context.json
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-005/context.json
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-008/context.json
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-009/context.json
A	30-Implementation/discord_bot/.env.example
A	30-Implementation/discord_bot/README.md
A	30-Implementation/discord_bot/RUN_NOW.ps1
A	30-Implementation/discord_bot/ai_bot.py
A	30-Implementation/discord_bot/auto_bot.py
A	30-Implementation/discord_bot/bot.py
A	30-Implementation/discord_bot/codebase_agent.py
A	30-Implementation/discord_bot/cogs/system_cog.py
A	30-Implementation/discord_bot/dashboard_agent.py
A	30-Implementation/discord_bot/gemini_connector.py
A	30-Implementation/discord_bot/mars_commands.py
A	30-Implementation/discord_bot/moderator_bot.py
A	30-Implementation/discord_bot/openrouter_connector.py
A	30-Implementation/discord_bot/posthog_tracker.py
A	30-Implementation/discord_bot/quick_setup.ps1
A	30-Implementation/discord_bot/requirements.txt
A	30-Implementation/discord_bot/setup.bat
A	30-Implementation/discord_bot/setup.py
A	30-Implementation/discord_bot/setup_log.txt
A	30-Implementation/discord_bot/setup_server.ps1
A	30-Implementation/discord_bot/start_bot.py
A	30-Implementation/discord_bot/test_integration.py
A	30-Implementation/discord_bot/test_token.bat
A	30-Implementation/discord_bot/token_test.py
A	40-SOPs/AGENTS/AGENT-BIZDEV.md
A	40-SOPs/AGENTS/AGENT-CODESENTINEL.md
A	40-SOPs/AGENTS/AGENT-CREATIVE.md
M	40-SOPs/AGENTS/AGENT-OPENCODE.md
A	40-SOPs/AGENTS/MARS_COORDINATION_PROTOCOL.md
M	40-SOPs/AGENTS/MULTI_AGENT_CHAT_PROTOCOL.md
M	40-SOPs/AGENT_REGISTRY.md
M	40-SOPs/Phase-2-God-Tier/06-CI-CD-Pipeline.md
A	40-SOPs/Phase-2-God-Tier/09-Code-Index-MCP.md
A	40-SOPs/Phase-2-God-Tier/MODEL_ROUTING.md
M	40-SOPs/SOP_INDEX.md
M	60-Resources/PLAYBOOK.md
M	60-Resources/PLAYBOOK/02-DECISION_LOG.md
M	60-Resources/PLAYBOOK/03-ROADBLOCKS.md
M	60-Resources/PLAYBOOK/04-COMMANDS.md
M	60-Resources/PLAYBOOK/07-TIPS_TRICKS.md
A	60-Resources/PLAYBOOK/08-MODEL_ROUTING.md
A	60-Resources/PLAYBOOK/MARS_ARCHITECTURE_VISUAL.md
A	60-Resources/PLAYBOOK/MARS_IMPLEMENTATION_SUMMARY.md
A	60-Resources/PLAYBOOK/MARS_READINESS_ASSESSMENT.md
A	60-Resources/PLAYBOOK/MULTI_CHAT_COHESION_HUB.md
A	60-Resources/PLAYBOOK/PATH_A_MARS_ROADMAP.md
M	60-Resources/PLAYBOOK/README.md
A	70-Training/journal/01-daily/2026-02-11_day-5.md
M	70-Training/journal/JOURNAL.md
A	70-Training/knowledge_base/operations/DISCORD_BOT_SETUP.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/COMMITS.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/FULL_LOG.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/JOURNAL.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/METRICS.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/SUMMARY.md
A	80-Sessions/2026-02/2026-02-11_lyrics-ingestion/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_lyrics-ingestion/SUMMARY.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/CHAT_EXPORT.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/COMMITS.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/FULL_LOG.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/METRICS.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/SUMMARY.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/CHAT_EXPORT.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/COMMITS.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/FULL_LOG.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/METRICS.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/SUMMARY.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/COMMITS.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/FULL_LOG.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/METRICS.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/SUMMARY.md
A	80-Sessions/2026-02/2026-02-12_code-index-foundations/CHAT_EXPORT.md
A	80-Sessions/2026-02/2026-02-12_code-index-foundations/DECISIONS.md
A	80-Sessions/2026-02/2026-02-12_code-index-foundations/SUMMARY.md
A	80-Sessions/2026-02/SUMMARY.md
M	80-Sessions/INDEX.md
A	90-Project-Board/01-High-Backlog/CICD-001_add_github_actions_ci.md
A	90-Project-Board/01-High-Backlog/LCI-004_align_mcp_tool_mapping.md
A	90-Project-Board/01-High-Backlog/LCI-005_tighten_lci_scope_excludes.md
A	90-Project-Board/01-High-Backlog/SWARM-001_lock_swarm_readiness_gates.md
A	90-Project-Board/04-Done-Completed/DOC-LCI-001_update_agents_and_playbook_docs.md
A	90-Project-Board/04-Done-Completed/LCI-001_fix_lci_kdl_config.md
A	90-Project-Board/04-Done-Completed/LCI-002_validate_status_and_warmup.md
A	90-Project-Board/04-Done-Completed/LCI-003_test_mcp_startup.md
A	90-Project-Board/04-Done-Completed/MARS-INT-001_create_mars_mcp_bridge_scaffold.md
A	90-Project-Board/AGENT_JOURNALS/AGT-001_MOLT/2026-02-11.md
A	90-Project-Board/AGENT_JOURNALS/AGT-005-HISTORIAN/2026-02-11.md
A	90-Project-Board/AGENT_JOURNALS/AGT-006-PM/2026-02-11.md
A	90-Project-Board/AGENT_JOURNALS/INDEX.md
A	90-Project-Board/AGENT_STATUS.md
A	90-Project-Board/COLLECTIVE_HUB.md
A	90-Project-Board/CROSS_CHAT_STATUS.md
A	90-Project-Board/DASHBOARD_DATA/agent_feedback.json
A	90-Project-Board/DASHBOARD_DATA/codebase_change_report.md
A	90-Project-Board/DASHBOARD_DATA/codebase_change_summary.json
A	90-Project-Board/DASHBOARD_DATA/metrics.json
A	90-Project-Board/DASHBOARD_DATA/server_configs.json
A	90-Project-Board/DASHBOARD_DATA/task_assignments.json
A	90-Project-Board/DECISION_LOG.md
A	90-Project-Board/END_OF_SESSION_CHECKLIST.md
A	90-Project-Board/HANDOFFS/TEMPLATES/HANDOFF_TEMPLATE.md
A	90-Project-Board/MULTI_CHAT_COHESION_HUB.md
M	90-Project-Board/README.md
A	90-Project-Board/SESSION_REGISTRY.md
A	90-Project-Board/SHARED_STATE.json
M	90-Project-Board/SPRINT_TRACKER.md
M	AGENTS.md
A	CHANGELOG.md
A	MARS_COMMANDS_REFERENCE.md
A	MARS_IMPLEMENTATION_SUMMARY.md
A	MARS_PHASE2_COMPLETE.md
A	MARS_SUMMARY.md
A	MARS_TESTING_GUIDE.md
M	README.md
A	backend/migrations/003_lyrics_tables.sql
A	backend/migrations/007_mars_memory.sql
M	backend/src/api/auth.py
A	backend/src/api/dependencies.py
M	backend/src/api/lyrics.py
M	backend/src/main.py
A	backend/src/mars/__init__.py
A	backend/src/mars/agents/guardian.py
A	backend/src/mars/guardian_loop.py
A	backend/src/mars/infrastructure/event_bus.py
A	backend/src/mars/integrations/__init__.py
A	backend/src/mars/integrations/mcp_client.py
A	backend/src/mars/integrations/unified_context.py
A	backend/src/mars/memory/__init__.py
A	backend/src/mars/memory/chroma_store.py
A	backend/src/mars/memory/hybrid_store.py
A	backend/src/mars/memory/interface.py
A	backend/src/mars/memory/lightweight_store.py
A	backend/src/mars/memory/project_brain.py
A	backend/src/mars/memory/rag_engine.py
A	backend/src/mars/memory/schemas.py
A	backend/src/mars/memory/supabase_bridge.py
A	backend/src/mars/orchestrator.py
A	backend/src/mars/self_improvement.py
A	backend/src/mars/test_eventbus.py
A	backend/src/mars/test_mars_components.py
A	backend/src/mars/tools/sandbox.py
M	backend/src/models/lyrics.py
M	backend/src/models/user.py
M	backend/src/services/gemini.py
M	backend/src/ui/admin_dashboard.py
M	backend/src/utils/format_parser.py
A	docs/V21_IMPLEMENTATION_PLAN.md
A	export_chat/2026-02-11_end-of-day-checkpoint-export.md
A	export_chat/2026-02-11_model-routing-docs-export.md
A	export_chat/2026-02-12_v21_week1-foundations-export.md
A	package-lock.json
A	package.json
A	scripts/agent_docs.py
A	scripts/codebase_tracker.py
A	scripts/end_of_day.py
A	scripts/end_of_day.sh
A	scripts/mars_audit.py
A	scripts/setup_python312.bat
A	scripts/setup_python312.ps1
A	scripts/update_docs.py
```

## Change buckets (quick navigation)
### SOPs (40-SOPs/)
```
A	40-SOPs/AGENTS/AGENT-BIZDEV.md
A	40-SOPs/AGENTS/AGENT-CODESENTINEL.md
A	40-SOPs/AGENTS/AGENT-CREATIVE.md
M	40-SOPs/AGENTS/AGENT-OPENCODE.md
A	40-SOPs/AGENTS/MARS_COORDINATION_PROTOCOL.md
M	40-SOPs/AGENTS/MULTI_AGENT_CHAT_PROTOCOL.md
M	40-SOPs/AGENT_REGISTRY.md
M	40-SOPs/Phase-2-God-Tier/06-CI-CD-Pipeline.md
A	40-SOPs/Phase-2-God-Tier/09-Code-Index-MCP.md
A	40-SOPs/Phase-2-God-Tier/MODEL_ROUTING.md
M	40-SOPs/SOP_INDEX.md
```

### Session logs (80-Sessions/)
```
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/COMMITS.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/FULL_LOG.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/JOURNAL.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/METRICS.md
A	80-Sessions/2026-02/2026-02-11_end-of-day-checkpoint/SUMMARY.md
A	80-Sessions/2026-02/2026-02-11_lyrics-ingestion/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_lyrics-ingestion/SUMMARY.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/CHAT_EXPORT.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/COMMITS.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/FULL_LOG.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/METRICS.md
A	80-Sessions/2026-02/2026-02-11_model-routing-docs/SUMMARY.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/CHAT_EXPORT.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/COMMITS.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/FULL_LOG.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/METRICS.md
A	80-Sessions/2026-02/2026-02-11_path-a-implementation/SUMMARY.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/COMMITS.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/DECISIONS.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/FULL_LOG.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/METRICS.md
A	80-Sessions/2026-02/2026-02-11_swarm-readiness-lockdown/SUMMARY.md
A	80-Sessions/2026-02/2026-02-12_code-index-foundations/CHAT_EXPORT.md
A	80-Sessions/2026-02/2026-02-12_code-index-foundations/DECISIONS.md
A	80-Sessions/2026-02/2026-02-12_code-index-foundations/SUMMARY.md
A	80-Sessions/2026-02/SUMMARY.md
M	80-Sessions/INDEX.md
```

### Project board (90-Project-Board/)
```
A	90-Project-Board/01-High-Backlog/CICD-001_add_github_actions_ci.md
A	90-Project-Board/01-High-Backlog/LCI-004_align_mcp_tool_mapping.md
A	90-Project-Board/01-High-Backlog/LCI-005_tighten_lci_scope_excludes.md
A	90-Project-Board/01-High-Backlog/SWARM-001_lock_swarm_readiness_gates.md
A	90-Project-Board/04-Done-Completed/DOC-LCI-001_update_agents_and_playbook_docs.md
A	90-Project-Board/04-Done-Completed/LCI-001_fix_lci_kdl_config.md
A	90-Project-Board/04-Done-Completed/LCI-002_validate_status_and_warmup.md
A	90-Project-Board/04-Done-Completed/LCI-003_test_mcp_startup.md
A	90-Project-Board/04-Done-Completed/MARS-INT-001_create_mars_mcp_bridge_scaffold.md
A	90-Project-Board/AGENT_JOURNALS/AGT-001_MOLT/2026-02-11.md
A	90-Project-Board/AGENT_JOURNALS/AGT-005-HISTORIAN/2026-02-11.md
A	90-Project-Board/AGENT_JOURNALS/AGT-006-PM/2026-02-11.md
A	90-Project-Board/AGENT_JOURNALS/INDEX.md
A	90-Project-Board/AGENT_STATUS.md
A	90-Project-Board/COLLECTIVE_HUB.md
A	90-Project-Board/CROSS_CHAT_STATUS.md
A	90-Project-Board/DASHBOARD_DATA/agent_feedback.json
A	90-Project-Board/DASHBOARD_DATA/codebase_change_report.md
A	90-Project-Board/DASHBOARD_DATA/codebase_change_summary.json
A	90-Project-Board/DASHBOARD_DATA/metrics.json
A	90-Project-Board/DASHBOARD_DATA/server_configs.json
A	90-Project-Board/DASHBOARD_DATA/task_assignments.json
A	90-Project-Board/DECISION_LOG.md
A	90-Project-Board/END_OF_SESSION_CHECKLIST.md
A	90-Project-Board/HANDOFFS/TEMPLATES/HANDOFF_TEMPLATE.md
A	90-Project-Board/MULTI_CHAT_COHESION_HUB.md
M	90-Project-Board/README.md
A	90-Project-Board/SESSION_REGISTRY.md
A	90-Project-Board/SHARED_STATE.json
M	90-Project-Board/SPRINT_TRACKER.md
```

### Backend (backend/)
```
A	backend/migrations/003_lyrics_tables.sql
A	backend/migrations/007_mars_memory.sql
M	backend/src/api/auth.py
A	backend/src/api/dependencies.py
M	backend/src/api/lyrics.py
M	backend/src/main.py
A	backend/src/mars/__init__.py
A	backend/src/mars/agents/guardian.py
A	backend/src/mars/guardian_loop.py
A	backend/src/mars/infrastructure/event_bus.py
A	backend/src/mars/integrations/__init__.py
A	backend/src/mars/integrations/mcp_client.py
A	backend/src/mars/integrations/unified_context.py
A	backend/src/mars/memory/__init__.py
A	backend/src/mars/memory/chroma_store.py
A	backend/src/mars/memory/hybrid_store.py
A	backend/src/mars/memory/interface.py
A	backend/src/mars/memory/lightweight_store.py
A	backend/src/mars/memory/project_brain.py
A	backend/src/mars/memory/rag_engine.py
A	backend/src/mars/memory/schemas.py
A	backend/src/mars/memory/supabase_bridge.py
A	backend/src/mars/orchestrator.py
A	backend/src/mars/self_improvement.py
A	backend/src/mars/test_eventbus.py
A	backend/src/mars/test_mars_components.py
A	backend/src/mars/tools/sandbox.py
M	backend/src/models/lyrics.py
M	backend/src/models/user.py
M	backend/src/services/gemini.py
M	backend/src/ui/admin_dashboard.py
M	backend/src/utils/format_parser.py
```

### Implementation (30-Implementation/)
```
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-001/context.json
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-002/context.json
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-005/context.json
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-008/context.json
A	30-Implementation/90-Project-Board/AGENT_JOURNALS/AGT-009/context.json
A	30-Implementation/discord_bot/.env.example
A	30-Implementation/discord_bot/README.md
A	30-Implementation/discord_bot/RUN_NOW.ps1
A	30-Implementation/discord_bot/ai_bot.py
A	30-Implementation/discord_bot/auto_bot.py
A	30-Implementation/discord_bot/bot.py
A	30-Implementation/discord_bot/codebase_agent.py
A	30-Implementation/discord_bot/cogs/system_cog.py
A	30-Implementation/discord_bot/dashboard_agent.py
A	30-Implementation/discord_bot/gemini_connector.py
A	30-Implementation/discord_bot/mars_commands.py
A	30-Implementation/discord_bot/moderator_bot.py
A	30-Implementation/discord_bot/openrouter_connector.py
A	30-Implementation/discord_bot/posthog_tracker.py
A	30-Implementation/discord_bot/quick_setup.ps1
A	30-Implementation/discord_bot/requirements.txt
A	30-Implementation/discord_bot/setup.bat
A	30-Implementation/discord_bot/setup.py
A	30-Implementation/discord_bot/setup_log.txt
A	30-Implementation/discord_bot/setup_server.ps1
A	30-Implementation/discord_bot/start_bot.py
A	30-Implementation/discord_bot/test_integration.py
A	30-Implementation/discord_bot/test_token.bat
A	30-Implementation/discord_bot/token_test.py
```

### Architecture (20-Architecture/)
```
A	20-Architecture/diagrams/agent-workflow/AGENT_WORKFLOW_VISUALIZATION.md
```

### Docs (docs/)
```
A	docs/V21_IMPLEMENTATION_PLAN.md
```

### Exports (export_chat/)
```
A	export_chat/2026-02-11_end-of-day-checkpoint-export.md
A	export_chat/2026-02-11_model-routing-docs-export.md
A	export_chat/2026-02-12_v21_week1-foundations-export.md
```

### CI/Workflows (.github/)
```
A	.github/workflows/ci.yml
A	.github/workflows/mars-audit.yml
```

### Tooling (scripts/)
```
A	scripts/agent_docs.py
A	scripts/codebase_tracker.py
A	scripts/end_of_day.py
A	scripts/end_of_day.sh
A	scripts/mars_audit.py
A	scripts/setup_python312.bat
A	scripts/setup_python312.ps1
A	scripts/update_docs.py
```

## How to reproduce
```bash
git fetch --all --prune
git diff --stat master...v2.1
git diff --name-status master...v2.1
git log --oneline master..v2.1
```
