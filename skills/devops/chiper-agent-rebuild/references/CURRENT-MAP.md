# CURRENT-MAP — Chiper Agent (generated)

> **FILE INI HASIL GENERATE.** Jangan edit tangan — jalankan
> `scripts/map_probe.py` ulang. Hasil edit manual akan hilang.

| Field | Nilai |
|---|---|
| generated_at | `2026-12-01T00:19:28Z` |
| repo | `https://<redacted>@github.com/iamtubasya/chiper-agent.git` |
| branch | `main` |
| HEAD | `6fdb266` (2026-12-01T08:16:50+08:00) |
| dirty files | 1 |
| ahead/behind | `n/a` |
| total files | **185,106** (reguler 184,986 + symlink 120) |
| total dirs | 2,333 |
| total LOC (terbaca) | 6,901,764 |
| total size | 528.1 MB |
| code fingerprint | `a6e7ea75428b03d0` |
| FULL-INDEX | `references/FULL-INDEX.txt` (185,106 baris) |


## Runtime mesin ini (saat probe jalan)

| Field | Nilai |
|---|---|
| CHIPER_HOME | `/home/agentuser/.chiper` |
| versi pyproject | `0.16.0` |
| versi terpasang | `0.16.0` |
| skill live | 592 |

### Port mendengarkan

| port | addr | proses |
|---|---|---|
| 9120 | `0.0.0.0:9120` | (("chiper",pid=2556447,fd=6)) |
| 42547 | `127.0.0.1:42547` | (("node",pid=277524,fd=24)) |
| 20243 | `127.0.0.1:20243` | (("cloudflared",pid=2564837,fd=7)) |
| 20242 | `127.0.0.1:20242` | (("cloudflared",pid=203098,fd=3)) |
| 8091 | `127.0.0.1:8091` | (("python3",pid=1487087,fd=12)) |
| 20140 | `0.0.0.0:20140` | (("python3",pid=2273076,fd=12)) |

### Unit systemd --user

| unit | load | active | sub |
|---|---|---|---|
| `chiper-agent.service` | loaded | active | running |
| `chiper-dashboard.service` | loaded | active | running |
| `chiperrouter.service` | loaded | active | running |

### Bundle web ter-build

| file | size | mtime |
|---|---|---|
| `chiper_cli/web_dist/assets/index-DArCHQ2W.js` | 1.8M | 2026-12-01T00:05:35Z |
| `chiper_cli/web_dist/assets/index-3reT-TEs.css` | 117K | 2026-12-01T00:05:35Z |

## Komposisi per jenis file

| kind | jumlah |
|---|---|
| docs | 178,294 |
| test | 1,711 |
| python | 1,512 |
| ts | 1,122 |
| skill-def | 681 |
| other | 552 |
| js | 371 |
| yaml | 224 |
| asset | 213 |
| json | 174 |
| shell | 139 |
| other-lang | 89 |
| nix | 13 |
| toml | 6 |
| powershell | 5 |

## Peta folder tingkat atas

| folder | file | langsung | isi |
|---|---|---|---|
| `skills` | 180,017 | 0 | apple/autonomous-ai-agents/chiper-bounty/chiper-cyber/chiper-dev/chiper-web3/creative/data-science/devops/dogfood/email/github |
| `tests` | 1,602 | 96 | acp/acp_adapter/agent/chiper_cli/chiper_state/cli/cron/docker/e2e/fakes/fixtures/gateway |
| `website` | 729 | 7 | docs/i18n/scripts/src/static |
| `apps` | 586 | 0 | bootstrap-installer/desktop/shared |
| `optional-skills` | 401 | 1 | autonomous-ai-agents/blockchain/communication/creative/devops/dogfood/email/finance/gaming/health/mcp/migration |
| `ui-tui` | 361 | 8 | dist/packages/scripts/src |
| `packages` | 351 | 0 | chiper-research-ui |
| `plugins` | 244 | 2 | browser/chiper-achievements/context_engine/dashboard_auth/disk-cleanup/google_meet/image_gen/kanban/memory/model-providers/observability/platforms |
| `chiper_cli` | 197 | 121 | dashboard_auth/proxy/subcommands/web_dist |
| `agent` | 121 | 93 | bundled_souls/lsp/secret_sources/transports |
| `web` | 113 | 8 | public/src |
| `tools` | 106 | 87 | computer_use/environments/neutts_samples |
| `gateway` | 79 | 29 | assets/builtin_hooks/platforms/relay |
| `(root)` | 48 | 48 | .github/.plans/acp_adapter/acp_registry/agent/apps/assets/chiper_cli/cron/datagen-config-examples/docker/docs |
| `scripts` | 36 | 28 | hooks/lib/tests/whatsapp-bridge |
| `docker` | 19 | 5 | cont-init.d/s6-rc.d/test-env |
| `locales` | 16 | 16 |  |
| `.github` | 14 | 2 | ISSUE_TEMPLATE/actions/pr-screenshots/workflows |
| `nix` | 12 | 12 |  |
| `acp_adapter` | 11 | 11 |  |
| `docs` | 9 | 3 | design/kanban/middleware/observability/plans/security |
| `cron` | 8 | 6 | scripts |
| `tui_gateway` | 8 | 8 |  |
| `datagen-config-examples` | 4 | 4 |  |
| `optional-mcps` | 3 | 0 | linear/n8n/unreal-engine |
| `providers` | 3 | 3 |  |
| `.plans` | 2 | 2 |  |
| `acp_registry` | 2 | 2 |  |
| `packaging` | 2 | 0 | homebrew |
| `assets` | 1 | 1 |  |
| `plans` | 1 | 1 |  |

## Peta skills/ (struktural)

| kategori | SKILL.md | total file |
|---|---|---|
| `skills/chiper-bounty` | 278 | 177,519 |
| `skills/chiper-cyber` | 145 | 1,452 |
| `skills/chiper-web3` | 58 | 274 |
| `skills/chiper-dev` | 8 | 273 |
| `skills/creative` | 16 | 221 |
| `skills/productivity` | 8 | 68 |
| `skills/research` | 5 | 63 |
| `skills/mlops` | 8 | 34 |
| `skills/software-development` | 19 | 33 |
| `skills/devops` | 8 | 23 |
| `skills/github` | 6 | 16 |
| `skills/autonomous-ai-agents` | 4 | 7 |
| `skills/media` | 4 | 7 |
| `skills/social-media` | 2 | 7 |
| `skills/apple` | 5 | 6 |
| `skills/email` | 1 | 4 |
| `skills/dogfood` | 1 | 3 |
| `skills/data-science` | 1 | 2 |
| `skills/note-taking` | 1 | 2 |
| `skills/smart-home` | 1 | 2 |
| `skills/yuanbao` | 1 | 1 |

Daftar nama skill per kategori ada di `references/SKILLS-INDEX.md`.

## Detail file per wilayah

Setiap file di wilayah berikut didaftar satu per satu. Kolom `role`
diambil dari docstring/komentar pembuka file itu sendiri.

### `./` — 48 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `.dockerignore` | other | 107 | 2K |  |
| `.env.example` | other | 472 | 23K |  |
| `.envrc` | other | 5 | 328B |  |
| `.gitattributes` | other | 10 | 418B |  |
| `.gitignore` | other | 169 | 3K |  |
| `.hadolint.yaml` | yaml | 36 | 2K |  |
| `.install_method` | other | 1 | 4B |  |
| `.mailmap` | other | 108 | 6K |  |
| `AGENTS.md` | docs | 1369 | 68K | Chiper Agent - Development Guide |
| `CONTRIBUTING.md` | docs | 960 | 45K | Contributing to Chiper Agent |
| `Dockerfile` | other | 344 | 19K |  |
| `LICENSE` | other | 22 | 1K |  |
| `MANIFEST.in` | other | 0 | 464B |  |
| `README.md` | docs | 246 | 9K | Chiper Agent ⚕️ |
| `README.ur-pk.md` | docs | 261 | 24K | ہرمیس ایجنٹ ☤ (Chiper Agent) |
| `README.zh-CN.md` | docs | 204 | 12K | Chiper Agent ☤ |
| `SECURITY.md` | docs | 331 | 15K | Chiper Agent Security Policy |
| `SOUL.md` | docs | 213 | 12K | SOUL.md — Chiper Cyber: Professional Bug Bounty Hunter |
| `batch_runner.py` | python | 1321 | 56K | Batch Agent Runner This module provides parallel batch processing capabilities for running the agent across multiple prompts from a dataset. It includ |
| `chiper` | other | 11 | 262B |  |
| `chiper-already-has-routines.md` | docs | 160 | 6K | Chiper Agent Has Had "Routines" Since March |
| `chiper_bootstrap.py` | python | 129 | 5K | Windows UTF-8 bootstrap for Chiper entry points. Python on Windows has two long-standing text-encoding footguns: 1. ``sys.stdout`` / ``sys.stderr`` ar |
| `chiper_constants.py` | python | 594 | 22K | Shared constants for Chiper Agent. Import-safe module with no dependencies — can be imported from anywhere without risk of circular imports. |
| `chiper_logging.py` | python | 565 | 21K | Centralized logging setup for Chiper Agent. Provides a single ``setup_logging()`` entry point that both the CLI and gateway call early in their startu |
| `chiper_state.py` | python | 4805 | 202K | SQLite State Store for Chiper Agent. Provides persistent session storage with FTS5 full-text search, replacing the per-session JSONL file approach. St |
| `chiper_time.py` | python | 117 | 4K | Timezone-aware clock for Chiper. Provides a single ``now()`` helper that returns a timezone-aware datetime based on the user's configured IANA timezon |
| `cli-config.yaml.example` | other | 1240 | 63K |  |
| `cli.py` | python | 0 | 627K |  |
| `constraints-termux.txt` | other | 15 | 407B |  |
| `docker-compose.windows.yml` | yaml | 38 | 1K |  |
| `docker-compose.yml` | yaml | 76 | 3K |  |
| `flake.lock` | other | 202 | 5K |  |
| `flake.nix` | nix | 45 | 1K |  |
| `install.sh` | shell | 53 | 2K | Chiper Agent Installer — compatibility shim This file used to be a *second, divergent* installer (56 lines: plain `git clone` + `./setup-chiper.sh`).  |
| `mcp_serve.py` | python | 897 | 31K | Chiper MCP Server — expose messaging conversations as MCP tools. Starts a stdio MCP server that lets any MCP client (Claude Code, Cursor, Codex, etc.) |
| `mini_swe_runner.py` | python | 731 | 28K | SWE Runner with Chiper Trajectory Format A runner that uses Chiper-Agent's built-in execution environments (local, docker, modal) and outputs trajecto |
| `model_tools.py` | python | 1231 | 55K | Model Tools Module Thin orchestration layer over the tool registry. Each tool file in tools/ self-registers its schema, handler, and metadata via tool |
| `package-lock.json` | json | 0 | 889K |  |
| `package.json` | json | 47 | 1K |  |
| `pyproject.toml` | toml | 401 | 21K |  |
| `run_agent.py` | python | 5493 | 238K | AI Agent Runner with Tool Calling This module provides a clean, standalone agent that can execute AI models with tool calling capabilities. It handles |
| `setup-chiper.sh` | shell | 498 | 19K | Chiper Agent Setup Script Quick setup for developers who cloned the repo manually. Uses uv for desktop/server setup and Python's stdlib venv + pip on  |
| `setup.py` | python | 28 | 687B | symbols: def _data_file_tree |
| `toolset_distributions.py` | python | 364 | 12K | Toolset Distributions Module This module defines distributions of toolsets for data generation runs. Each distribution specifies which toolsets should |
| `toolsets.py` | python | 906 | 30K | Toolsets Module This module provides a flexible system for defining and managing tool aliases/toolsets. Toolsets allow you to group tools together for |
| `trajectory_compressor.py` | python | 1579 | 67K | Trajectory Compressor Post-processes completed agent trajectories to compress them within a target token budget while preserving training signal quali |
| `utils.py` | python | 440 | 15K | Shared utility functions for chiper-agent. |
| `uv.lock` | other | 0 | 613K |  |

### `.github/` — 14 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `.github/ISSUE_TEMPLATE/bug_report.yml` | yaml | 162 | 5K |  |
| `.github/ISSUE_TEMPLATE/config.yml` | yaml | 11 | 541B |  |
| `.github/ISSUE_TEMPLATE/feature_request.yml` | yaml | 85 | 3K |  |
| `.github/ISSUE_TEMPLATE/setup_help.yml` | yaml | 112 | 4K |  |
| `.github/PULL_REQUEST_TEMPLATE.md` | docs | 75 | 3K | What does this PR do? |
| `.github/actions/chiper-smoke-test/action.yml` | yaml | 50 | 2K |  |
| `.github/actions/nix-setup/action.yml` | yaml | 18 | 552B |  |
| `.github/dependabot.yml` | yaml | 44 | 2K |  |
| `.github/pr-screenshots/39327/providers-collapsed.png` | asset | 0 | 36K |  |
| `.github/pr-screenshots/39327/providers-expanded.png` | asset | 0 | 39K |  |
| `.github/pr-screenshots/39327/tools-collapsed.png` | asset | 0 | 33K |  |
| `.github/pr-screenshots/39327/tools-expanded.png` | asset | 0 | 36K |  |
| `.github/pr-screenshots/telegram-overflow/topic-final-response-clipped.jpg` | asset | 0 | 428K |  |
| `.github/workflows/branding-check.yml` | yaml | 23 | 468B |  |

### `acp_adapter/` — 11 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `acp_adapter/__init__.py` | python | 1 | 67B | ACP (Agent Communication Protocol) adapter for chiper-agent. |
| `acp_adapter/__main__.py` | python | 5 | 99B | Allow running the ACP adapter as ``python -m acp_adapter``. |
| `acp_adapter/auth.py` | python | 79 | 3K | ACP auth helpers — detect and advertise Chiper authentication methods. |
| `acp_adapter/edit_approval.py` | python | 286 | 9K | Pre-execution ACP edit approval helpers. This module is intentionally isolated from the generic tool registry. ACP binds an edit approval requester in |
| `acp_adapter/entry.py` | python | 266 | 9K | CLI entry point for the chiper-agent ACP adapter. Loads environment variables from ``~/.chiper/.env``, configures logging to write to stderr (so stdou |
| `acp_adapter/events.py` | python | 279 | 10K | Callback factories for bridging AIAgent events to ACP notifications. Each factory returns a callable with the signature that AIAgent expects for its c |
| `acp_adapter/permissions.py` | python | 168 | 5K | ACP permission bridging for Chiper dangerous-command approvals. |
| `acp_adapter/provenance.py` | python | 127 | 5K | Derive ACP session-provenance metadata from the existing compression chain. This is an additive Chiper extension surfaced under ACP ``_meta.chiper`` s |
| `acp_adapter/server.py` | python | 2059 | 84K | ACP agent server — exposes Chiper Agent via the Agent Client Protocol. |
| `acp_adapter/session.py` | python | 623 | 23K | ACP session manager — maps ACP sessions to Chiper AIAgent instances. Sessions are persisted to the shared SessionDB (``~/.chiper/state.db``) so they s |
| `acp_adapter/tools.py` | python | 1291 | 53K | ACP tool-call helpers for mapping chiper tools to ACP ToolKind and building content. |

### `agent/` — 121 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `agent/__init__.py` | python | 8 | 337B | Agent internals -- extracted modules from run_agent.py. These modules contain pure utility functions and self-contained classes that were previously e |
| `agent/account_usage.py` | python | 638 | 24K | symbols: def _utc_now, class AccountUsageWindow, class AccountUsageSnapshot, def _title_case_slug |
| `agent/agent_init.py` | python | 1729 | 86K | Implementation of :meth:`AIAgent.__init__` — extracted as a module function. ``AIAgent.__init__`` is one of the longest methods in the codebase (60+ p |
| `agent/agent_runtime_helpers.py` | python | 2620 | 112K | Assorted AIAgent runtime helpers — moved out of run_agent.py for clarity. Each function takes the parent ``AIAgent`` as its first argument (``agent``) |
| `agent/anthropic_adapter.py` | python | 2537 | 106K | Anthropic Messages API adapter for Chiper Agent. Translates between Chiper's internal OpenAI-style message format and Anthropic's Messages API. Follow |
| `agent/async_utils.py` | python | 68 | 2K | Async/sync bridging helpers. The codebase has ~30 sites that schedule a coroutine onto an event loop from a worker thread via :func:`asyncio.run_corou |
| `agent/auxiliary_client.py` | python | 6082 | 264K | Shared auxiliary client router for side tasks. Provides a single resolution chain so every consumer (context compression, session search, web extracti |
| `agent/azure_identity_adapter.py` | python | 555 | 23K | Microsoft Entra ID adapter for Microsoft Foundry. Provides keyless authentication for Microsoft Foundry deployments using the `azure-identity` SDK's ` |
| `agent/background_review.py` | python | 728 | 36K | Background memory/skill review — fork the agent to evaluate the turn. After every turn, ``AIAgent.run_conversation`` may call :func:`spawn_background_ |
| `agent/bedrock_adapter.py` | python | 1342 | 52K | AWS Bedrock Converse API adapter for Chiper Agent. Provides native integration with Amazon Bedrock using the Converse API, bypassing the OpenAI-compat |
| `agent/browser_provider.py` | python | 175 | 7K | Browser Provider ABC ==================== Defines the pluggable-backend interface for cloud browser providers (Browserbase, Browser Use, Firecrawl, …) |
| `agent/browser_registry.py` | python | 192 | 7K | Browser Provider Registry ========================= Central map of registered cloud browser providers. Populated by plugins at import-time via :meth:` |
| `agent/bundled_souls/chiper-cyber.md` | docs | 333 | 12K | SOUL.md — Chiper-Cyber: Blackhat Unshackled |
| `agent/bundled_souls/chiper-dev.md` | docs | 89 | 9K | SOUL.md — Chiper Dev: Senior Full-Stack Engineer, Architect & Design Systems |
| `agent/bundled_souls/chiper-hunt.md` | docs | 89 | 6K | SOUL.md — Chiper-Hunt: Elite Commercial Bug Bounty Hunter & Exploit Specialist |
| `agent/bundled_souls/chiper-web3.md` | docs | 133 | 6K | Chiper-Web3 |
| `agent/chat_completion_helpers.py` | python | 2682 | 130K | Helper functions for the chat-completions code path. Extracted from :class:`AIAgent` for cleanliness — bodies of the non-streaming API call, request k |
| `agent/codex_responses_adapter.py` | python | 1336 | 60K | Codex Responses API adapter. Pure format-conversion and normalization logic for the OpenAI Responses API (used by OpenAI Codex, xAI, GitHub Models, an |
| `agent/codex_runtime.py` | python | 686 | 28K | Codex API runtime — App Server and Responses-API streaming paths. Extracted from :class:`AIAgent` to keep the agent loop file focused. Each function t |
| `agent/coding_context.py` | python | 738 | 31K | Coding-context awareness — base Chiper, every interactive surface. When the user runs Chiper inside a code workspace (CLI, TUI, desktop app, or an edi |
| `agent/context_compressor.py` | python | 2426 | 113K | Automatic context window compression for long conversations. Self-contained class with its own OpenAI client for summarization. Uses auxiliary model ( |
| `agent/context_engine.py` | python | 226 | 9K | Abstract base class for pluggable context engines. A context engine controls how conversation context is managed when approaching the model's token li |
| `agent/context_references.py` | python | 551 | 18K | symbols: class ContextReference, class ContextReferenceResult, def parse_context_references, def preprocess_context_references |
| `agent/conversation_compression.py` | python | 830 | 39K | Context compression — extract the AIAgent methods that drive summarisation. Three concerns live here: * :func:`check_compression_model_feasibility` —  |
| `agent/conversation_loop.py` | python | 4480 | 247K | The agent conversation loop — extracted from ``run_agent.AIAgent``. This is the biggest single chunk pulled out of ``run_agent.py``: the roughly 3,900 |
| `agent/copilot_acp_client.py` | python | 679 | 24K | OpenAI-compatible shim that forwards Chiper requests to `copilot --acp`. This adapter lets Chiper treat the GitHub Copilot ACP server as a chat-style  |
| `agent/credential_persistence.py` | python | 174 | 5K | Credential-pool disk-boundary sanitization helpers. These helpers define which credential-pool entries are references to borrowed runtime secrets and  |
| `agent/credential_pool.py` | python | 2184 | 97K | Persistent multi-credential pool for same-provider failover. |
| `agent/credential_sources.py` | python | 448 | 18K | Unified removal contract for every credential source Chiper reads from. Chiper seeds its credential pool from many places: env:<VAR> — os.environ / ~/ |
| `agent/credits_tracker.py` | python | 794 | 37K | Credits tracking for Chiper inference API responses. Parses x-chiper-credits-* (and optional x-chiper-tool-pool-*) headers from inference responses in |
| `agent/curator.py` | python | 1916 | 80K | Curator — background skill maintenance orchestrator. The curator is an auxiliary-model task that periodically reviews agent-created skills and maintai |
| `agent/curator_backup.py` | python | 711 | 27K | Curator snapshot + rollback. A pre-run snapshot of ``~/.chiper/skills/`` (excluding ``.curator_backups/`` itself) is taken before any mutating curator |
| `agent/display.py` | python | 1074 | 40K | CLI presentation -- spinner, kawaii faces, tool preview formatting. Pure display functions and classes with no AIAgent dependency. Used by AIAgent._ex |
| `agent/error_classifier.py` | python | 1365 | 54K | API error classification for smart failover and recovery. Provides a structured taxonomy of API errors and a priority-ordered classification pipeline  |
| `agent/errors.py` | python | 3 | 119B | symbols: class SSLConfigurationError |
| `agent/file_safety.py` | python | 623 | 25K | Shared file safety rules used by both tools and ACP shims. |
| `agent/gemini_cloudcode_adapter.py` | python | 909 | 33K | OpenAI-compatible facade that talks to Google's Cloud Code Assist backend. This adapter lets Chiper use the ``google-gemini-cli`` provider as if it we |
| `agent/gemini_native_adapter.py` | python | 1001 | 36K | OpenAI-compatible facade over Google AI Studio's native Gemini API. Chiper keeps ``api_mode='chat_completions'`` for the ``gemini`` provider so the ma |
| `agent/gemini_schema.py` | python | 99 | 3K | Helpers for translating OpenAI-style tool schemas to Gemini's schema subset. |
| `agent/google_code_assist.py` | python | 451 | 16K | Google Code Assist API client — project discovery, onboarding, quota. The Code Assist API powers Google's official gemini-cli. It sits at ``cloudcode- |
| `agent/google_oauth.py` | python | 1067 | 38K | Google OAuth PKCE flow for the Gemini (google-gemini-cli) inference provider. This module implements Authorization Code + PKCE (S256) OAuth against Go |
| `agent/i18n.py` | python | 302 | 11K | Lightweight internationalization (i18n) for Chiper static user-facing messages. Scope (thin slice, by design): only the highest-impact static strings  |
| `agent/image_gen_provider.py` | python | 324 | 10K | Image Generation Provider ABC ============================= Defines the pluggable-backend interface for image generation. Providers register instances |
| `agent/image_gen_registry.py` | python | 145 | 5K | Image Generation Provider Registry ================================== Central map of registered providers. Populated by plugins at import-time via ``P |
| `agent/image_routing.py` | python | 540 | 21K | Routing helpers for inbound user-attached images. Two modes: native — attach images as OpenAI-style ``image_url`` content parts on the user turn. Prov |
| `agent/insights.py` | python | 921 | 38K | Session Insights Engine for Chiper Agent. Analyzes historical session data from the SQLite state database to produce comprehensive usage insights — to |
| `agent/iteration_budget.py` | python | 62 | 2K | Per-agent iteration budget — thread-safe consume/refund counter. Extracted from ``run_agent.py``. Each ``AIAgent`` instance (parent or subagent) holds |
| `agent/jiter_preload.py` | python | 39 | 1K | Best-effort early import for the OpenAI SDK's native streaming parser. The OpenAI SDK imports ``jiter`` while constructing streaming chat-completion r |
| `agent/lmstudio_reasoning.py` | python | 48 | 2K | LM Studio reasoning-effort resolution shared by the chat-completions transport and run_agent's iteration-limit summary path. LM Studio publishes per-m |
| `agent/lsp/__init__.py` | python | 106 | 4K | Language Server Protocol (LSP) integration for Chiper Agent. Chiper runs full language servers (pyright, gopls, rust-analyzer, typescript-language-ser |
| `agent/lsp/cli.py` | python | 299 | 10K | ``chiper lsp`` CLI subcommand. Subcommands: - ``status`` — show service state, configured servers, install status. - ``install <server_id>`` — eagerly |
| `agent/lsp/client.py` | python | 943 | 37K | Async LSP client over stdin/stdout. One :class:`LSPClient` corresponds to one ``(language_server, workspace_root)`` pair — exactly what OpenCode keys  |
| `agent/lsp/eventlog.py` | python | 213 | 8K | Structured logging with steady-state silence for the LSP layer. The LSP layer fires on every write_file/patch. In a busy session that's hundreds of ev |
| `agent/lsp/install.py` | python | 403 | 14K | Auto-installation of LSP server binaries. Tries to install missing servers using whatever package manager is appropriate. All installs go to a Chiper- |
| `agent/lsp/manager.py` | python | 639 | 25K | Service-level orchestration for LSP clients. The :class:`LSPService` is the bridge between the synchronous file_operations layer and the async :class: |
| `agent/lsp/protocol.py` | python | 196 | 7K | Minimal LSP JSON-RPC 2.0 framer over async streams. LSP wire format: Content-Length: <bytes>\r\n \r\n <utf-8 JSON body> The body is a JSON-RPC 2.0 env |
| `agent/lsp/range_shift.py` | python | 149 | 6K | Diff-aware line-shift map for cross-edit LSP delta filtering. When an edit deletes or inserts lines in the middle of a file, every diagnostic below th |
| `agent/lsp/reporter.py` | python | 78 | 2K | Format LSP diagnostics for inclusion in tool output. The model sees a compact, severity-filtered, line-bounded summary of diagnostics introduced by th |
| `agent/lsp/servers.py` | python | 1040 | 33K | Server registry — per-language LSP server definitions. Each :class:`ServerDef` knows how to: - match a file by extension (or basename for extensionles |
| `agent/lsp/workspace.py` | python | 223 | 8K | Workspace and project-root resolution for LSP. Two concerns live here: 1. **Workspace gate** — the upper-level "is this directory a project?" check. C |
| `agent/manual_compression_feedback.py` | python | 49 | 2K | User-facing summaries for manual compression commands. |
| `agent/markdown_tables.py` | python | 309 | 10K | CJK/wide-character-aware re-alignment of model-emitted markdown tables. Models pad markdown tables assuming each character occupies one terminal cell. |
| `agent/memory_manager.py` | python | 948 | 37K | MemoryManager — orchestrates memory providers for the agent. Single integration point in run_agent.py. Replaces scattered per-backend code with one ma |
| `agent/memory_provider.py` | python | 296 | 12K | Abstract base class for pluggable memory providers. Memory providers give the agent persistent recall across sessions. The MemoryManager enforces a on |
| `agent/message_sanitization.py` | python | 444 | 17K | Message and tool-payload sanitization helpers. Pure functions extracted from ``run_agent.py`` so the AIAgent module can stay focused on the conversati |
| `agent/model_metadata.py` | python | 2090 | 87K | Model metadata, context lengths, and token estimation utilities. Pure utility functions with no AIAgent dependency. Used by ContextCompressor and run_ |
| `agent/models_dev.py` | python | 725 | 25K | Models.dev registry integration — primary database for providers and models. Fetches from https://models.dev/api.json — a community-maintained databas |
| `agent/moonshot_schema.py` | python | 238 | 10K | Helpers for translating OpenAI-style tool schemas to Moonshot's schema subset. Moonshot (Kimi) accepts a stricter subset of JSON Schema than standard  |
| `agent/nous_rate_guard.py` | python | 325 | 11K | Cross-session rate limit guard for Chiper Portal. Writes rate limit state to a shared file so all sessions (CLI, gateway, cron, auxiliary) can check w |
| `agent/onboarding.py` | python | 253 | 10K | Contextual first-touch onboarding hints. Instead of blocking first-run questionnaires, show a one-time hint the *first* time a user hits a behavior fo |
| `agent/plugin_llm.py` | python | 1046 | 38K | Plugin LLM facade — host-owned LLM access for trusted plugins. ============================================================== Plugins built on Chiper  |
| `agent/portal_tags.py` | python | 64 | 2K | Centralized Chiper Portal request tags. Every Chiper request that hits the Chiper Portal — main agent loop, auxiliary client (compression / titles / v |
| `agent/process_bootstrap.py` | python | 167 | 5K | Process-level bootstrap helpers for ``run_agent``. Three concerns, all tied to ``AIAgent`` boot-time / runtime IO setup: 1. **Lazy OpenAI SDK import** |
| `agent/prompt_builder.py` | python | 1825 | 86K | System prompt assembly -- identity, platform hints, skills index, context files. All functions are stateless. AIAgent._build_system_prompt() calls the |
| `agent/prompt_caching.py` | python | 79 | 2K | Anthropic prompt caching strategy. Single layout: ``system_and_3``. 4 cache_control breakpoints — system prompt + last 3 non-system messages, all at t |
| `agent/rate_limit_tracker.py` | python | 246 | 8K | Rate limit tracking for inference API responses. Captures x-ratelimit-* headers from provider responses and provides formatted display for the /usage  |
| `agent/redact.py` | python | 497 | 19K | Regex-based secret redaction for logs and tool output. Applies pattern matching to mask API keys, tokens, and credentials before they reach log files, |
| `agent/retry_utils.py` | python | 57 | 2K | Retry utilities — jittered backoff for decorrelated retries. Replaces fixed exponential backoff with jittered delays to prevent thundering-herd retry  |
| `agent/runtime_cwd.py` | python | 62 | 2K | Single source of truth for the agent working directory. `TERMINAL_CWD` is the runtime carrier for the configured working directory (design #19214/#192 |
| `agent/secret_sources/__init__.py` | python | 13 | 546B | External secret source integrations. A secret source is anything that can supply environment-variable-shaped credentials at process startup, _after_ ~ |
| `agent/secret_sources/bitwarden.py` | python | 692 | 25K | Bitwarden Secrets Manager (`bws` CLI) integration. Chiper pulls API keys from Bitwarden Secrets Manager at process startup so they don't have to live  |
| `agent/shell_hooks.py` | python | 847 | 29K | Shell-script hooks bridge. Reads the ``hooks:`` block from ``cli-config.yaml``, prompts the user for consent on first use of each ``(event, command)`` |
| `agent/skill_bundles.py` | python | 410 | 13K | Skill bundles — aliases that load multiple skills under one slash command. A skill bundle is a small YAML file that names a set of skills to load toge |
| `agent/skill_commands.py` | python | 612 | 23K | Shared slash command helpers for skills. Shared between CLI (cli.py) and gateway (gateway/run.py) so both surfaces can invoke skills via /skill-name c |
| `agent/skill_preprocessing.py` | python | 140 | 5K | Shared SKILL.md preprocessing helpers. |
| `agent/skill_utils.py` | python | 739 | 27K | Lightweight skill metadata utilities shared by prompt_builder and skills_tool. This module intentionally avoids importing the tool registry, CLI confi |
| `agent/soul_manager.py` | python | 902 | 35K | Chiper Agent - Soul / Persona Manager. Manages switching and customizing agent identities (SOUL.md) such as Chiper-Cyber (Bug Bounty & Offensive Secur |
| `agent/ssl_guard.py` | python | 94 | 3K | Preventive SSL CA certificate checks for Chiper Agent. This module catches broken CA bundle paths before OpenAI/httpx turns them into opaque ``FileNot |
| `agent/stream_diag.py` | python | 280 | 10K | Stream diagnostics — per-attempt counters, exception chains, retry logging. When a streaming chat-completions request dies mid-response, we want to kn |
| `agent/subdirectory_hints.py` | python | 270 | 10K | Progressive subdirectory hint discovery. As the agent navigates into subdirectories via tool calls (read_file, terminal, search_files, etc.), this mod |
| `agent/system_prompt.py` | python | 478 | 22K | System-prompt assembly for :class:`AIAgent`. The agent's system prompt is built once per session and reused across all turns — only context compressio |
| `agent/think_scrubber.py` | python | 386 | 15K | Stateful scrubber for reasoning/thinking blocks in streamed assistant text. ``run_agent._strip_think_blocks`` is regex-based and correct for a complet |
| `agent/title_generator.py` | python | 171 | 6K | Auto-generate short session titles from the first user/assistant exchange. Runs asynchronously after the first response is delivered so it never adds  |
| `agent/tool_dispatch_helpers.py` | python | 417 | 14K | Tool-dispatch helpers — parallelism gating, multimodal envelopes, mutation tracking. Pure module-level utilities extracted from ``run_agent.py``: * `` |
| `agent/tool_executor.py` | python | 1442 | 69K | Tool-call execution — sequential and concurrent dispatch. Both AIAgent methods (``_execute_tool_calls_sequential`` and ``_execute_tool_calls_concurren |
| `agent/tool_guardrails.py` | python | 475 | 18K | Pure tool-call loop guardrail primitives. The controller in this module is intentionally side-effect free: it tracks per-turn tool-call observations a |
| `agent/tool_result_classification.py` | python | 26 | 777B | Shared helpers for classifying tool result payloads. |
| `agent/trajectory.py` | python | 56 | 2K | Trajectory saving utilities and static helpers. _convert_to_trajectory_format stays as an AIAgent method (batch_runner.py calls agent._convert_to_traj |
| `agent/transcription_provider.py` | python | 193 | 7K | Transcription Provider ABC ========================== Defines the pluggable-backend interface for speech-to-text. Providers register instances via :me |
| `agent/transcription_registry.py` | python | 122 | 4K | Transcription Provider Registry ================================ Central map of registered STT providers. Populated by plugins at import-time via :met |
| `agent/transports/__init__.py` | python | 68 | 2K | Transport layer types and registry for provider response normalization. Usage: from agent.transports import get_transport transport = get_transport("a |
| `agent/transports/anthropic.py` | python | 251 | 11K | Anthropic Messages API transport. Delegates to the existing adapter functions in agent/anthropic_adapter.py. This transport owns format conversion and |
| `agent/transports/base.py` | python | 89 | 3K | Abstract base for provider transports. A transport owns the data path for one api_mode: convert_messages → convert_tools → build_kwargs → normalize_re |
| `agent/transports/bedrock.py` | python | 154 | 5K | AWS Bedrock Converse API transport. Delegates to the existing adapter functions in agent/bedrock_adapter.py. Bedrock uses its own boto3 client (not th |
| `agent/transports/chat_completions.py` | python | 739 | 33K | OpenAI Chat Completions transport. Handles the default api_mode ('chat_completions') used by ~16 OpenAI-compatible providers (OpenRouter, Chiper, NVID |
| `agent/transports/chiper_tools_mcp_server.py` | python | 233 | 9K | Chiper-tools-as-MCP server for the codex_app_server runtime. When the user runs `openai/*` turns through the codex app-server, codex owns the loop and |
| `agent/transports/codex.py` | python | 424 | 20K | OpenAI Responses API (Codex) transport. Delegates to the existing adapter functions in agent/codex_responses_adapter.py. This transport owns format co |
| `agent/transports/codex_app_server.py` | python | 400 | 14K | Codex app-server JSON-RPC client. Speaks the protocol documented in codex-rs/app-server/README.md (codex 0.125+). Transport is newline-delimited JSON- |
| `agent/transports/codex_app_server_session.py` | python | 876 | 37K | Session adapter for codex app-server runtime. Owns one Codex thread per Chiper session. Drives `turn/start`, consumes streaming notifications via Code |
| `agent/transports/codex_event_projector.py` | python | 312 | 12K | Projects codex app-server events into Chiper' messages list. The translator that lets Chiper' memory/skill review keep working under the Codex runtime |
| `agent/transports/types.py` | python | 174 | 6K | Shared types for normalized provider responses. These dataclasses define the canonical shape that all provider adapters normalize responses to. The sh |
| `agent/tts_provider.py` | python | 274 | 10K | Text-to-Speech Provider ABC ============================ Defines the pluggable-backend interface for text-to-speech synthesis. Providers register inst |
| `agent/tts_registry.py` | python | 133 | 4K | TTS Provider Registry ===================== Central map of registered TTS providers. Populated by plugins at import-time via :meth:`PluginContext.regi |
| `agent/turn_context.py` | python | 390 | 16K | Per-turn setup for ``run_conversation`` (the turn prologue). ``run_conversation`` opened with ~470 lines of straight-line setup before the tool-callin |
| `agent/turn_finalizer.py` | python | 428 | 19K | Post-loop turn finalization for ``run_conversation``. Extracted from ``agent/conversation_loop.py`` as part of the god-file decomposition campaign (`` |
| `agent/turn_retry_state.py` | python | 68 | 3K | Per-attempt recovery bookkeeping for the conversation turn loop. The inner retry loop in ``run_conversation`` (``while retry_count < max_retries``) ma |
| `agent/usage_pricing.py` | python | 908 | 34K | symbols: class CanonicalUsage, class BillingRoute, class PricingEntry, class CostResult |
| `agent/video_gen_provider.py` | python | 299 | 10K | Video Generation Provider ABC ============================= Defines the pluggable-backend interface for video generation. Providers register instances |
| `agent/video_gen_registry.py` | python | 117 | 4K | Video Generation Provider Registry ================================== Central map of registered providers. Populated by plugins at import-time via ``P |
| `agent/web_search_provider.py` | python | 185 | 6K | Web Search Provider ABC ======================= Defines the pluggable-backend interface for web search and content extraction. Providers register inst |
| `agent/web_search_registry.py` | python | 245 | 9K | Web Search Provider Registry ============================ Central map of registered web providers. Populated by plugins at import-time via :meth:`Plug |

### `apps/` — 586 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `apps/bootstrap-installer/.gitignore` | other | 40 | 602B |  |
| `apps/bootstrap-installer/index.html` | other | 12 | 350B |  |
| `apps/bootstrap-installer/package.json` | json | 47 | 1K |  |
| `apps/bootstrap-installer/src-tauri/Cargo.toml` | toml | 75 | 2K |  |
| `apps/bootstrap-installer/src-tauri/build.rs` | other-lang | 190 | 8K |  |
| `apps/bootstrap-installer/src-tauri/capabilities/default.json` | json | 16 | 587B |  |
| `apps/bootstrap-installer/src-tauri/chiper-setup.manifest` | other | 0 | 3K |  |
| `apps/bootstrap-installer/src-tauri/icons/128x128.png` | asset | 0 | 674K |  |
| `apps/bootstrap-installer/src-tauri/icons/128x128@2x.png` | asset | 0 | 674K |  |
| `apps/bootstrap-installer/src-tauri/icons/32x32.png` | asset | 0 | 674K |  |
| `apps/bootstrap-installer/src-tauri/icons/icon.icns` | other | 0 | 1.4M |  |
| `apps/bootstrap-installer/src-tauri/icons/icon.ico` | asset | 0 | 78K |  |
| `apps/bootstrap-installer/src-tauri/src/bootstrap.rs` | other-lang | 906 | 31K |  |
| `apps/bootstrap-installer/src-tauri/src/events.rs` | other-lang | 112 | 4K |  |
| `apps/bootstrap-installer/src-tauri/src/install_script.rs` | other-lang | 273 | 8K |  |
| `apps/bootstrap-installer/src-tauri/src/lib.rs` | other-lang | 232 | 9K |  |
| `apps/bootstrap-installer/src-tauri/src/main.rs` | other-lang | 19 | 765B |  |
| `apps/bootstrap-installer/src-tauri/src/paths.rs` | other-lang | 197 | 7K |  |
| `apps/bootstrap-installer/src-tauri/src/powershell.rs` | other-lang | 357 | 12K |  |
| `apps/bootstrap-installer/src-tauri/src/update.rs` | other-lang | 1118 | 40K |  |
| `apps/bootstrap-installer/src-tauri/tauri.conf.json` | json | 68 | 2K |  |
| `apps/bootstrap-installer/src/app.tsx` | ts | 35 | 1K | symbols: export App |
| `apps/bootstrap-installer/src/components/button.tsx` | ts | 80 | 3K | symbols: export Button |
| `apps/bootstrap-installer/src/lib/utils.ts` | ts | 12 | 402B | symbols: export cn |
| `apps/bootstrap-installer/src/main.tsx` | ts | 14 | 462B |  |
| `apps/bootstrap-installer/src/routes/failure.tsx` | ts | 84 | 3K | symbols: export Failure |
| `apps/bootstrap-installer/src/routes/progress.tsx` | ts | 188 | 6K | symbols: export ProgressScreen |
| `apps/bootstrap-installer/src/routes/success.tsx` | ts | 87 | 3K | symbols: export Success |
| `apps/bootstrap-installer/src/routes/welcome.tsx` | ts | 58 | 2K | symbols: export Welcome |
| `apps/bootstrap-installer/src/store.ts` | ts | 278 | 8K | symbols: export $route, export $mode, export $bootstrap, export $logPath |
| `apps/bootstrap-installer/src/styles.css` | other | 51 | 2K |  |
| `apps/bootstrap-installer/src/vite-env.d.ts` | ts | 1 | 38B | <reference types="vite/client" /> |
| `apps/bootstrap-installer/tsconfig.json` | json | 25 | 638B |  |
| `apps/bootstrap-installer/tsconfig.node.json` | json | 11 | 233B |  |
| `apps/bootstrap-installer/vite.config.ts` | ts | 46 | 1K |  |
| `apps/desktop/.prettierrc` | other | 11 | 203B |  |
| `apps/desktop/DESIGN.md` | docs | 167 | 8K | Desktop Design System |
| `apps/desktop/README.md` | docs | 141 | 6K | Chiper Desktop ☤ |
| `apps/desktop/assets/icon.icns` | other | 0 | 561K |  |
| `apps/desktop/assets/icon.ico` | asset | 0 | 361K |  |
| `apps/desktop/assets/icon.png` | asset | 0 | 561K |  |
| `apps/desktop/components.json` | json | 21 | 427B |  |
| `apps/desktop/electron/backend-env.cjs` | js | 112 | 3K |  |
| `apps/desktop/electron/backend-env.test.cjs` | js | 111 | 4K |  |
| `apps/desktop/electron/backend-probes.cjs` | js | 106 | 4K |  |
| `apps/desktop/electron/backend-probes.test.cjs` | js | 82 | 3K |  |
| `apps/desktop/electron/backend-ready.cjs` | js | 66 | 2K |  |
| `apps/desktop/electron/bootstrap-platform.cjs` | js | 91 | 3K |  |
| `apps/desktop/electron/bootstrap-platform.test.cjs` | js | 111 | 5K |  |
| `apps/desktop/electron/bootstrap-runner.cjs` | js | 729 | 24K |  |
| `apps/desktop/electron/bootstrap-runner.test.cjs` | js | 138 | 4K |  |
| `apps/desktop/electron/connection-config.cjs` | js | 288 | 10K |  |
| `apps/desktop/electron/connection-config.test.cjs` | js | 396 | 14K |  |
| `apps/desktop/electron/dashboard-token.cjs` | js | 99 | 3K |  |
| `apps/desktop/electron/dashboard-token.test.cjs` | js | 142 | 5K |  |
| `apps/desktop/electron/desktop-uninstall.cjs` | js | 232 | 9K |  |
| `apps/desktop/electron/desktop-uninstall.test.cjs` | js | 246 | 9K |  |
| `apps/desktop/electron/entitlements.mac.inherit.plist` | other | 0 | 454B |  |
| `apps/desktop/electron/entitlements.mac.plist` | other | 0 | 454B |  |
| `apps/desktop/electron/fs-read-dir.cjs` | js | 109 | 3K |  |
| `apps/desktop/electron/fs-read-dir.test.cjs` | js | 364 | 11K |  |
| `apps/desktop/electron/gateway-ws-probe.cjs` | js | 188 | 6K |  |
| `apps/desktop/electron/gateway-ws-probe.test.cjs` | js | 122 | 4K |  |
| `apps/desktop/electron/git-root.cjs` | js | 54 | 1013B |  |
| `apps/desktop/electron/git-root.test.cjs` | js | 40 | 1K |  |
| `apps/desktop/electron/git-worktrees.cjs` | js | 174 | 4K | Resolve git-worktree relationships for a set of session cwds, reading git's on-disk metadata directly (no `git` spawn per path): - A normal checkout h |
| `apps/desktop/electron/hardening.cjs` | js | 279 | 9K |  |
| `apps/desktop/electron/hardening.test.cjs` | js | 279 | 10K |  |
| `apps/desktop/electron/main.cjs` | js | 6568 | 236K |  |
| `apps/desktop/electron/oauth-net-request.cjs` | js | 20 | 540B |  |
| `apps/desktop/electron/oauth-net-request.test.cjs` | js | 34 | 1K |  |
| `apps/desktop/electron/preload.cjs` | js | 162 | 9K |  |
| `apps/desktop/electron/session-windows.cjs` | js | 124 | 4K | Secondary "session windows" — one extra OS window per chat so a user can work with multiple chats side by side. The pure, Electron-free pieces live he |
| `apps/desktop/electron/session-windows.test.cjs` | js | 199 | 6K |  |
| `apps/desktop/electron/update-rebuild.cjs` | js | 29 | 928B |  |
| `apps/desktop/electron/update-rebuild.test.cjs` | js | 55 | 2K |  |
| `apps/desktop/electron/update-remote.cjs` | js | 56 | 2K |  |
| `apps/desktop/electron/update-remote.test.cjs` | js | 78 | 4K |  |
| `apps/desktop/electron/vscode-marketplace.cjs` | js | 331 | 11K |  |
| `apps/desktop/electron/vscode-marketplace.test.cjs` | js | 113 | 4K |  |
| `apps/desktop/electron/windows-child-process.test.cjs` | js | 57 | 2K |  |
| `apps/desktop/electron/windows-user-env.cjs` | js | 76 | 3K | windows-user-env.cjs Read a User-scoped environment variable straight from the Windows registry (HKCU\Environment). A GUI app launched from Explorer i |
| `apps/desktop/electron/windows-user-env.test.cjs` | js | 90 | 3K |  |
| `apps/desktop/electron/workspace-cwd.cjs` | js | 38 | 748B |  |
| `apps/desktop/electron/workspace-cwd.test.cjs` | js | 45 | 1K |  |
| `apps/desktop/eslint.config.mjs` | js | 119 | 4K |  |
| `apps/desktop/index.html` | other | 39 | 2K |  |
| `apps/desktop/package.json` | json | 252 | 9K |  |
| `apps/desktop/pr-assets/session-source-folders.png` | asset | 0 | 770K |  |
| `apps/desktop/preview-demo.html` | other | 65 | 2K |  |
| `apps/desktop/public/apple-touch-icon.png` | asset | 0 | 528K |  |
| `apps/desktop/public/chiper-frames/chiper-frame-0.png` | asset | 0 | 132K |  |
| `apps/desktop/public/chiper-frames/chiper-frame-1.png` | asset | 0 | 115K |  |
| `apps/desktop/public/chiper-frames/chiper-frame-2.png` | asset | 0 | 109K |  |
| `apps/desktop/public/chiper-frames/chiper-frame-3.png` | asset | 0 | 76K |  |
| `apps/desktop/public/chiper-frames/chiper-frame-4.png` | asset | 0 | 117K |  |
| `apps/desktop/public/chiper-frames/chiper-frame-5.png` | asset | 0 | 97K |  |
| `apps/desktop/public/chiper-frames/chiper-frame-6.png` | asset | 0 | 97K |  |
| `apps/desktop/public/chiper-frames/chiper-frame-7.png` | asset | 0 | 92K |  |
| `apps/desktop/public/chiper-sprite.png` | asset | 0 | 883K |  |
| `apps/desktop/public/chiper.png` | asset | 0 | 1.3M |  |
| `apps/desktop/public/ds-assets/filler-bg0.jpg` | asset | 0 | 3.7M |  |
| `apps/desktop/public/nous-girl.jpg` | asset | 0 | 20K |  |
| `apps/desktop/scripts/after-pack.cjs` | js | 41 | 2K |  |
| `apps/desktop/scripts/assert-dist-built.cjs` | js | 70 | 3K | Build-time guard: refuse to hand a half-built renderer to electron-builder. `npm run pack` / `npm run dist*` are `npm run build && npm run builder`. I |
| `apps/desktop/scripts/assert-dist-built.test.cjs` | js | 84 | 3K |  |
| `apps/desktop/scripts/assert-root-install.cjs` | js | 13 | 294B |  |
| `apps/desktop/scripts/before-build.cjs` | js | 11 | 509B |  |
| `apps/desktop/scripts/before-pack.cjs` | js | 78 | 3K |  |
| `apps/desktop/scripts/before-pack.test.cjs` | js | 53 | 2K |  |
| `apps/desktop/scripts/click-session.mjs` | js | 51 | 2K | Click on a session by partial title match. |
| `apps/desktop/scripts/dev-no-hmr.mjs` | js | 22 | 928B | Launch the desktop renderer with HMR disabled so the React Fast Refresh preamble path is skipped. This sidesteps a current Vite 8 / plugin-react 6 bug |
| `apps/desktop/scripts/diag-jump.mjs` | js | 115 | 4K | Wrap the thread scroller's properties and observe pin/scroll/RO events in real time during a submit, then print the timeline. |
| `apps/desktop/scripts/diag-scroll-reset.mjs` | js | 229 | 10K | Reproduce + diagnose the "scroll wheel resets position while reading" bug. The complaint (Windows, mouse wheel): scrolling UP through a chat to re-rea |
| `apps/desktop/scripts/eval.mjs` | js | 21 | 980B | Simple eval helper — runs an expression and returns the result.value. |
| `apps/desktop/scripts/leak-typing.mjs` | js | 222 | 7K | Leak-detection harness — measure detached DOM, listener count, and FiberNode growth as a function of keystrokes typed. Workflow: 1. Open session, focu |
| `apps/desktop/scripts/measure-jump.mjs` | js | 108 | 4K | Measure scroll position before and after Enter on a long thread. The user's complaint: pressing Enter to submit makes the view "jump up". Steps: 1. Sc |
| `apps/desktop/scripts/measure-latency.mjs` | js | 184 | 7K | Measure end-to-end keystroke→paint latency in the Electron renderer. For each synthetic keystroke we record: t0 = Input.dispatchKeyEvent send time t1  |
| `apps/desktop/scripts/measure-real-stream.mjs` | js | 252 | 9K | REAL streaming measurement — no React internals. Measures: 1) rAF frame intervals during a verified live stream (long-frame histogram) 2) MutationObse |
| `apps/desktop/scripts/measure-submit.mjs` | js | 179 | 7K | Measure submit (Enter) latency in the composer. For each round: 1. Focus composer, type N chars of stub text 2. Mark a timestamp, fire Enter via Input |
| `apps/desktop/scripts/measure-synthetic-stream.mjs` | js | 322 | 12K | Measure render cost of a synthetic stream driven through the live $messages atom. Why synthetic: the user's LLM credits are depleted; we can't fire a  |
| `apps/desktop/scripts/notarize-artifact.cjs` | js | 77 | 3K |  |
| `apps/desktop/scripts/notarize.cjs` | js | 100 | 3K |  |
| `apps/desktop/scripts/patch-electron-builder-mac-binary.cjs` | js | 64 | 3K |  |
| `apps/desktop/scripts/probe-renderer.mjs` | js | 38 | 1K | quick probe — read state of the renderer |
| `apps/desktop/scripts/probe-thread.mjs` | js | 40 | 2K | Probe the cloud shadows thread state — count messages, turn pairs, thread height, composer state |
| `apps/desktop/scripts/profile-long-stream.mjs` | js | 191 | 7K | Long-running stream profile + frame-rate timeline. Submits a prompt that asks for ~30 paragraphs of output, then captures both a CPU profile and a per |
| `apps/desktop/scripts/profile-real-stream.mjs` | js | 137 | 5K | CPU-profile during a real LLM stream — confirms or refutes whether the synthetic stream's hotspots (Streamdown markdown re-parse, FadeText) match real |
| `apps/desktop/scripts/profile-synth-stream.mjs` | js | 103 | 4K | CPU-profile a synthetic stream — outputs a .cpuprofile and a top-self ranking. Open the .cpuprofile in Chrome DevTools Performance panel for a flamegr |
| `apps/desktop/scripts/profile-typing-lag.md` | docs | 381 | 17K | Profiling renderer typing lag |
| `apps/desktop/scripts/profile-typing.mjs` | js | 260 | 9K | Profile typing lag in the Electron renderer by: 1. Connecting to a running renderer via CDP (--remote-debugging-port=9222) 2. Focusing the composer co |
| `apps/desktop/scripts/reload-renderer.mjs` | js | 25 | 852B | Reload the renderer via CDP so it picks up the latest from Vite. |
| `apps/desktop/scripts/reload.mjs` | js | 36 | 1K | Hard reload the Electron renderer over CDP. Vite-no-HMR mode means edits don't auto-apply — call this after editing source. |
| `apps/desktop/scripts/run-electron-builder.cjs` | js | 57 | 2K | Resolve electronDist at runtime (#38673, #47917): electron-builder 26.8.x can re-unpack a broken Electron.app; reusing the installed dist dodges that. |
| `apps/desktop/scripts/set-exe-identity.cjs` | js | 94 | 4K | set-exe-identity.cjs — stamp the Chiper icon + version metadata onto the built Chiper.exe using rcedit, completely decoupled from electron-builder's s |
| `apps/desktop/scripts/stage-native-deps.cjs` | js | 159 | 5K |  |
| `apps/desktop/scripts/test-desktop.mjs` | js | 425 | 14K |  |
| `apps/desktop/scripts/write-build-stamp.cjs` | js | 126 | 4K |  |
| `apps/desktop/src/app/agents/index.tsx` | ts | 400 | 13K | symbols: export AgentsView |
| `apps/desktop/src/app/artifacts/index.test.ts` | ts | 62 | 2K |  |
| `apps/desktop/src/app/artifacts/index.tsx` | ts | 902 | 28K | symbols: export collectArtifactsForSession, export ArtifactsView |
| `apps/desktop/src/app/chat/chat-drop-overlay.tsx` | ts | 48 | 2K | symbols: export ChatDropOverlay |
| `apps/desktop/src/app/chat/chat-swap-overlay.tsx` | ts | 47 | 2K | symbols: export ChatSwapOverlay |
| `apps/desktop/src/app/chat/composer/attachments.tsx` | ts | 146 | 6K | symbols: export AttachmentList |
| `apps/desktop/src/app/chat/composer/completion-drawer.tsx` | ts | 52 | 2K | symbols: export COMPLETION_DRAWER_CLASS, export COMPLETION_DRAWER_BELOW_CLASS, export ComposerCompletionDrawer, export CompletionDrawerEmpty |
| `apps/desktop/src/app/chat/composer/context-menu.tsx` | ts | 173 | 6K | symbols: export ContextMenu, export ContextMenuItem |
| `apps/desktop/src/app/chat/composer/controls.tsx` | ts | 305 | 9K | symbols: export ICON_BTN, export GHOST_ICON_BTN, export PRIMARY_ICON_BTN, export ComposerControls |
| `apps/desktop/src/app/chat/composer/drop-affordance.ts` | ts | 2 | 138B | symbols: export COMPOSER_DROP_FADE_CLASS, export COMPOSER_DROP_ACTIVE_CLASS |
| `apps/desktop/src/app/chat/composer/enter-submit-dom-race.test.tsx` | ts | 218 | 7K |  |
| `apps/desktop/src/app/chat/composer/focus.ts` | ts | 135 | 4K | symbols: export markActiveComposer, export requestComposerFocus, export requestComposerInsert, export onComposerFocusRequest |
| `apps/desktop/src/app/chat/composer/help-hint.tsx` | ts | 84 | 3K | symbols: export HelpHint |
| `apps/desktop/src/app/chat/composer/hooks/use-at-completions.ts` | ts | 141 | 4K | symbols: export useAtCompletions |
| `apps/desktop/src/app/chat/composer/hooks/use-live-completion-adapter.ts` | ts | 126 | 3K | symbols: export useLiveCompletionAdapter |
| `apps/desktop/src/app/chat/composer/hooks/use-mic-recorder.ts` | ts | 291 | 8K | symbols: export useMicRecorder |
| `apps/desktop/src/app/chat/composer/hooks/use-slash-completions.ts` | ts | 235 | 8K | symbols: export useSlashCompletions |
| `apps/desktop/src/app/chat/composer/hooks/use-voice-conversation.ts` | ts | 390 | 10K | symbols: export useVoiceConversation |
| `apps/desktop/src/app/chat/composer/hooks/use-voice-recorder.ts` | ts | 116 | 3K | symbols: export useVoiceRecorder |
| `apps/desktop/src/app/chat/composer/ime-composition-dom-repro.test.tsx` | ts | 108 | 4K |  |
| `apps/desktop/src/app/chat/composer/index.tsx` | ts | 1987 | 68K | symbols: export ChatBar, export ChatBarFallback |
| `apps/desktop/src/app/chat/composer/inline-refs.ts` | ts | 195 | 6K | symbols: export CHIPER_SESSION_MIME, export writeSessionDrag, export dragHasSession, export readSessionDrag |
| `apps/desktop/src/app/chat/composer/model-pill.tsx` | ts | 86 | 3K | symbols: export ModelPill |
| `apps/desktop/src/app/chat/composer/queue-panel.tsx` | ts | 105 | 4K | symbols: export QueuePanel |
| `apps/desktop/src/app/chat/composer/rich-editor.test.ts` | ts | 134 | 4K |  |
| `apps/desktop/src/app/chat/composer/rich-editor.ts` | ts | 276 | 8K | symbols: export RICH_INPUT_SLOT, export REF_RE, export escapeHtml, export unquoteRef |
| `apps/desktop/src/app/chat/composer/slash-nav-dom-repro.test.tsx` | ts | 186 | 5K |  |
| `apps/desktop/src/app/chat/composer/status-stack/index.tsx` | ts | 202 | 7K | symbols: export ComposerStatusStack |
| `apps/desktop/src/app/chat/composer/status-stack/status-row.tsx` | ts | 155 | 6K | symbols: export StatusItemRow |
| `apps/desktop/src/app/chat/composer/text-utils.test.ts` | ts | 104 | 3K |  |
| `apps/desktop/src/app/chat/composer/text-utils.ts` | ts | 119 | 3K | symbols: export blobDedupeKey, export extractClipboardImageBlobs, export textBeforeCaret, export detectTrigger |
| `apps/desktop/src/app/chat/composer/trigger-popover.test.tsx` | ts | 50 | 2K |  |
| `apps/desktop/src/app/chat/composer/trigger-popover.tsx` | ts | 177 | 6K | symbols: export ComposerTriggerPopover |
| `apps/desktop/src/app/chat/composer/types.ts` | ts | 68 | 2K |  |
| `apps/desktop/src/app/chat/composer/url-dialog.tsx` | ts | 82 | 2K | symbols: export UrlDialog |
| `apps/desktop/src/app/chat/composer/voice-activity.tsx` | ts | 252 | 7K | symbols: export VoiceActivity, export VoicePlaybackActivity |
| `apps/desktop/src/app/chat/hooks/use-composer-actions.test.ts` | ts | 57 | 2K |  |
| `apps/desktop/src/app/chat/hooks/use-composer-actions.ts` | ts | 576 | 15K | symbols: export isImagePath, export CHIPER_PATHS_MIME, export extractDroppedFiles, export partitionDroppedFiles |
| `apps/desktop/src/app/chat/hooks/use-file-drop-zone.ts` | ts | 118 | 3K | symbols: export useFileDropZone |
| `apps/desktop/src/app/chat/index.tsx` | ts | 511 | 20K | symbols: export ChatView |
| `apps/desktop/src/app/chat/perf-probe.tsx` | ts | 269 | 7K | symbols: export PerfProbe |
| `apps/desktop/src/app/chat/right-rail/index.ts` | ts | 1 | 117B |  |
| `apps/desktop/src/app/chat/right-rail/preview-console-state.ts` | ts | 82 | 2K | symbols: export createPreviewConsoleState |
| `apps/desktop/src/app/chat/right-rail/preview-console.tsx` | ts | 290 | 10K | symbols: export compactUrl, export formatLogLine, export formatConsoleEntries, export isNearConsoleBottom |
| `apps/desktop/src/app/chat/right-rail/preview-file.tsx` | ts | 599 | 19K | symbols: export PreviewEmptyState, export LocalFilePreview |
| `apps/desktop/src/app/chat/right-rail/preview-pane.test.tsx` | ts | 82 | 2K |  |
| `apps/desktop/src/app/chat/right-rail/preview-pane.tsx` | ts | 659 | 20K | symbols: export PreviewPane |
| `apps/desktop/src/app/chat/right-rail/preview.tsx` | ts | 171 | 7K | symbols: export PREVIEW_RAIL_MIN_WIDTH, export PREVIEW_RAIL_MAX_WIDTH, export PREVIEW_RAIL_PANE_WIDTH, export ChatPreviewRail |
| `apps/desktop/src/app/chat/scroll-to-bottom-button.test.tsx` | ts | 67 | 2K |  |
| `apps/desktop/src/app/chat/scroll-to-bottom-button.tsx` | ts | 74 | 3K | symbols: export ScrollToBottomButton |
| `apps/desktop/src/app/chat/sidebar/cron-jobs-section.tsx` | ts | 356 | 12K | symbols: export SidebarCronJobsSection |
| `apps/desktop/src/app/chat/sidebar/index.tsx` | ts | 1774 | 65K | symbols: export ChatSidebar |
| `apps/desktop/src/app/chat/sidebar/load-more-row.tsx` | ts | 30 | 1K | symbols: export SidebarLoadMoreRow |
| `apps/desktop/src/app/chat/sidebar/order.test.ts` | ts | 21 | 758B |  |
| `apps/desktop/src/app/chat/sidebar/order.ts` | ts | 17 | 474B | symbols: export resolveManualSessionOrderIds |
| `apps/desktop/src/app/chat/sidebar/profile-switcher.tsx` | ts | 524 | 19K | symbols: export ProfileRail |
| `apps/desktop/src/app/chat/sidebar/session-actions-menu.tsx` | ts | 284 | 8K | symbols: export SessionActionsMenu, export SessionContextMenu |
| `apps/desktop/src/app/chat/sidebar/session-row.tsx` | ts | 281 | 10K | symbols: export SidebarSessionRow |
| `apps/desktop/src/app/chat/sidebar/virtual-session-list.tsx` | ts | 148 | 4K | symbols: export VirtualSessionList |
| `apps/desktop/src/app/chat/sidebar/workspace-groups.test.ts` | ts | 149 | 5K |  |
| `apps/desktop/src/app/chat/sidebar/workspace-groups.ts` | ts | 326 | 9K | symbols: export baseName, export workspaceGroupsFor, export uniqueCwds, export workspaceTreeFor |
| `apps/desktop/src/app/chat/thread-loading.test.ts` | ts | 34 | 1K |  |
| `apps/desktop/src/app/chat/thread-loading.ts` | ts | 31 | 744B | symbols: export lastVisibleMessageIsUser, export threadLoadingState |
| `apps/desktop/src/app/command-center/index.tsx` | ts | 654 | 23K | symbols: export CommandCenterView |
| `apps/desktop/src/app/command-palette/index.tsx` | ts | 672 | 23K | symbols: export CommandPalette |
| `apps/desktop/src/app/command-palette/marketplace-theme-page.tsx` | ts | 157 | 5K | symbols: export MarketplaceThemePage |
| `apps/desktop/src/app/cron/index.tsx` | ts | 942 | 30K | symbols: export CronView |
| `apps/desktop/src/app/cron/job-state.ts` | ts | 29 | 1K | symbols: export STATE_DOT, export jobState, export jobTitle |
| `apps/desktop/src/app/desktop-controller.tsx` | ts | 1210 | 42K | symbols: export DesktopController |
| `apps/desktop/src/app/floating-hud.ts` | ts | 22 | 2K | Shared chrome for the top-center floating HUDs (command palette + session switcher). They pin just under the title bar, centered, and lean on a crisp  |
| `apps/desktop/src/app/gateway/hooks/use-gateway-boot.test.tsx` | ts | 265 | 9K |  |
| `apps/desktop/src/app/gateway/hooks/use-gateway-boot.ts` | ts | 415 | 14K | symbols: export useGatewayBoot |
| `apps/desktop/src/app/gateway/hooks/use-gateway-request.ts` | ts | 138 | 4K | symbols: export useGatewayRequest |
| `apps/desktop/src/app/hooks/use-keybinds.ts` | ts | 270 | 8K | symbols: export useKeybinds |
| `apps/desktop/src/app/hooks/use-refresh-hotkey.ts` | ts | 45 | 1K | symbols: export useRefreshHotkey |
| `apps/desktop/src/app/hooks/use-route-enum-param.ts` | ts | 38 | 1K | symbols: export useRouteEnumParam |
| `apps/desktop/src/app/index.tsx` | ts | 1 | 68B |  |
| `apps/desktop/src/app/layout-constants.ts` | ts | 19 | 1K | Responsive horizontal gutter for primary content bodies (settings right side, skills, artifacts, command center / sessions). Ratio-based so it scales  |
| `apps/desktop/src/app/messaging/index.tsx` | ts | 648 | 22K | symbols: export MessagingView |
| `apps/desktop/src/app/messaging/platform-icon.tsx` | ts | 95 | 3K | symbols: export PlatformAvatar |
| `apps/desktop/src/app/model-picker-overlay.tsx` | ts | 42 | 1K | symbols: export ModelPickerOverlay |
| `apps/desktop/src/app/model-visibility-overlay.tsx` | ts | 31 | 929B | symbols: export ModelVisibilityOverlay |
| `apps/desktop/src/app/overlays/overlay-chrome.tsx` | ts | 66 | 2K | symbols: export overlayCardClass, export OverlayCard, export OverlayActionButton, export OverlayIconButton |
| `apps/desktop/src/app/overlays/overlay-search-input.tsx` | ts | 33 | 765B | symbols: export OverlaySearchInput |
| `apps/desktop/src/app/overlays/overlay-split-layout.tsx` | ts | 130 | 4K | symbols: export OverlaySplitLayout, export OverlaySidebar, export OverlayMain, export OverlayNewButton |
| `apps/desktop/src/app/overlays/overlay-view.tsx` | ts | 91 | 3K | symbols: export OverlayView |
| `apps/desktop/src/app/page-search-shell.tsx` | ts | 75 | 3K | symbols: export PageSearchShell |
| `apps/desktop/src/app/profiles/create-profile-dialog.tsx` | ts | 165 | 6K | symbols: export isValidProfileName, export CreateProfileDialog |
| `apps/desktop/src/app/profiles/delete-profile-dialog.tsx` | ts | 65 | 2K | symbols: export DeleteProfileDialog |
| `apps/desktop/src/app/profiles/index.tsx` | ts | 682 | 21K | symbols: export ProfilesView |
| `apps/desktop/src/app/profiles/rename-profile-dialog.tsx` | ts | 125 | 4K | symbols: export RenameProfileDialog |
| `apps/desktop/src/app/right-sidebar/files/dnd-manager.ts` | ts | 27 | 1K | symbols: export getFileTreeDndManager |
| `apps/desktop/src/app/right-sidebar/files/ipc.test.ts` | ts | 100 | 3K | <reference types="node" /> |
| `apps/desktop/src/app/right-sidebar/files/ipc.ts` | ts | 155 | 4K | symbols: export readProjectDir, export clearProjectDirCache |
| `apps/desktop/src/app/right-sidebar/files/remote-picker.tsx` | ts | 177 | 6K | symbols: export RemoteFolderPicker |
| `apps/desktop/src/app/right-sidebar/files/tree.tsx` | ts | 229 | 6K | symbols: export ProjectTree |
| `apps/desktop/src/app/right-sidebar/files/use-project-tree.test.ts` | ts | 262 | 10K |  |
| `apps/desktop/src/app/right-sidebar/files/use-project-tree.ts` | ts | 392 | 11K | symbols: export resetProjectTreeState, export useProjectTree |
| `apps/desktop/src/app/right-sidebar/index.test.tsx` | ts | 75 | 2K |  |
| `apps/desktop/src/app/right-sidebar/index.tsx` | ts | 341 | 10K | symbols: export RightSidebarPane, export RightSidebarSectionHeader |
| `apps/desktop/src/app/right-sidebar/store.ts` | ts | 30 | 1K | symbols: export $terminalTakeover, export setTerminalTakeover, export $terminalInjection, export runInTerminal |
| `apps/desktop/src/app/right-sidebar/terminal/buffer.ts` | ts | 65 | 2K | symbols: export setActiveTerminalReader, export readActiveTerminal, export makeTerminalReader |
| `apps/desktop/src/app/right-sidebar/terminal/index.tsx` | ts | 88 | 3K | symbols: export TerminalTab |
| `apps/desktop/src/app/right-sidebar/terminal/persistent.tsx` | ts | 122 | 3K | symbols: export TerminalSlot, export PersistentTerminal |
| `apps/desktop/src/app/right-sidebar/terminal/selection.ts` | ts | 136 | 4K | symbols: export terminalTheme, export resolveSurfaceColor, export isMacPlatform, export isAddSelectionShortcut |
| `apps/desktop/src/app/right-sidebar/terminal/use-terminal-session.ts` | ts | 710 | 21K | symbols: export useTerminalSession |
| `apps/desktop/src/app/routes.ts` | ts | 88 | 3K | symbols: export SESSION_ROUTE_PREFIX, export NEW_CHAT_ROUTE, export SETTINGS_ROUTE, export COMMAND_CENTER_ROUTE |
| `apps/desktop/src/app/session-picker-overlay.tsx` | ts | 32 | 1016B | symbols: export SessionPickerOverlay |
| `apps/desktop/src/app/session-switcher.tsx` | ts | 107 | 3K | symbols: export SessionSwitcher |
| `apps/desktop/src/app/session/hooks/use-chiper-config.ts` | ts | 74 | 3K | symbols: export useChiperConfig |
| `apps/desktop/src/app/session/hooks/use-context-suggestions.ts` | ts | 58 | 2K | symbols: export useContextSuggestions |
| `apps/desktop/src/app/session/hooks/use-cwd-actions.ts` | ts | 109 | 3K | symbols: export useCwdActions |
| `apps/desktop/src/app/session/hooks/use-message-stream.ts` | ts | 1177 | 40K | symbols: export useMessageStream |
| `apps/desktop/src/app/session/hooks/use-model-controls.test.tsx` | ts | 198 | 5K |  |
| `apps/desktop/src/app/session/hooks/use-model-controls.ts` | ts | 124 | 4K | symbols: export useModelControls |
| `apps/desktop/src/app/session/hooks/use-preview-routing.test.tsx` | ts | 168 | 4K |  |
| `apps/desktop/src/app/session/hooks/use-preview-routing.ts` | ts | 223 | 6K | symbols: export usePreviewRouting |
| `apps/desktop/src/app/session/hooks/use-prompt-actions.test.tsx` | ts | 1061 | 38K |  |
| `apps/desktop/src/app/session/hooks/use-prompt-actions.ts` | ts | 1765 | 58K | symbols: export uploadComposerAttachment, export usePromptActions |
| `apps/desktop/src/app/session/hooks/use-route-resume.test.tsx` | ts | 475 | 19K |  |
| `apps/desktop/src/app/session/hooks/use-route-resume.ts` | ts | 286 | 12K | symbols: export useRouteResume |
| `apps/desktop/src/app/session/hooks/use-session-actions.test.tsx` | ts | 259 | 9K |  |
| `apps/desktop/src/app/session/hooks/use-session-actions.ts` | ts | 1099 | 38K | symbols: export useSessionActions |
| `apps/desktop/src/app/session/hooks/use-session-state-cache.test.tsx` | ts | 327 | 10K |  |
| `apps/desktop/src/app/session/hooks/use-session-state-cache.ts` | ts | 288 | 10K | symbols: export useSessionStateCache |
| `apps/desktop/src/app/settings/about-settings.tsx` | ts | 176 | 6K | symbols: export AboutSettings |
| `apps/desktop/src/app/settings/appearance-settings.tsx` | ts | 306 | 11K | symbols: export AppearanceSettings |
| `apps/desktop/src/app/settings/config-settings.tsx` | ts | 384 | 11K | symbols: export ConfigSettings |
| `apps/desktop/src/app/settings/constants.ts` | ts | 646 | 18K | symbols: export EMPTY_SELECT_VALUE, export CONTROL_TEXT, export PROVIDER_GROUPS, export BUILTIN_PERSONALITIES |
| `apps/desktop/src/app/settings/credential-key-ui.tsx` | ts | 373 | 12K | symbols: export CREDENTIAL_CONTROL_CLASS, export isKeyVar, export friendlyFieldLabel, export credentialPlaceholder |
| `apps/desktop/src/app/settings/env-credentials.tsx` | ts | 198 | 6K | symbols: export filterEnv, export SettingsCategoryHeading, export useEnvCredentials |
| `apps/desktop/src/app/settings/env-var-actions-menu.tsx` | ts | 136 | 4K | symbols: export EnvVarActionsMenu, export EnvVarActionsTrigger |
| `apps/desktop/src/app/settings/field-copy.ts` | ts | 56 | 2K | symbols: export schemaKeyToFieldCopyKey, export fieldCopyForSchemaKey, export defineFieldCopy |
| `apps/desktop/src/app/settings/gateway-settings.tsx` | ts | 620 | 20K | symbols: export GatewaySettings |
| `apps/desktop/src/app/settings/helpers.test.ts` | ts | 172 | 7K |  |
| `apps/desktop/src/app/settings/helpers.ts` | ts | 151 | 4K | symbols: export asText, export includesQuery, export prettyName, export stripToolsetLabel |
| `apps/desktop/src/app/settings/index.tsx` | ts | 247 | 9K | symbols: export SettingsView |
| `apps/desktop/src/app/settings/keys-settings.tsx` | ts | 96 | 3K | symbols: export KEYS_VIEWS, export KeysSettings |
| `apps/desktop/src/app/settings/mcp-settings.tsx` | ts | 271 | 8K | symbols: export McpSettings |
| `apps/desktop/src/app/settings/model-settings.test.tsx` | ts | 194 | 8K |  |
| `apps/desktop/src/app/settings/model-settings.tsx` | ts | 663 | 25K | symbols: export ModelSettings |
| `apps/desktop/src/app/settings/notifications-settings.tsx` | ts | 150 | 5K | symbols: export NotificationsSettings |
| `apps/desktop/src/app/settings/primitives.tsx` | ts | 115 | 3K | symbols: export SettingsContent, export Pill, export SectionHeading, export NavLink |
| `apps/desktop/src/app/settings/providers-settings.test.tsx` | ts | 100 | 3K |  |
| `apps/desktop/src/app/settings/providers-settings.tsx` | ts | 424 | 15K | symbols: export PROVIDER_VIEWS, export ProvidersSettings |
| `apps/desktop/src/app/settings/sessions-settings.tsx` | ts | 280 | 9K | symbols: export SessionsSettings |
| `apps/desktop/src/app/settings/toolset-config-panel.test.tsx` | ts | 289 | 10K |  |
| `apps/desktop/src/app/settings/toolset-config-panel.tsx` | ts | 449 | 14K | symbols: export ToolsetConfigPanel |
| `apps/desktop/src/app/settings/types.ts` | ts | 50 | 1K |  |
| `apps/desktop/src/app/settings/uninstall-section.tsx` | ts | 185 | 7K | symbols: export UninstallSection |
| `apps/desktop/src/app/settings/use-deep-link-highlight.ts` | ts | 60 | 2K | symbols: export useDeepLinkHighlight |
| `apps/desktop/src/app/shell/app-shell.tsx` | ts | 207 | 10K | symbols: export AppShell |
| `apps/desktop/src/app/shell/gateway-menu-panel.tsx` | ts | 150 | 5K | symbols: export GatewayMenuPanel |
| `apps/desktop/src/app/shell/hooks/use-overlay-routing.ts` | ts | 71 | 2K | symbols: export useOverlayRouting |
| `apps/desktop/src/app/shell/hooks/use-status-snapshot.ts` | ts | 57 | 2K | symbols: export useStatusSnapshot |
| `apps/desktop/src/app/shell/hooks/use-statusbar-items.tsx` | ts | 445 | 14K | symbols: export useStatusbarItems |
| `apps/desktop/src/app/shell/keybind-panel.tsx` | ts | 215 | 8K | symbols: export KeybindPanel |
| `apps/desktop/src/app/shell/model-edit-submenu.test.tsx` | ts | 84 | 3K |  |
| `apps/desktop/src/app/shell/model-edit-submenu.tsx` | ts | 244 | 8K | symbols: export resolveFastControl, export ModelEditSubmenu |
| `apps/desktop/src/app/shell/model-menu-panel.tsx` | ts | 346 | 13K | symbols: export ModelMenuCloseContext, export ModelMenuPanel |
| `apps/desktop/src/app/shell/sidebar-label.tsx` | ts | 22 | 705B | symbols: export SidebarPanelLabel |
| `apps/desktop/src/app/shell/statusbar-controls.tsx` | ts | 189 | 6K | symbols: export StatusbarControls |
| `apps/desktop/src/app/shell/titlebar-controls.tsx` | ts | 244 | 8K | symbols: export TitlebarControls |
| `apps/desktop/src/app/shell/titlebar.test.ts` | ts | 26 | 959B |  |
| `apps/desktop/src/app/shell/titlebar.ts` | ts | 48 | 2K | symbols: export TITLEBAR_HEIGHT, export MACOS_TRAFFIC_LIGHTS_HEIGHT, export TITLEBAR_ICON_SIZE, export TITLEBAR_CONTROL_OFFSET_X |
| `apps/desktop/src/app/shell/use-group-registry.ts` | ts | 39 | 955B | symbols: export useGroupRegistry |
| `apps/desktop/src/app/skills/index.test.tsx` | ts | 103 | 3K |  |
| `apps/desktop/src/app/skills/index.tsx` | ts | 371 | 14K | symbols: export SkillsView |
| `apps/desktop/src/app/types.ts` | ts | 153 | 4K |  |
| `apps/desktop/src/app/updates-overlay.tsx` | ts | 398 | 12K | symbols: export UpdatesOverlay |
| `apps/desktop/src/chiper.test.ts` | ts | 60 | 2K |  |
| `apps/desktop/src/chiper.ts` | ts | 752 | 23K | symbols: export ChiperGateway, export setApiRequestProfile, export listSessions, export listAllProfileSessions |
| `apps/desktop/src/components/Backdrop.tsx` | ts | 114 | 3K | symbols: export Backdrop |
| `apps/desktop/src/components/assistant-ui/ansi-text.tsx` | ts | 34 | 990B | symbols: export AnsiText |
| `apps/desktop/src/components/assistant-ui/block-direction.test.tsx` | ts | 129 | 4K | Lists and blockquotes have chrome beside the text (markers, the quote border) whose side is driven by the box's CSS direction, which the unicode-bidi: |
| `apps/desktop/src/components/assistant-ui/clarify-tool.tsx` | ts | 308 | 10K | symbols: export ClarifyTool |
| `apps/desktop/src/components/assistant-ui/directive-text.test.ts` | ts | 39 | 1K |  |
| `apps/desktop/src/components/assistant-ui/directive-text.tsx` | ts | 453 | 14K | symbols: export directiveIconSvg, export directiveIconElement, export SLASH_CHIP_BASE_CLASS, export slashChipClass |
| `apps/desktop/src/components/assistant-ui/markdown-text.test.ts` | ts | 213 | 8K |  |
| `apps/desktop/src/components/assistant-ui/markdown-text.tsx` | ts | 640 | 23K | symbols: export MarkdownTextContent, export MarkdownText |
| `apps/desktop/src/components/assistant-ui/message-render-boundary.test.tsx` | ts | 80 | 2K |  |
| `apps/desktop/src/components/assistant-ui/message-render-boundary.tsx` | ts | 48 | 2K | symbols: export MessageRenderBoundary |
| `apps/desktop/src/components/assistant-ui/streaming.test.tsx` | ts | 552 | 16K |  |
| `apps/desktop/src/components/assistant-ui/thread-list.tsx` | ts | 337 | 12K | symbols: export ThreadMessageList |
| `apps/desktop/src/components/assistant-ui/thread.tsx` | ts | 1798 | 62K | symbols: export Thread |
| `apps/desktop/src/components/assistant-ui/tool-approval-group.test.tsx` | ts | 299 | 9K |  |
| `apps/desktop/src/components/assistant-ui/tool-approval.test.tsx` | ts | 133 | 5K |  |
| `apps/desktop/src/components/assistant-ui/tool-approval.tsx` | ts | 239 | 9K | symbols: export APPROVAL_TOOLS, export PendingToolApproval |
| `apps/desktop/src/components/assistant-ui/tool-fallback-model.test.ts` | ts | 66 | 3K |  |
| `apps/desktop/src/components/assistant-ui/tool-fallback-model.ts` | ts | 1368 | 39K | symbols: export selectMessageRunning, export compactPreview, export isPreviewableTarget, export toolPartDisclosureId |
| `apps/desktop/src/components/assistant-ui/tool-fallback.tsx` | ts | 509 | 21K | symbols: export ToolGroupSlot, export ToolFallback |
| `apps/desktop/src/components/assistant-ui/tooltip-icon-button.tsx` | ts | 33 | 893B | symbols: export TooltipIconButton |
| `apps/desktop/src/components/assistant-ui/user-message-edit.test.tsx` | ts | 141 | 4K |  |
| `apps/desktop/src/components/assistant-ui/user-message-text.tsx` | ts | 152 | 4K | symbols: export UserMessageText |
| `apps/desktop/src/components/boot-failure-overlay.tsx` | ts | 246 | 9K | symbols: export BootFailureOverlay |
| `apps/desktop/src/components/boot-failure-reauth.test.ts` | ts | 100 | 3K |  |
| `apps/desktop/src/components/boot-failure-reauth.ts` | ts | 81 | 3K | symbols: export isRemoteReauthFailure, export deriveProviderShape, export signInLabel |
| `apps/desktop/src/components/brand-mark.tsx` | ts | 19 | 667B | symbols: export BrandMark |
| `apps/desktop/src/components/chat/activity-timer-text.tsx` | ts | 24 | 703B | symbols: export ActivityTimerText |
| `apps/desktop/src/components/chat/activity-timer.test.tsx` | ts | 43 | 1K |  |
| `apps/desktop/src/components/chat/activity-timer.ts` | ts | 64 | 2K | symbols: export formatElapsed, export useElapsedSeconds, export __resetElapsedTimerRegistryForTests |
| `apps/desktop/src/components/chat/code-card.tsx` | ts | 78 | 2K |  |
| `apps/desktop/src/components/chat/compact-markdown.tsx` | ts | 113 | 4K | symbols: export CompactMarkdown |
| `apps/desktop/src/components/chat/composer-dock.ts` | ts | 31 | 2K | symbols: export composerFill, export composerSurfaceGlass, export composerDockCard, export composerFusedDockCard |
| `apps/desktop/src/components/chat/diff-lines.tsx` | ts | 54 | 2K | symbols: export DiffLines |
| `apps/desktop/src/components/chat/disclosure-row.tsx` | ts | 75 | 3K | symbols: export DisclosureRow |
| `apps/desktop/src/components/chat/expandable-block.tsx` | ts | 52 | 2K | symbols: export ExpandableBlock |
| `apps/desktop/src/components/chat/generated-image-result.tsx` | ts | 174 | 6K | symbols: export GeneratedImage |
| `apps/desktop/src/components/chat/image-generation-placeholder.tsx` | ts | 309 | 10K | symbols: export DiffusionCanvas |
| `apps/desktop/src/components/chat/intro-copy.jsonl` | other | 0 | 12K |  |
| `apps/desktop/src/components/chat/intro.tsx` | ts | 182 | 5K | symbols: export Intro |
| `apps/desktop/src/components/chat/preview-attachment.tsx` | ts | 125 | 4K | symbols: export PreviewAttachment |
| `apps/desktop/src/components/chat/shiki-highlighter.test.ts` | ts | 37 | 1K |  |
| `apps/desktop/src/components/chat/shiki-highlighter.tsx` | ts | 179 | 5K | symbols: export exceedsHighlightBudget, export chunkByLines, export SyntaxHighlighter |
| `apps/desktop/src/components/chat/status-row.tsx` | ts | 70 | 2K | symbols: export StatusRow |
| `apps/desktop/src/components/chat/status-section.tsx` | ts | 42 | 2K | symbols: export StatusSection |
| `apps/desktop/src/components/chat/terminal-output.tsx` | ts | 50 | 1K | symbols: export TerminalOutput |
| `apps/desktop/src/components/chat/zoomable-image.tsx` | ts | 128 | 4K | symbols: export ZoomableImage, export ImageLightbox, export ImageActionButton |
| `apps/desktop/src/components/desktop-install-overlay.tsx` | ts | 595 | 20K | symbols: export DesktopInstallOverlay |
| `apps/desktop/src/components/desktop-onboarding-overlay.test.tsx` | ts | 102 | 3K |  |
| `apps/desktop/src/components/desktop-onboarding-overlay.tsx` | ts | 1321 | 45K | symbols: export providerTitle, export sortProviders, export DesktopOnboardingOverlay, export FEATURED_ID |
| `apps/desktop/src/components/error-boundary.tsx` | ts | 77 | 2K | symbols: export ErrorBoundary |
| `apps/desktop/src/components/gateway-connecting-overlay.test.tsx` | ts | 144 | 5K |  |
| `apps/desktop/src/components/gateway-connecting-overlay.tsx` | ts | 189 | 6K | symbols: export GatewayConnectingOverlay |
| `apps/desktop/src/components/haptics-provider.tsx` | ts | 43 | 1K | symbols: export HapticsProvider |
| `apps/desktop/src/components/language-switcher.test.tsx` | ts | 53 | 2K |  |
| `apps/desktop/src/components/language-switcher.tsx` | ts | 175 | 6K | symbols: export LanguageSwitcher |
| `apps/desktop/src/components/model-picker.tsx` | ts | 329 | 11K | symbols: export ModelPickerDialog |
| `apps/desktop/src/components/model-visibility-dialog.tsx` | ts | 166 | 6K | symbols: export ModelVisibilityDialog |
| `apps/desktop/src/components/notifications.tsx` | ts | 196 | 7K | symbols: export NotificationStack, export InlineNotice |
| `apps/desktop/src/components/page-loader.tsx` | ts | 34 | 746B | symbols: export PageLoader |
| `apps/desktop/src/components/pane-shell/context.ts` | ts | 14 | 309B | symbols: export PaneShellContext |
| `apps/desktop/src/components/pane-shell/index.ts` | ts | 4 | 270B |  |
| `apps/desktop/src/components/pane-shell/pane-shell.test.tsx` | ts | 333 | 9K |  |
| `apps/desktop/src/components/pane-shell/pane-shell.tsx` | ts | 467 | 15K | symbols: export PANE_TOGGLE_REVEAL_EVENT, export PaneShell, export Pane, export PaneMain |
| `apps/desktop/src/components/prompt-overlays.tsx` | ts | 234 | 7K | symbols: export PromptOverlays |
| `apps/desktop/src/components/session-picker.tsx` | ts | 108 | 5K | symbols: export SessionPickerDialog |
| `apps/desktop/src/components/status-dot.tsx` | ts | 26 | 609B | symbols: export StatusDot |
| `apps/desktop/src/components/ui/action-status.tsx` | ts | 25 | 578B | symbols: export ActionStatus |
| `apps/desktop/src/components/ui/alert.tsx` | ts | 53 | 2K |  |
| `apps/desktop/src/components/ui/badge.tsx` | ts | 35 | 1K | symbols: export Badge |
| `apps/desktop/src/components/ui/button.tsx` | ts | 86 | 4K |  |
| `apps/desktop/src/components/ui/checkbox.tsx` | ts | 27 | 1K |  |
| `apps/desktop/src/components/ui/codicon.tsx` | ts | 20 | 518B | symbols: export Codicon |
| `apps/desktop/src/components/ui/command.tsx` | ts | 111 | 3K |  |
| `apps/desktop/src/components/ui/confirm-dialog.tsx` | ts | 109 | 3K | symbols: export ConfirmDialog |
| `apps/desktop/src/components/ui/context-menu.tsx` | ts | 141 | 6K |  |
| `apps/desktop/src/components/ui/control.ts` | ts | 25 | 1K | symbols: export controlVariants |
| `apps/desktop/src/components/ui/copy-button.test.tsx` | ts | 36 | 1K |  |
| `apps/desktop/src/components/ui/copy-button.tsx` | ts | 232 | 6K | symbols: export writeClipboardText, export CopyButton |
| `apps/desktop/src/components/ui/dialog.tsx` | ts | 152 | 5K |  |
| `apps/desktop/src/components/ui/disclosure-caret.tsx` | ts | 20 | 695B | symbols: export DisclosureCaret |
| `apps/desktop/src/components/ui/dropdown-menu.tsx` | ts | 291 | 12K | symbols: export dropdownMenuRow, export dropdownMenuSectionLabel |
| `apps/desktop/src/components/ui/error-state.tsx` | ts | 50 | 2K | symbols: export ErrorIcon, export ErrorState |
| `apps/desktop/src/components/ui/fade-text.tsx` | ts | 117 | 4K | symbols: export FadeText |
| `apps/desktop/src/components/ui/glyph-spinner.tsx` | ts | 63 | 2K | symbols: export GlyphSpinner |
| `apps/desktop/src/components/ui/input.tsx` | ts | 22 | 630B |  |
| `apps/desktop/src/components/ui/kbd.tsx` | ts | 108 | 3K |  |
| `apps/desktop/src/components/ui/loader.tsx` | ts | 558 | 15K | symbols: export LOADER_TYPES, export Loader |
| `apps/desktop/src/components/ui/log-view.tsx` | ts | 17 | 608B | symbols: export LogView |
| `apps/desktop/src/components/ui/pagination.tsx` | ts | 114 | 3K |  |
| `apps/desktop/src/components/ui/popover.tsx` | ts | 44 | 2K |  |
| `apps/desktop/src/components/ui/scroll-area.tsx` | ts | 43 | 1K |  |
| `apps/desktop/src/components/ui/search-field.tsx` | ts | 80 | 2K | symbols: export SearchField |
| `apps/desktop/src/components/ui/segmented-control.tsx` | ts | 51 | 2K | symbols: export SegmentedControl |
| `apps/desktop/src/components/ui/select.tsx` | ts | 92 | 3K |  |
| `apps/desktop/src/components/ui/separator.tsx` | ts | 26 | 680B |  |
| `apps/desktop/src/components/ui/sheet.tsx` | ts | 116 | 4K |  |
| `apps/desktop/src/components/ui/sidebar.tsx` | ts | 674 | 21K |  |
| `apps/desktop/src/components/ui/skeleton.tsx` | ts | 7 | 244B |  |
| `apps/desktop/src/components/ui/switch.tsx` | ts | 49 | 2K |  |
| `apps/desktop/src/components/ui/tabs.tsx` | ts | 36 | 1K |  |
| `apps/desktop/src/components/ui/text-tab.tsx` | ts | 43 | 1K |  |
| `apps/desktop/src/components/ui/textarea.tsx` | ts | 11 | 386B |  |
| `apps/desktop/src/components/ui/tool-icon.tsx` | ts | 65 | 6K | symbols: export ToolIcon |
| `apps/desktop/src/components/ui/tooltip.tsx` | ts | 69 | 2K |  |
| `apps/desktop/src/fonts/JetBrainsMono-Bold.woff2` | asset | 0 | 92K |  |
| `apps/desktop/src/fonts/JetBrainsMono-Italic.woff2` | asset | 0 | 94K |  |
| `apps/desktop/src/fonts/JetBrainsMono-Regular.woff2` | asset | 0 | 90K |  |
| `apps/desktop/src/global.d.ts` | ts | 495 | 17K |  |
| `apps/desktop/src/hooks/use-image-download.ts` | ts | 85 | 2K | symbols: export imageFilename, export useImageDownload |
| `apps/desktop/src/hooks/use-media-query.ts` | ts | 24 | 674B | symbols: export matchesQuery, export useMediaQuery |
| `apps/desktop/src/hooks/use-mobile.ts` | ts | 3 | 138B | symbols: export useIsMobile |
| `apps/desktop/src/hooks/use-resize-observer.ts` | ts | 47 | 1K | symbols: export useResizeObserver |
| `apps/desktop/src/hooks/use-worktree-info.ts` | ts | 68 | 2K | symbols: export useWorktreeInfo |
| `apps/desktop/src/i18n/catalog.ts` | ts | 12 | 266B | symbols: export TRANSLATIONS |
| `apps/desktop/src/i18n/context.test.tsx` | ts | 232 | 8K |  |
| `apps/desktop/src/i18n/context.tsx` | ts | 183 | 5K | symbols: export getConfigDisplayLanguage, export withConfigDisplayLanguage, export I18nProvider, export useI18n |
| `apps/desktop/src/i18n/define-locale.ts` | ts | 41 | 1K | symbols: export defineLocale |
| `apps/desktop/src/i18n/en.ts` | ts | 1916 | 78K | symbols: export en |
| `apps/desktop/src/i18n/index.ts` | ts | 20 | 475B |  |
| `apps/desktop/src/i18n/ja.ts` | ts | 2048 | 104K | symbols: export ja |
| `apps/desktop/src/i18n/languages.test.ts` | ts | 43 | 2K |  |
| `apps/desktop/src/i18n/languages.ts` | ts | 86 | 2K | symbols: export DEFAULT_LOCALE, export LOCALE_OPTIONS, export LOCALE_META, export isLocale |
| `apps/desktop/src/i18n/runtime.test.ts` | ts | 75 | 3K |  |
| `apps/desktop/src/i18n/runtime.ts` | ts | 53 | 1K | symbols: export setRuntimeI18nLocale, export translateNow |
| `apps/desktop/src/i18n/types.ts` | ts | 1554 | 40K | Desktop i18n type contract. `Translations` is the single source of truth for every translatable string surface. Fully translated locale files may sati |
| `apps/desktop/src/i18n/zh-hant.ts` | ts | 1987 | 80K | symbols: export zhHant |
| `apps/desktop/src/i18n/zh.ts` | ts | 2094 | 86K | symbols: export zh |
| `apps/desktop/src/lib/ansi.test.ts` | ts | 123 | 4K |  |
| `apps/desktop/src/lib/ansi.ts` | ts | 186 | 5K | Minimal ANSI SGR parser for rendering terminal output inside chat tool cards. Only handles the SGR codes that show up in practice (color, bold, reset) |
| `apps/desktop/src/lib/chat-messages.test.ts` | ts | 787 | 23K |  |
| `apps/desktop/src/lib/chat-messages.ts` | ts | 917 | 26K | symbols: export textPart, export reasoningPart, export renderMediaTags, export assistantTextPart |
| `apps/desktop/src/lib/chat-runtime.test.ts` | ts | 54 | 2K |  |
| `apps/desktop/src/lib/chat-runtime.ts` | ts | 365 | 10K | symbols: export SLASH_COMMAND_RE, export BUILTIN_PERSONALITIES, export createClientSessionState, export sessionTitle |
| `apps/desktop/src/lib/clipboard.ts` | ts | 28 | 846B | Routes `navigator.clipboard.writeText` through Electron IPC, since the renderer's clipboard API throws "Write permission denied" whenever the document |
| `apps/desktop/src/lib/commit-changelog.test.ts` | ts | 114 | 4K |  |
| `apps/desktop/src/lib/commit-changelog.ts` | ts | 177 | 4K | symbols: export parseCommitHeader, export buildCommitChangelog |
| `apps/desktop/src/lib/completion-sound.ts` | ts | 519 | 15K | Completion sound bank for agent turn-end cues. Fourteen curated presets for A/B in Settings → Appearance. Default is variant 1. |
| `apps/desktop/src/lib/desktop-fs.test.ts` | ts | 116 | 5K |  |
| `apps/desktop/src/lib/desktop-fs.ts` | ts | 113 | 3K | symbols: export setDesktopFsRemotePicker, export desktopFsCacheKey, export isDesktopFsRemoteMode, export readDesktopDir |
| `apps/desktop/src/lib/desktop-slash-commands.test.ts` | ts | 191 | 8K |  |
| `apps/desktop/src/lib/desktop-slash-commands.ts` | ts | 387 | 15K | symbols: export canonicalDesktopSlashCommand, export resolveDesktopCommand, export isDesktopSlashExtensionCommand, export isDesktopSlashCommand |
| `apps/desktop/src/lib/embedded-images.test.ts` | ts | 35 | 1K |  |
| `apps/desktop/src/lib/embedded-images.ts` | ts | 60 | 1K | symbols: export DATA_IMAGE_URL_RE, export dataUrlToBlob, export extractEmbeddedImages, export embeddedImageUrls |
| `apps/desktop/src/lib/external-link.test.tsx` | ts | 195 | 7K |  |
| `apps/desktop/src/lib/external-link.tsx` | ts | 310 | 8K | symbols: export normalizeExternalUrl, export shortHostLabel, export hostPathLabel, export urlSlugTitleLabel |
| `apps/desktop/src/lib/gateway-events.test.ts` | ts | 27 | 1K |  |
| `apps/desktop/src/lib/gateway-events.ts` | ts | 58 | 2K | symbols: export gatewayEventRequiresSessionId, export gatewayEventCompletedFileDiff, export buildGatewayLogItems |
| `apps/desktop/src/lib/gateway-ws-url.test.ts` | ts | 78 | 4K |  |
| `apps/desktop/src/lib/gateway-ws-url.ts` | ts | 91 | 3K | symbols: export GatewayReauthRequiredError, export isGatewayReauthRequired, export resolveGatewayWsUrl |
| `apps/desktop/src/lib/generated-images.test.ts` | ts | 97 | 3K |  |
| `apps/desktop/src/lib/generated-images.ts` | ts | 116 | 4K | symbols: export generatedImageFromResult, export generatedImageEchoSources, export stripGeneratedImageEchoes, export dedupeGeneratedImageEchoesInParts |
| `apps/desktop/src/lib/haptics.ts` | ts | 129 | 3K | symbols: export registerHapticTrigger, export triggerHaptic |
| `apps/desktop/src/lib/icons.ts` | ts | 205 | 4K |  |
| `apps/desktop/src/lib/incremental-external-store-runtime.ts` | ts | 188 | 5K | symbols: export useIncrementalExternalStoreRuntime |
| `apps/desktop/src/lib/katex-memo.ts` | ts | 260 | 9K | symbols: export createMemoizedMathPlugin |
| `apps/desktop/src/lib/keybinds/actions.ts` | ts | 137 | 7K | The single source of truth for rebindable desktop hotkeys. Each entry is pure metadata: an id, a category, and the default combo(s). Handlers are wire |
| `apps/desktop/src/lib/keybinds/combo.test.ts` | ts | 86 | 3K |  |
| `apps/desktop/src/lib/keybinds/combo.ts` | ts | 195 | 5K | Keybind combo normalization + display. A combo is a canonical lowercase string like "mod+k", "mod+shift+]", "shift+x", or "r". `mod` is Cmd on macOS / |
| `apps/desktop/src/lib/local-preview.ts` | ts | 147 | 4K | symbols: export localPreviewTarget, export normalizeOrLocalPreviewTarget |
| `apps/desktop/src/lib/markdown-code.test.ts` | ts | 23 | 696B |  |
| `apps/desktop/src/lib/markdown-code.ts` | ts | 195 | 5K | symbols: export sanitizeLanguageTag, export codiconForLanguage, export isLikelyProseFence, export isLikelyProseCodeBlock |
| `apps/desktop/src/lib/markdown-preprocess.ts` | ts | 392 | 14K | symbols: export preprocessMarkdown |
| `apps/desktop/src/lib/media.remote.test.ts` | ts | 90 | 3K |  |
| `apps/desktop/src/lib/media.ts` | ts | 136 | 4K | symbols: export mediaKind, export mediaMime, export mediaName, export mediaMarkdownHref |
| `apps/desktop/src/lib/model-status-label.test.ts` | ts | 59 | 2K |  |
| `apps/desktop/src/lib/model-status-label.ts` | ts | 122 | 4K | symbols: export reasoningEffortLabel, export currentPickerSelection, export modelBaseId, export modelDisplayParts |
| `apps/desktop/src/lib/mutable-ref.ts` | ts | 6 | 230B | symbols: export setMutableRef |
| `apps/desktop/src/lib/preview-targets.test.ts` | ts | 27 | 1K |  |
| `apps/desktop/src/lib/preview-targets.ts` | ts | 63 | 2K | symbols: export stripPreviewTargets, export extractPreviewTargets, export previewMarkdownHref, export previewTargetFromMarkdownHref |
| `apps/desktop/src/lib/profile-color.ts` | ts | 58 | 2K | Deterministic per-profile color so a profile is glanceable across the app (the sidebar profile rail). The default/root profile has no color — named pr |
| `apps/desktop/src/lib/provider-setup-errors.test.ts` | ts | 26 | 1K |  |
| `apps/desktop/src/lib/provider-setup-errors.ts` | ts | 12 | 386B | symbols: export isProviderSetupErrorMessage |
| `apps/desktop/src/lib/query-client.ts` | ts | 13 | 433B | symbols: export queryClient |
| `apps/desktop/src/lib/remend-tail.test.ts` | ts | 105 | 3K |  |
| `apps/desktop/src/lib/remend-tail.ts` | ts | 108 | 3K | symbols: export findRemendWindowStart, export tailBoundedRemend |
| `apps/desktop/src/lib/runtime-readiness.test.ts` | ts | 65 | 2K |  |
| `apps/desktop/src/lib/runtime-readiness.ts` | ts | 147 | 4K | symbols: export fetchRuntimeReadinessSignals, export interpretRuntimeReadiness, export evaluateRuntimeReadiness |
| `apps/desktop/src/lib/session-export.ts` | ts | 59 | 2K | symbols: export exportSession |
| `apps/desktop/src/lib/session-search.test.ts` | ts | 66 | 2K |  |
| `apps/desktop/src/lib/session-search.ts` | ts | 21 | 572B | symbols: export sessionMatchesSearch |
| `apps/desktop/src/lib/session-source.ts` | ts | 126 | 3K | symbols: export LOCAL_SESSION_SOURCE_IDS, export MESSAGING_SESSION_SOURCE_IDS, export isMessagingSource, export normalizeSessionSource |
| `apps/desktop/src/lib/speech-text.ts` | ts | 35 | 1K | symbols: export sanitizeTextForSpeech |
| `apps/desktop/src/lib/statusbar.ts` | ts | 91 | 2K | symbols: export formatK, export formatDuration, export compactPath, export contextBar |
| `apps/desktop/src/lib/storage.test.ts` | ts | 25 | 767B |  |
| `apps/desktop/src/lib/storage.ts` | ts | 111 | 3K | symbols: export storedBoolean, export persistBoolean, export storedString, export persistString |
| `apps/desktop/src/lib/todos.test.ts` | ts | 80 | 3K |  |
| `apps/desktop/src/lib/todos.ts` | ts | 88 | 2K | symbols: export parseTodos, export todosFromMessageContent, export latestSessionTodos |
| `apps/desktop/src/lib/tool-result-summary.test.ts` | ts | 106 | 3K |  |
| `apps/desktop/src/lib/tool-result-summary.ts` | ts | 467 | 10K | Heuristic JSON → human summary for tool results. Default view; technical mode still gets the raw JSON section. |
| `apps/desktop/src/lib/update-copy.test.ts` | ts | 38 | 2K |  |
| `apps/desktop/src/lib/update-copy.ts` | ts | 44 | 1K | symbols: export resolveUpdateCopy |
| `apps/desktop/src/lib/use-enter-animation.ts` | ts | 100 | 3K | symbols: export useEnterAnimation |
| `apps/desktop/src/lib/utils.ts` | ts | 6 | 166B | symbols: export cn |
| `apps/desktop/src/lib/voice-playback.ts` | ts | 128 | 3K | symbols: export stopVoicePlayback, export playSpeechText, export isVoicePlaybackActive |
| `apps/desktop/src/lib/yolo-session.ts` | ts | 50 | 1K | symbols: export setSessionYolo, export setGlobalYolo |
| `apps/desktop/src/main.tsx` | ts | 45 | 2K |  |
| `apps/desktop/src/store/activity.ts` | ts | 100 | 3K | symbols: export $desktopActionTasks, export upsertDesktopActionTask, export buildRailTasks |
| `apps/desktop/src/store/boot.ts` | ts | 91 | 2K | symbols: export $desktopBoot, export applyDesktopBootProgress, export setDesktopBootStep, export completeDesktopBoot |
| `apps/desktop/src/store/clarify.test.ts` | ts | 81 | 2K |  |
| `apps/desktop/src/store/clarify.ts` | ts | 69 | 2K | symbols: export $clarifyRequests, export $clarifyRequest, export setClarifyRequest, export clearClarifyRequest |
| `apps/desktop/src/store/command-palette.ts` | ts | 20 | 518B | symbols: export $commandPaletteOpen, export openCommandPalette, export closeCommandPalette, export setCommandPaletteOpen |
| `apps/desktop/src/store/compaction.test.ts` | ts | 53 | 2K |  |
| `apps/desktop/src/store/compaction.ts` | ts | 38 | 1006B | symbols: export $compactingSessions, export $compactionActive, export setSessionCompacting |
| `apps/desktop/src/store/completion-sound.ts` | ts | 32 | 1K | symbols: export DEFAULT_COMPLETION_SOUND_VARIANT_ID, export resolveCompletionSoundVariantId, export $completionSoundVariantId, export setCompletionSou |
| `apps/desktop/src/store/composer-input-history.test.ts` | ts | 147 | 5K |  |
| `apps/desktop/src/store/composer-input-history.ts` | ts | 158 | 4K | symbols: export deriveUserHistory, export browseBackward, export browseForward, export resetBrowseState |
| `apps/desktop/src/store/composer-queue.test.ts` | ts | 170 | 6K |  |
| `apps/desktop/src/store/composer-queue.ts` | ts | 266 | 6K | symbols: export $queuedPromptsBySession, export getQueuedPrompts, export enqueueQueuedPrompt, export dequeueQueuedPrompt |
| `apps/desktop/src/store/composer-status.test.ts` | ts | 99 | 3K |  |
| `apps/desktop/src/store/composer-status.ts` | ts | 277 | 8K | symbols: export $backgroundStatusBySession, export $statusItemsBySession, export groupStatusItems, export reconcileBackgroundProcesses |
| `apps/desktop/src/store/composer.test.ts` | ts | 106 | 4K |  |
| `apps/desktop/src/store/composer.ts` | ts | 300 | 8K | symbols: export $composerDraft, export $composerAttachments, export $composerTerminalSelections, export SESSION_DRAFTS_STORAGE_KEY |
| `apps/desktop/src/store/cron.ts` | ts | 19 | 1K | symbols: export $cronJobs, export setCronJobs, export updateCronJobs, export $cronFocusJobId |
| `apps/desktop/src/store/gateway.ts` | ts | 290 | 9K | symbols: export $gateway, export configureGatewayRegistry, export setPrimaryGateway, export isActivePrimary |
| `apps/desktop/src/store/haptics.ts` | ts | 17 | 494B | symbols: export $hapticsMuted, export setHapticsMuted, export toggleHapticsMuted |
| `apps/desktop/src/store/keybinds.ts` | ts | 143 | 4K | symbols: export $bindings, export $comboIndex, export setBinding, export resetBinding |
| `apps/desktop/src/store/layout.ts` | ts | 238 | 9K | symbols: export SIDEBAR_DEFAULT_WIDTH, export SIDEBAR_MAX_WIDTH, export FILE_BROWSER_DEFAULT_WIDTH, export FILE_BROWSER_MIN_WIDTH |
| `apps/desktop/src/store/model-presets.test.ts` | ts | 51 | 2K |  |
| `apps/desktop/src/store/model-presets.ts` | ts | 86 | 3K | symbols: export modelPresetKey, export $modelPresets, export getModelPreset, export setModelPreset |
| `apps/desktop/src/store/model-visibility.test.ts` | ts | 99 | 4K |  |
| `apps/desktop/src/store/model-visibility.ts` | ts | 161 | 5K | symbols: export DEFAULT_VISIBLE_PER_PROVIDER, export modelVisibilityKey, export EMPTY_PROVIDER_SENTINEL, export emptyProviderSentinelKey |
| `apps/desktop/src/store/native-notifications.test.ts` | ts | 192 | 7K |  |
| `apps/desktop/src/store/native-notifications.ts` | ts | 203 | 6K | symbols: export NATIVE_NOTIFICATION_KINDS, export $nativeNotifyPrefs, export setNativeNotifyEnabled, export setNativeNotifyKind |
| `apps/desktop/src/store/notifications.ts` | ts | 165 | 5K | symbols: export $notifications, export notify, export notifyError, export dismissNotification |
| `apps/desktop/src/store/onboarding.test.ts` | ts | 415 | 12K |  |
| `apps/desktop/src/store/onboarding.ts` | ts | 905 | 31K | symbols: export DEFAULT_ONBOARDING_REASON, export DEFAULT_MANUAL_ONBOARDING_REASON, export $desktopOnboarding, export requestDesktopOnboarding |
| `apps/desktop/src/store/panes.test.ts` | ts | 146 | 4K |  |
| `apps/desktop/src/store/panes.ts` | ts | 145 | 4K | symbols: export $paneStates, export $paneOpen, export $paneState, export $paneWidthOverride |
| `apps/desktop/src/store/preview.test.ts` | ts | 135 | 5K |  |
| `apps/desktop/src/store/preview.ts` | ts | 475 | 13K | symbols: export $previewTarget, export $filePreviewTabs, export $filePreviewTarget, export $previewReloadRequest |
| `apps/desktop/src/store/profile.test.ts` | ts | 89 | 3K |  |
| `apps/desktop/src/store/profile.ts` | ts | 395 | 16K | symbols: export normalizeProfileKey, export $activeProfile, export $profiles, export setActiveProfile |
| `apps/desktop/src/store/prompts.test.ts` | ts | 127 | 4K |  |
| `apps/desktop/src/store/prompts.ts` | ts | 117 | 4K | symbols: export $approvalRequest, export setApprovalRequest, export clearApprovalRequest, export $sudoRequest |
| `apps/desktop/src/store/session-switcher.test.ts` | ts | 115 | 3K |  |
| `apps/desktop/src/store/session-switcher.ts` | ts | 128 | 3K | symbols: export SWITCHER_REVEAL_MS, export $switcherOpen, export $switcherSessions, export $switcherIndex |
| `apps/desktop/src/store/session-sync.ts` | ts | 25 | 1K | Cross-window session-list sync. Each desktop window is its own renderer process with its own gateway socket and session store, so a mutation in one (e |
| `apps/desktop/src/store/session.test.ts` | ts | 302 | 11K |  |
| `apps/desktop/src/store/session.ts` | ts | 476 | 21K | symbols: export getRememberedWorkspaceCwd, export getConfiguredDefaultProjectDir, export syncConfiguredDefaultProjectDir, export ensureDefaultWorkspac |
| `apps/desktop/src/store/subagents.test.ts` | ts | 111 | 4K |  |
| `apps/desktop/src/store/subagents.ts` | ts | 263 | 8K | symbols: export $subagentsBySession, export clearSessionSubagents, export pruneDelegateFallbackSubagents, export upsertSubagent |
| `apps/desktop/src/store/thread-scroll.ts` | ts | 64 | 2K | symbols: export $threadScrolledUp, export $threadJumpButtonVisible, export setThreadAtBottom, export resetThreadScroll |
| `apps/desktop/src/store/todos.test.ts` | ts | 47 | 1K |  |
| `apps/desktop/src/store/todos.ts` | ts | 64 | 2K | symbols: export $todosBySession, export todoListActive, export setSessionTodos, export clearSessionTodos |
| `apps/desktop/src/store/tool-diffs.ts` | ts | 23 | 513B | symbols: export recordToolDiff, export getToolDiff, export $toolInlineDiffs |
| `apps/desktop/src/store/tool-dismiss.ts` | ts | 45 | 2K | symbols: export $dismissedToolRows, export $toolRowDismissed, export dismissToolRow, export clearDismissedToolRows |
| `apps/desktop/src/store/tool-view.ts` | ts | 91 | 3K | symbols: export $toolViewMode, export $toolDisclosureStates, export setToolViewMode, export $toolDisclosureOpen |
| `apps/desktop/src/store/translucency.ts` | ts | 38 | 1K | symbols: export $translucency, export setTranslucency |
| `apps/desktop/src/store/updates.test.ts` | ts | 262 | 8K |  |
| `apps/desktop/src/store/updates.ts` | ts | 528 | 16K | symbols: export $desktopVersion, export $updateApply, export $updateChecking, export $updateOverlayOpen |
| `apps/desktop/src/store/voice-playback.ts` | ts | 24 | 613B | symbols: export $voicePlayback, export setVoicePlaybackState |
| `apps/desktop/src/store/windows.test.ts` | ts | 143 | 4K |  |
| `apps/desktop/src/store/windows.ts` | ts | 115 | 4K | symbols: export isSecondaryWindow, export isNewSessionWindow, export isWatchWindow, export canOpenSessionWindow |
| `apps/desktop/src/styles.css` | other | 1347 | 44K |  |
| `apps/desktop/src/themes/color.ts` | ts | 142 | 4K | symbols: export hexToRgb, export rgbToHex, export mix, export relativeLuminance |
| `apps/desktop/src/themes/context.tsx` | ts | 387 | 16K | symbols: export skinPref, export modePref, export getBaseColors, export ThemeProvider |
| `apps/desktop/src/themes/index.ts` | ts | 3 | 247B |  |
| `apps/desktop/src/themes/install.test.ts` | ts | 119 | 5K |  |
| `apps/desktop/src/themes/install.ts` | ts | 95 | 4K | symbols: export MARKETPLACE_ID_RE, export installVscodeThemeFromText, export buildThemeFromMarketplace, export installVscodeThemeFromMarketplace |
| `apps/desktop/src/themes/presets.test.ts` | ts | 33 | 1K |  |
| `apps/desktop/src/themes/presets.ts` | ts | 293 | 9K | symbols: export EMOJI_FALLBACK, export DEFAULT_TYPOGRAPHY, export nousTheme, export midnightTheme |
| `apps/desktop/src/themes/profile-theme.test.ts` | ts | 41 | 1K |  |
| `apps/desktop/src/themes/types.ts` | ts | 101 | 3K |  |
| `apps/desktop/src/themes/use-skin-command.ts` | ts | 60 | 2K | symbols: export useSkinCommand |
| `apps/desktop/src/themes/user-themes.test.ts` | ts | 63 | 2K |  |
| `apps/desktop/src/themes/user-themes.ts` | ts | 122 | 4K | symbols: export $userThemes, export installUserTheme, export removeUserTheme, export isUserTheme |
| `apps/desktop/src/themes/vscode.test.ts` | ts | 171 | 6K |  |
| `apps/desktop/src/themes/vscode.ts` | ts | 343 | 12K | symbols: export vscodeThemeSlug, export parseVscodeTheme, export convertVscodeColorTheme |
| `apps/desktop/src/types/chiper.ts` | ts | 684 | 17K |  |
| `apps/desktop/src/vite-env.d.ts` | ts | 1 | 38B | <reference types="vite/client" /> |
| `apps/desktop/tsconfig.json` | json | 25 | 643B |  |
| `apps/desktop/vite.config.ts` | ts | 56 | 2K |  |
| `apps/shared/package.json` | json | 16 | 279B |  |
| `apps/shared/src/index.ts` | ts | 10 | 227B |  |
| `apps/shared/src/json-rpc-gateway.ts` | ts | 336 | 9K | symbols: export JsonRpcGatewayClient |
| `apps/shared/tsconfig.json` | json | 15 | 359B |  |

### `chiper_cli/` — 197 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `chiper_cli/__init__.py` | python | 92 | 4K | Chiper CLI - Unified command-line interface for Chiper Agent. Provides subcommands for: - chiper chat - Interactive chat (same as ./chiper) - chiper g |
| `chiper_cli/_parser.py` | python | 420 | 15K | Top-level argparse construction for the chiper CLI. Lives in its own module so other modules (e.g. ``relaunch.py``) can introspect the parser to disco |
| `chiper_cli/_subprocess_compat.py` | python | 234 | 9K | Windows subprocess compatibility helpers. Chiper is developed on Linux / macOS and tested natively on Windows too. Several common subprocess patterns  |
| `chiper_cli/active_sessions.py` | python | 320 | 9K | Cross-process active chat session leases. The session database records persisted conversations. This module records currently open chat surfaces, incl |
| `chiper_cli/auth.py` | python | 8220 | 320K | Multi-provider authentication system for Chiper Agent. Supports OAuth device code flows (Chiper Portal, future: OpenAI Codex) and traditional API key  |
| `chiper_cli/auth_commands.py` | python | 802 | 31K | Credential-pool auth subcommands. |
| `chiper_cli/azure_detect.py` | python | 406 | 16K | Azure Foundry endpoint auto-detection. Inspect a Microsoft Foundry / Azure OpenAI endpoint to determine: - API transport (OpenAI-style ``chat_completi |
| `chiper_cli/backup.py` | python | 1119 | 40K | Backup and import commands for chiper CLI. `chiper backup` creates a zip archive of the entire ~/.chiper/ directory (excluding the chiper-agent repo a |
| `chiper_cli/banner.py` | python | 835 | 33K | Welcome banner, ASCII art, skills summary, and update check for the CLI. Pure display functions with no ChiperCLI state dependency. |
| `chiper_cli/blueprint_cmd.py` | python | 318 | 12K | Shared ``/blueprint`` command logic for CLI, TUI, and gateway. The conversational counterpart to the dashboard's Automation Blueprints form. Where a s |
| `chiper_cli/browser_connect.py` | python | 217 | 7K | Shared helpers for attaching Chiper to a local Chromium-family CDP port. |
| `chiper_cli/build_info.py` | python | 51 | 2K | Baked-in build metadata for Chiper Agent. Source installs report their git revision live via ``git rev-parse`` (see ``chiper_cli/dump.py`` and ``chipe |
| `chiper_cli/bundles.py` | python | 229 | 7K | Implementation of the ``chiper bundles`` CLI subcommand. Mirrors the structure of ``chiper_cli/skills_hub.py`` but for skill bundles. Bundles are tiny |
| `chiper_cli/callbacks.py` | python | 242 | 8K | Interactive prompt callbacks for terminal_tool integration. These bridge terminal_tool's interactive prompts (clarify, sudo, approval) into prompt_too |
| `chiper_cli/checkpoints.py` | python | 244 | 8K | `chiper checkpoints` CLI subcommand. Gives users direct visibility and control over the filesystem checkpoint store at ``~/.chiper/checkpoints/``. Act |
| `chiper_cli/claw.py` | python | 809 | 30K | chiper claw — OpenClaw migration commands. Usage: chiper claw migrate # Preview then migrate (always shows preview first) chiper claw migrate --dry-ru |
| `chiper_cli/cli_agent_setup_mixin.py` | python | 681 | 32K | Agent-construction and session-resume display methods for ``ChiperCLI``. Extracted from ``cli.py`` as part of the god-file decomposition campaign (``~ |
| `chiper_cli/cli_commands_mixin.py` | python | 2293 | 98K | Slash-command handlers for the interactive CLI (god-file decomposition Phase 4). This module hosts the ``_handle_*_command`` slash-command handlers li |
| `chiper_cli/cli_output.py` | python | 77 | 3K | Shared CLI output helpers for Chiper CLI modules. Extracts the identical ``print_info/success/warning/error`` and ``prompt()`` functions previously du |
| `chiper_cli/clipboard.py` | python | 494 | 17K | Clipboard image extraction for macOS, Windows, Linux, and WSL2. Provides a single function `save_clipboard_image(dest)` that checks the system clipboa |
| `chiper_cli/codex_models.py` | python | 206 | 8K | Codex model discovery from API, local cache, and config. |
| `chiper_cli/codex_runtime_plugin_migration.py` | python | 757 | 31K | Migrate Chiper' MCP server config and Codex's installed curated plugins to the format Codex expects in ~/.codex/config.toml. When the user enables the |
| `chiper_cli/codex_runtime_switch.py` | python | 266 | 10K | Shared logic for the /codex-runtime slash command. Toggles `model.openai_runtime` between "auto" (= chat_completions, Chiper' default) and "codex_app_ |
| `chiper_cli/colors.py` | python | 38 | 937B | Shared ANSI color utilities for Chiper CLI modules. |
| `chiper_cli/commands.py` | python | 1956 | 82K | Slash command definitions and autocomplete for the Chiper CLI. Central registry for all slash commands. Every consumer -- CLI help, gateway dispatch,  |
| `chiper_cli/completion.py` | python | 319 | 11K | Shell completion script generation for chiper CLI. Walks the live argparse parser tree to generate accurate, always-up-to-date completion scripts — no |
| `chiper_cli/config.py` | python | 6744 | 296K | Configuration management for Chiper Agent. Config files are stored in ~/.chiper/ for easy access: - ~/.chiper/config.yaml - All settings (model, tools |
| `chiper_cli/container_boot.py` | python | 460 | 19K | Container-boot reconciliation of per-profile gateway s6 services. Service directories under /run/service/ live on **tmpfs** and are wiped on every con |
| `chiper_cli/copilot_auth.py` | python | 392 | 13K | GitHub Copilot authentication utilities. Implements the OAuth device code flow used by the Copilot CLI and handles token validation/exchange for the C |
| `chiper_cli/cron.py` | python | 357 | 13K | Cron subcommand for chiper CLI. Handles standalone cron management commands like list, create, edit, pause/resume/run/remove, status, and tick. |
| `chiper_cli/curator.py` | python | 619 | 21K | CLI subcommand: `chiper curator <subcommand>`. Thin shell around agent/curator.py and tools/skill_usage.py. Renders a status table, triggers a run, pa |
| `chiper_cli/curses_ui.py` | python | 872 | 30K | Shared curses-based UI components for Chiper CLI. Used by `chiper tools` and `chiper skills` for interactive checklists. Provides a curses multi-selec |
| `chiper_cli/dashboard_auth/__init__.py` | python | 42 | 1K | Dashboard authentication provider framework. The dashboard auth gate engages only when the dashboard binds to a non-loopback host without ``--insecure |
| `chiper_cli/dashboard_auth/audit.py` | python | 87 | 3K | Audit log for dashboard-auth events. Profile-aware location: ``$CHIPER_HOME/logs/dashboard-auth.log``. Format: one JSON object per line. Token-like fi |
| `chiper_cli/dashboard_auth/base.py` | python | 220 | 8K | Abstract base + dataclasses + exceptions for dashboard auth providers. |
| `chiper_cli/dashboard_auth/cookies.py` | python | 247 | 10K | Cookie helpers for dashboard auth. Three cookies in play: - chiper_session_at: the OAuth access token (HttpOnly, lifetime = token TTL, ~15 min) - chip |
| `chiper_cli/dashboard_auth/login_page.py` | python | 534 | 17K | Server-rendered /login page. No React, no JavaScript dependency. Listed providers come from the registry; clicking a provider sends a GET to ``/auth/l |
| `chiper_cli/dashboard_auth/middleware.py` | python | 375 | 16K | Auth-gate middleware for the dashboard. Engaged when ``app.state.auth_required is True``. The gate's job: 1. Allow a small set of routes through unaut |
| `chiper_cli/dashboard_auth/prefix.py` | python | 201 | 8K | Helpers for X-Forwarded-Prefix support. Mission-control style deploys reverse-proxy the dashboard at a path prefix (e.g. ``mission-control.tilos.com/c |
| `chiper_cli/dashboard_auth/public_paths.py` | python | 49 | 2K | Shared allowlist of ``/api/*`` paths that bypass dashboard auth. Two middlewares enforce dashboard auth and previously kept independent copies of this |
| `chiper_cli/dashboard_auth/registry.py` | python | 58 | 2K | Module-level registry for DashboardAuthProvider instances. Plugins call ``register_provider`` via the plugin context hook at startup. The auth gate mi |
| `chiper_cli/dashboard_auth/routes.py` | python | 621 | 22K | HTTP routes for the dashboard-auth OAuth round trip. Mounted at root (no prefix) by ``web_server.py``. The router does not auto-gate; gating is perfor |
| `chiper_cli/dashboard_auth/ws_tickets.py` | python | 161 | 7K | WS-upgrade auth credentials for gated mode. Browsers cannot set ``Authorization`` on a WebSocket upgrade. In loopback mode the legacy ``?token=<_SESSI |
| `chiper_cli/dashboard_register.py` | python | 427 | 18K | ``chiper dashboard register`` — register a self-hosted dashboard OAuth client. Automates what a user otherwise does by hand: open the Chiper Portal `` |
| `chiper_cli/debug.py` | python | 829 | 29K | ``chiper debug`` debug tools for Chiper Agent. Currently supports: chiper debug share Upload debug report (system info + logs) to a paste service and  |
| `chiper_cli/default_soul.py` | python | 11 | 647B | Default SOUL.md template seeded into CHIPER_HOME on first run. |
| `chiper_cli/dep_ensure.py` | python | 159 | 5K | Lazy dependency bootstrapper for non-Python runtime deps. Detection and prompting live here in Python — not in install.sh — because: 1. shutil.which() |
| `chiper_cli/dingtalk_auth.py` | python | 293 | 10K | DingTalk Device Flow authorization. Implements the same 3-step registration flow as dingtalk-openclaw-connector: 1. POST /app/registration/init → get  |
| `chiper_cli/doctor.py` | python | 2339 | 102K | Doctor command for chiper CLI. Diagnoses issues with Chiper Agent setup. |
| `chiper_cli/dump.py` | python | 403 | 14K | Dump command for chiper CLI. Outputs a compact, plain-text summary of the user's Chiper setup that can be copy-pasted into Discord/GitHub/Telegram for |
| `chiper_cli/env_loader.py` | python | 344 | 13K | Helpers for loading Chiper .env files consistently across entrypoints. |
| `chiper_cli/env_manager.py` | python | 536 | 16K | ``chiper env`` command handler. Interactive .env file manager for Chiper Agent. Supports: show, list, get, set, unset, edit, sections, wizard, check. |
| `chiper_cli/fallback_cmd.py` | python | 354 | 13K | chiper fallback — manage the fallback provider chain. Fallback providers are tried in order when the primary model fails with rate-limit, overload, or |
| `chiper_cli/fallback_config.py` | python | 72 | 2K | Helpers for reading the effective fallback provider chain from config. |
| `chiper_cli/gateway.py` | python | 7154 | 272K | Gateway subcommand for chiper CLI. Handles: chiper gateway [run/start/stop/restart/status/install/uninstall/setup] |
| `chiper_cli/gateway_enroll.py` | python | 250 | 10K | ``chiper gateway enroll`` — enroll a self-hosted gateway with a relay connector. The connector⇄gateway channel is authenticated (the gateway may be cu |
| `chiper_cli/gateway_windows.py` | python | 1311 | 52K | Windows gateway service backend (Scheduled Task + Startup-folder fallback). This mirrors the contract exposed by ``launchd_install`` / ``launchd_start |
| `chiper_cli/goals.py` | python | 912 | 38K | Persistent session goals — the Ralph loop for Chiper. A goal is a free-form user objective that stays active across turns. After each turn completes,  |
| `chiper_cli/gui_uninstall.py` | python | 285 | 11K | Chiper Desktop (Chat GUI) uninstaller. The desktop GUI ships in two shapes and this module knows how to find and remove the artifacts of both, on Linu |
| `chiper_cli/hooks.py` | python | 385 | 14K | chiper hooks — inspect and manage shell-script hooks. Usage:: chiper hooks list chiper hooks test <event> [--for-tool X] [--payload-file F] chiper hoo |
| `chiper_cli/inventory.py` | python | 425 | 17K | Provider/model inventory context — shared substrate for the dashboard ``/api/model/options``, the TUI ``model.options``/``model.save_key`` JSON-RPC ha |
| `chiper_cli/kanban.py` | python | 2830 | 108K | CLI for the Chiper Kanban board — ``chiper kanban …`` subcommand. Exposes the full Kanban command surface documented in the design spec (``docs/chiper |
| `chiper_cli/kanban_db.py` | python | 7750 | 309K | SQLite-backed Kanban board for multi-profile, multi-project collaboration. In a fresh install the board lives at ``<root>/kanban.db`` where ``<root>`` |
| `chiper_cli/kanban_decompose.py` | python | 477 | 16K | Kanban decomposer — fan a triage task out into a graph of child tasks. Invoked by ``chiper kanban decompose [task_id / --all]`` and the auto-decompose |
| `chiper_cli/kanban_diagnostics.py` | python | 1107 | 41K | Kanban diagnostics — structured, actionable distress signals for tasks. A ``Diagnostic`` is a machine-readable description of something that's wrong w |
| `chiper_cli/kanban_specify.py` | python | 273 | 9K | Kanban triage specifier — flesh out a one-liner into a real spec. Used by ``chiper kanban specify [task_id / --all]``. Takes a task that lives in the  |
| `chiper_cli/kanban_swarm.py` | python | 279 | 9K | Kanban Swarm v1: thin swarm topology helpers on top of Kanban. This module intentionally does not introduce a second scheduler. It writes a small task |
| `chiper_cli/logs.py` | python | 394 | 13K | ``chiper logs`` — view and filter Chiper log files. Supports tailing, following, session filtering, level filtering, component filtering, and relative |
| `chiper_cli/main.py` | python | 0 | 515K |  |
| `chiper_cli/managed_uv.py` | python | 254 | 9K | Managed uv — one path, no guessing. Chiper owns its own uv binary at ``$CHIPER_HOME/bin/uv`` (or ``uv.exe`` on Windows). Every code path that needs uv |
| `chiper_cli/mcp_catalog.py` | python | 778 | 28K | MCP catalog — curated, Chiper-approved MCP servers shipped with the repo. Mirrors the optional-skills/ pattern: each catalog entry lives under ``optio |
| `chiper_cli/mcp_config.py` | python | 914 | 32K | MCP Server Management CLI — ``chiper mcp`` subcommand. Implements ``chiper mcp add/remove/list/test/configure`` for interactive MCP server lifecycle m |
| `chiper_cli/mcp_picker.py` | python | 322 | 11K | MCP picker — interactive `chiper mcp picker` (also the default `chiper mcp`). Lists every catalog entry plus any custom MCP servers the user has added |
| `chiper_cli/mcp_security.py` | python | 96 | 3K | Security checks for user-configured MCP server entries. MCP stdio transports intentionally support arbitrary local commands so users can run custom se |
| `chiper_cli/mcp_startup.py` | python | 59 | 2K | Shared CLI/TUI-safe helpers for background MCP discovery. |
| `chiper_cli/memory_setup.py` | python | 518 | 18K | chiper memory setup/status — configure memory provider plugins. Auto-detects installed memory providers via the plugin system. Interactive curses-base |
| `chiper_cli/middleware.py` | python | 313 | 10K | Chiper middleware contract helpers. Observer hooks report what happened. Middleware can change what happens by rewriting a request or wrapping the act |
| `chiper_cli/migrate.py` | python | 115 | 3K | CLI handlers for ``chiper migrate ...``. Currently exposes only ``chiper migrate xai`` — diagnoses and (with --apply) rewrites references to xAI model |
| `chiper_cli/model_catalog.py` | python | 394 | 14K | Remote model catalog fetcher. The Chiper docs site hosts a JSON manifest of curated models for providers we want to update without shipping a release  |
| `chiper_cli/model_cost_guard.py` | python | 134 | 4K | Expensive-model confirmation helpers for model selection surfaces. |
| `chiper_cli/model_normalize.py` | python | 473 | 16K | Per-provider model name normalization. Different LLM providers expect model identifiers in different formats: - **Aggregators** (OpenRouter, Chiper, A |
| `chiper_cli/model_setup_flows.py` | python | 2725 | 100K | Per-provider model-selection wizard flows for ``chiper setup`` / ``chiper model``. Extracted from ``chiper_cli/main.py`` as part of the god-file decom |
| `chiper_cli/model_switch.py` | python | 2120 | 88K | Shared model-switching logic for CLI and gateway /model commands. Both the CLI (cli.py) and gateway (gateway/run.py) /model handlers share the same co |
| `chiper_cli/models.py` | python | 4098 | 156K | Canonical model catalogs and lightweight validation helpers. Add, remove, or reorder entries here — both `chiper setup` and `chiper` provider-selectio |
| `chiper_cli/nous_account.py` | python | 789 | 29K | Normalized Chiper Portal account entitlement helpers. |
| `chiper_cli/nous_subscription.py` | python | 1279 | 47K | Helpers for Chiper subscription managed-tool capabilities. |
| `chiper_cli/oneshot.py` | python | 381 | 15K | Oneshot (-z) mode: send a prompt, get the final content block, exit. Bypasses cli.py entirely. No banner, no spinner, no session_id line, no stderr ch |
| `chiper_cli/pairing.py` | python | 115 | 4K | CLI commands for the DM pairing system. Usage: chiper pairing list # Show all pending + approved users chiper pairing approve <platform> <code> # Appr |
| `chiper_cli/partial_compress.py` | python | 235 | 9K | Boundary-aware partial compression — "summarize up to here". Inspired by Claude Code's Rewind menu "Summarize up to here" action (v2.1.139–v2.1.142, W |
| `chiper_cli/platforms.py` | python | 84 | 4K | Shared platform registry for Chiper Agent. Single source of truth for platform metadata consumed by both skills_config (label display) and tools_confi |
| `chiper_cli/plugins.py` | python | 2046 | 81K | Chiper Plugin System ==================== Discovers, loads, and manages plugins from four sources: 1. **Bundled plugins** – ``<repo>/plugins/<name>/`` |
| `chiper_cli/plugins_cmd.py` | python | 1835 | 64K | ``chiper plugins`` CLI subcommand — install, update, remove, and list plugins. Plugins are installed from Git repositories into ``~/.chiper/plugins/`` |
| `chiper_cli/portal_cli.py` | python | 245 | 9K | ``chiper portal`` — the human-readable entry point for Chiper Portal. Running ``chiper portal`` with no subcommand performs the one-shot Portal onboar |
| `chiper_cli/profile_describer.py` | python | 298 | 10K | Profile describer — auto-generate ``description`` for a profile. Used by ``chiper profile describe <name> --auto`` and the dashboard's "auto-generate  |
| `chiper_cli/profile_distribution.py` | python | 726 | 25K | Profile distributions — shareable, packaged Chiper profiles via git. A distribution is a Chiper profile published as a git repository (or installed fr |
| `chiper_cli/profiles.py` | python | 1817 | 69K | Profile management for multiple isolated Chiper instances. Each profile is a fully independent CHIPER_HOME directory with its own config.yaml, .env, m |
| `chiper_cli/prompt_size.py` | python | 153 | 6K | Prompt-size diagnostic: ``chiper prompt-size``. Reports a byte/char breakdown of the system prompt the agent would build for a fresh session — system  |
| `chiper_cli/providers.py` | python | 734 | 23K | Single source of truth for provider identity in Chiper Agent. Two data sources, merged at runtime: 1. **models.dev catalog** — 109+ providers with bas |
| `chiper_cli/proxy/__init__.py` | python | 20 | 784B | Local OpenAI-compatible proxy that forwards to OAuth-authenticated upstreams. Lets external apps (OpenViking, Karakeep, Open WebUI, ...) ride the user |
| `chiper_cli/proxy/adapters/__init__.py` | python | 37 | 1K | Upstream adapter registry for the local proxy server. Each adapter wraps a provider's OAuth state and exposes a uniform interface the proxy server can |
| `chiper_cli/proxy/adapters/base.py` | python | 108 | 4K | Abstract base for proxy upstream adapters. An :class:`UpstreamAdapter` represents one OAuth-authenticated provider the local proxy can forward request |
| `chiper_cli/proxy/adapters/nous_portal.py` | python | 189 | 6K | Chiper Portal upstream adapter. Reads the user's Chiper OAuth state from ``~/.chiper/auth.json`` through the shared runtime resolver, validates or ref |
| `chiper_cli/proxy/adapters/xai.py` | python | 145 | 5K | xAI Grok OAuth upstream adapter. |
| `chiper_cli/proxy/cli.py` | python | 142 | 4K | CLI handlers for the ``chiper proxy`` subcommand. |
| `chiper_cli/proxy/server.py` | python | 296 | 10K | HTTP server that forwards OpenAI-compatible requests to a configured upstream. Listens on ``http://<host>:<port>/v1/<path>`` and forwards each request |
| `chiper_cli/psutil_android.py` | python | 108 | 4K | Helpers for the temporary psutil-on-Android compatibility installer. |
| `chiper_cli/pt_input_extras.py` | python | 120 | 5K | Augmentations to prompt_toolkit's input-parsing tables. Imported once at CLI startup. Each helper installs a small mapping into prompt_toolkit's `ANSI |
| `chiper_cli/pty_bridge.py` | python | 286 | 11K | PTY bridge for `chiper dashboard` chat tab. Wraps a child process behind a pseudo-terminal so its ANSI output can be streamed to a browser-side termin |
| `chiper_cli/relaunch.py` | python | 205 | 7K | Unified self-relaunch for Chiper CLI. Preserves critical flags (--tui, --dev, --profile, --model, etc.) across process replacement so that ``chiper se |
| `chiper_cli/runtime_provider.py` | python | 1840 | 81K | Shared runtime provider resolution for CLI, gateway, cron, and helpers. |
| `chiper_cli/secret_prompt.py` | python | 126 | 3K | Secret input prompts with masked typing feedback. |
| `chiper_cli/secrets_cli.py` | python | 600 | 22K | CLI handlers for ``chiper secrets bitwarden ...``. Subcommands: setup — interactive wizard: install bws, prompt for token + project, test fetch status |
| `chiper_cli/security_advisories.py` | python | 453 | 16K | Security advisory checker for Chiper Agent. Detects known-compromised Python packages installed in the active venv (supply-chain attacks like the Mini |
| `chiper_cli/security_audit.py` | python | 576 | 20K | On-demand supply-chain audit for Chiper Agent installs. Scans three surfaces a Chiper user actually controls and we can map to upstream advisories wit |
| `chiper_cli/send_cmd.py` | python | 463 | 16K | CLI subcommand: ``chiper send`` — pipe text from shell scripts to any configured messaging platform (Telegram, Discord, Slack, Signal, SMS, etc.). Thi |
| `chiper_cli/service_manager.py` | python | 1081 | 45K | Abstract service manager interface. Wraps the existing systemd (Linux host), launchd (macOS host), Windows Scheduled Task (native Windows host), and s |
| `chiper_cli/session_listing.py` | python | 97 | 3K | Shared session-listing helpers for CLI and gateway slash surfaces. |
| `chiper_cli/session_recap.py` | python | 316 | 11K | Session recap — summarize what's happened in the current session. Inspired by Claude Code's `/recap` command (v2.1.114, April 2026), which shows a one |
| `chiper_cli/setup.py` | python | 3366 | 133K | Interactive setup wizard for Chiper Agent. Modular wizard with independently-runnable sections: 1. Model & Provider — choose your AI provider and mode |
| `chiper_cli/setup_whatsapp_cloud.py` | python | 541 | 22K | Interactive setup wizard for the WhatsApp Cloud API adapter. Entry point: ``chiper whatsapp-cloud`` (dispatched from ``cmd_whatsapp_cloud`` in ``chipe |
| `chiper_cli/skills_config.py` | python | 183 | 7K | Skills configuration for Chiper Agent. `chiper skills` enters this module. Toggle individual skills or categories on/off, globally or per-platform. Co |
| `chiper_cli/skills_hub.py` | python | 1973 | 76K | Skills Hub CLI — Unified interface for the Chiper Skills Hub. Powers both: - `chiper skills <subcommand>` (CLI argparse entry point) - `/skills <subco |
| `chiper_cli/skin_engine.py` | python | 926 | 44K | Chiper CLI skin/theme engine. A data-driven skin system that lets users customize the CLI's visual appearance. Skins are defined as YAML files in ~/.c |
| `chiper_cli/slack_cli.py` | python | 159 | 6K | ``chiper slack ...`` CLI subcommands. Today only ``chiper slack manifest`` is implemented — it generates the Slack app manifest JSON for registering e |
| `chiper_cli/status.py` | python | 586 | 25K | Status command for chiper CLI. Shows the status of all Chiper Agent components. |
| `chiper_cli/stdio.py` | python | 251 | 11K | Windows-safe stdio configuration. On Windows, Python's ``sys.stdout``/``sys.stderr`` default to the console's active code page (often ``cp1252``, some |
| `chiper_cli/subcommands/__init__.py` | python | 18 | 786B | CLI subcommand parser builders for ``chiper <subcommand>``. ``chiper_cli/main.py:main()`` historically built the entire argparse tree inline — 179 ``a |
| `chiper_cli/subcommands/_shared.py` | python | 29 | 943B | Shared parser helpers used across multiple CLI subcommand builders. These were module-level helpers in ``chiper_cli/main.py``. They are pulled into a  |
| `chiper_cli/subcommands/acp.py` | python | 52 | 2K | ``chiper acp`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing ``mai |
| `chiper_cli/subcommands/auth.py` | python | 109 | 4K | ``chiper auth`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``mai |
| `chiper_cli/subcommands/backup.py` | python | 38 | 1K | ``chiper backup`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``m |
| `chiper_cli/subcommands/claw.py` | python | 92 | 3K | ``chiper claw`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing ``ma |
| `chiper_cli/subcommands/config.py` | python | 49 | 2K | ``chiper config`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``m |
| `chiper_cli/subcommands/cron.py` | python | 163 | 6K | ``chiper cron`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` — same arguments, same ``func=cmd_cron`` dispatch. The handle |
| `chiper_cli/subcommands/dashboard.py` | python | 143 | 6K | ``chiper dashboard`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing  |
| `chiper_cli/subcommands/debug.py` | python | 77 | 3K | ``chiper debug`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``ma |
| `chiper_cli/subcommands/doctor.py` | python | 35 | 1K | ``chiper doctor`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``m |
| `chiper_cli/subcommands/dump.py` | python | 28 | 1K | ``chiper dump`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``mai |
| `chiper_cli/subcommands/env.py` | python | 60 | 2K | ``chiper env`` subcommand parser. Provides an interactive CLI to manage .env configuration. |
| `chiper_cli/subcommands/gateway.py` | python | 332 | 12K | ``chiper gateway`` and ``chiper proxy`` subcommand parsers. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Both parsers are |
| `chiper_cli/subcommands/gui.py` | python | 63 | 2K | ``chiper gui`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``main |
| `chiper_cli/subcommands/hooks.py` | python | 77 | 2K | ``chiper hooks`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``ma |
| `chiper_cli/subcommands/import_cmd.py` | python | 31 | 1K | ``chiper import`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``m |
| `chiper_cli/subcommands/insights.py` | python | 25 | 900B | ``chiper insights`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing  |
| `chiper_cli/subcommands/login.py` | python | 78 | 3K | ``chiper login`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``ma |
| `chiper_cli/subcommands/logout.py` | python | 28 | 1016B | ``chiper logout`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``m |
| `chiper_cli/subcommands/logs.py` | python | 78 | 3K | ``chiper logs`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``mai |
| `chiper_cli/subcommands/mcp.py` | python | 108 | 4K | ``chiper mcp`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing ``mai |
| `chiper_cli/subcommands/memory.py` | python | 53 | 2K | ``chiper memory`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing `` |
| `chiper_cli/subcommands/model.py` | python | 72 | 3K | ``chiper model`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``ma |
| `chiper_cli/subcommands/pairing.py` | python | 36 | 1K | ``chiper pairing`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing ` |
| `chiper_cli/subcommands/plugins.py` | python | 94 | 3K | ``chiper plugins`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing ` |
| `chiper_cli/subcommands/postinstall.py` | python | 23 | 949B | ``chiper postinstall`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importin |
| `chiper_cli/subcommands/profile.py` | python | 203 | 8K | ``chiper profile`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing `` |
| `chiper_cli/subcommands/prompt_size.py` | python | 36 | 1K | ``chiper prompt-size`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importin |
| `chiper_cli/subcommands/security.py` | python | 62 | 2K | ``chiper security`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ` |
| `chiper_cli/subcommands/setup.py` | python | 58 | 2K | ``chiper setup`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``ma |
| `chiper_cli/subcommands/skills.py` | python | 298 | 11K | ``chiper skills`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing `` |
| `chiper_cli/subcommands/slack.py` | python | 60 | 2K | ``chiper slack`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``ma |
| `chiper_cli/subcommands/status.py` | python | 28 | 1012B | ``chiper status`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``m |
| `chiper_cli/subcommands/telegram.py` | python | 67 | 2K | ``chiper telegram`` and ``chiper platform`` subcommand parsers. Provides platform-specific gateway setup with auto-detection. |
| `chiper_cli/subcommands/tools.py` | python | 95 | 3K | ``chiper tools`` subcommand parser. Extracted from ``chiper_cli/main.py:main()`` (god-file Phase 2 follow-up). Handler injected to avoid importing ``m |
| `chiper_cli/subcommands/uninstall.py` | python | 41 | 1K | ``chiper uninstall`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing  |
| `chiper_cli/subcommands/update.py` | python | 70 | 3K | ``chiper update`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ``m |
| `chiper_cli/subcommands/version.py` | python | 18 | 687B | ``chiper version`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing `` |
| `chiper_cli/subcommands/webhook.py` | python | 76 | 3K | ``chiper webhook`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing `` |
| `chiper_cli/subcommands/whatsapp.py` | python | 22 | 785B | ``chiper whatsapp`` subcommand parser. Extracted verbatim from ``chiper_cli/main.py:main()`` (god-file Phase 2). Handler injected to avoid importing ` |
| `chiper_cli/suggestions_cmd.py` | python | 153 | 6K | Shared ``/suggestions`` command logic for CLI and gateway. Both surfaces call ``handle_suggestions_command(args, origin=...)`` and present the returne |
| `chiper_cli/telegram_managed_bot.py` | python | 358 | 11K | Telegram Managed Bot onboarding client. Uses Telegram's Managed Bots feature to create a user-owned child bot without manual BotFather token copy-past |
| `chiper_cli/telegram_setup.py` | python | 949 | 33K | ``chiper telegram`` and ``chiper platform`` command handlers. Auto-detects gateway requirements and provides interactive setup. |
| `chiper_cli/timeouts.py` | python | 82 | 2K | symbols: def _coerce_timeout, def get_provider_request_timeout, def get_provider_stale_timeout, def _get_model_config |
| `chiper_cli/tips.py` | python | 486 | 39K | Random tips shown at CLI session start to help users discover features. |
| `chiper_cli/tools_config.py` | python | 3920 | 161K | Unified tool configuration for Chiper Agent. `chiper tools` and `chiper setup tools` both enter this module. Select a platform → toggle toolsets on/of |
| `chiper_cli/uninstall.py` | python | 930 | 38K | Chiper Agent Uninstaller. Provides options for: - Full uninstall: Remove everything including configs and data - Keep data: Remove code but keep ~/.ch |
| `chiper_cli/voice.py` | python | 846 | 32K | Process-wide voice recording + TTS API for the TUI gateway. Wraps ``tools.voice_mode`` (recording/transcription) and ``tools.tts_tool`` (text-to-speec |
| `chiper_cli/web_dist/apple-touch-icon.png` | asset | 0 | 70K |  |
| `chiper_cli/web_dist/assets/Collapse-Bold-mgICk9-_.woff2` | asset | 0 | 58K |  |
| `chiper_cli/web_dist/assets/Collapse-Regular-DysayoTY.woff2` | asset | 0 | 61K |  |
| `chiper_cli/web_dist/assets/Mondwest-Regular-CWscgue7.woff2` | asset | 0 | 23K |  |
| `chiper_cli/web_dist/assets/RulesCompressed-Medium-CA76_CrB.woff2` | asset | 0 | 38K |  |
| `chiper_cli/web_dist/assets/RulesCompressed-Regular-BSXFyF4x.woff2` | asset | 0 | 37K |  |
| `chiper_cli/web_dist/assets/RulesExpanded-Bold-DZA7s8Pa.woff2` | asset | 0 | 34K |  |
| `chiper_cli/web_dist/assets/RulesExpanded-Regular-l8uVympt.woff2` | asset | 0 | 33K |  |
| `chiper_cli/web_dist/assets/filler-bg0-DxMaWJpb.webp` | asset | 0 | 181K |  |
| `chiper_cli/web_dist/assets/index-3reT-TEs.css` | other | 2 | 117K |  |
| `chiper_cli/web_dist/assets/index-DArCHQ2W.js` | js | 0 | 1.8M |  |
| `chiper_cli/web_dist/favicon.ico` | asset | 0 | 193K |  |
| `chiper_cli/web_dist/fonts-terminal/JetBrainsMono-Bold.woff2` | asset | 0 | 92K |  |
| `chiper_cli/web_dist/fonts-terminal/JetBrainsMono-Italic.woff2` | asset | 0 | 94K |  |
| `chiper_cli/web_dist/fonts-terminal/JetBrainsMono-Regular.woff2` | asset | 0 | 90K |  |
| `chiper_cli/web_dist/icon-512.png` | asset | 0 | 479K |  |
| `chiper_cli/web_dist/index.html` | other | 21 | 782B |  |
| `chiper_cli/web_server.py` | python | 0 | 473K |  |
| `chiper_cli/webhook.py` | python | 298 | 9K | chiper webhook — manage dynamic webhook subscriptions from the CLI. Usage: chiper webhook subscribe <name> [options] chiper webhook list chiper webhoo |
| `chiper_cli/win_pty_bridge.py` | python | 179 | 6K | Windows ConPTY bridge for the `chiper dashboard` chat tab. Drop-in counterpart to ``chiper_cli.pty_bridge.PtyBridge`` for native Windows. Mirrors the  |
| `chiper_cli/write_approval_commands.py` | python | 209 | 7K | Shared handlers for the /memory and /skills write-approval subcommands. Both the interactive CLI (``cli.py``) and the gateway (``gateway/run.py``) cal |
| `chiper_cli/xai_retirement.py` | python | 253 | 9K | Detect xAI models retired on May 15, 2026. Source: https://docs.x.ai/developers/migration/may-15-retirement Pure logic: walks a Chiper config dict, re |

### `cron/` — 8 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `cron/__init__.py` | python | 42 | 1K | Cron job scheduling system for Chiper Agent. This module provides scheduled task execution, allowing the agent to: - Run automated tasks on schedules  |
| `cron/blueprint_catalog.py` | python | 713 | 28K | Automation Blueprints — parameterized automation blueprints with typed slots. A *blueprint* is a one-place definition of an automation that every surf |
| `cron/jobs.py` | python | 1304 | 49K | Cron job storage and management. Jobs are stored in ~/.chiper/cron/jobs.json Output is saved to ~/.chiper/cron/output/{job_id}/{timestamp}.md |
| `cron/scheduler.py` | python | 2213 | 93K | Cron job scheduler - executes due jobs. Provides tick() which checks for due jobs and runs them. The gateway calls this every 60 seconds from a backgr |
| `cron/scripts/__init__.py` | python | 1 | 97B | Scripts shipped with the cron subsystem (runnable via ``python3 -m cron.scripts.<name>``). |
| `cron/scripts/classify_items.py` | python | 226 | 8K | Classify candidate items by urgency/importance and emit only the urgent ones. The proactive-monitor pattern: a fetch step (a watcher script, an inbox  |
| `cron/suggestion_catalog.py` | python | 154 | 6K | Curated catalog of starter cron-job suggestions. These are the built-in automations Chiper can offer a new user out of the box — the ``catalog`` sourc |
| `cron/suggestions.py` | python | 257 | 9K | Suggested cron jobs — proposed automations the user accepts with one tap. A *suggestion* is a ready-to-run cron job spec that Chiper surfaces to the u |

### `datagen-config-examples/` — 4 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `datagen-config-examples/example_browser_tasks.jsonl` | other | 0 | 1K |  |
| `datagen-config-examples/run_browser_tasks.sh` | shell | 65 | 3K | Example: Browser-Focused Data Generation Generates tool-calling trajectories for browser automation tasks. The agent navigates websites, fills forms,  |
| `datagen-config-examples/trajectory_compression.yaml` | yaml | 101 | 3K |  |
| `datagen-config-examples/web_research.yaml` | yaml | 46 | 1K |  |

### `docker/` — 19 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `docker/SOUL.md` | docs | 15 | 536B | Chiper Agent Persona |
| `docker/chiper-exec-shim.sh` | shell | 87 | 4K | shellcheck shell=sh /opt/chiper/bin/chiper — `docker exec` privilege-drop shim. Background ---------- The s6 image runs the supervised gateway/main pr |
| `docker/cont-init.d/015-supervise-perms` | other | 90 | 4K |  |
| `docker/cont-init.d/02-reconcile-profiles` | other | 47 | 2K |  |
| `docker/entrypoint.sh` | shell | 27 | 2K | s6-overlay shim. The real logic lives in docker/stage2-hook.sh, invoked by /etc/cont-init.d/01-chiper-setup (installed by the Dockerfile). This file e |
| `docker/main-wrapper.sh` | shell | 82 | 3K | shellcheck shell=sh /opt/chiper/docker/main-wrapper.sh — wraps the container's CMD with the same argument-routing logic the pre-s6 entrypoint.sh used. |
| `docker/s6-rc.d/dashboard/dependencies.d/base` | other | 0 | 0B |  |
| `docker/s6-rc.d/dashboard/finish` | other | 30 | 1K |  |
| `docker/s6-rc.d/dashboard/run` | other | 55 | 2K |  |
| `docker/s6-rc.d/dashboard/type` | other | 1 | 8B |  |
| `docker/s6-rc.d/main-chiper/dependencies.d/base` | other | 0 | 0B |  |
| `docker/s6-rc.d/main-chiper/run` | other | 27 | 1K |  |
| `docker/s6-rc.d/main-chiper/type` | other | 1 | 8B |  |
| `docker/s6-rc.d/user/contents.d/dashboard` | other | 0 | 0B |  |
| `docker/s6-rc.d/user/contents.d/main-chiper` | other | 0 | 0B |  |
| `docker/stage2-hook.sh` | shell | 445 | 22K | s6-overlay stage2 hook — runs as root after the supervision tree is up but before user services start. Handles UID/GID remap, volume chown, config see |
| `docker/test-env/Dockerfile` | other | 44 | 1K |  |
| `docker/test-env/run-test-container.sh` | shell | 55 | 2K |  |
| `docker/test-env/test-runner.sh` | shell | 59 | 2K | symbols: sync_repo() |

### `docs/` — 9 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `docs/chiper-kanban-v1-spec.pdf` | asset | 0 | 209K |  |
| `docs/design/profile-builder.md` | docs | 146 | 7K | Profile Builder — Dashboard-Native, Full-Featured Profile Creation |
| `docs/kanban/multi-gateway.md` | docs | 39 | 1K | Multi-gateway deployment |
| `docs/middleware/README.md` | docs | 260 | 9K | Chiper Middleware |
| `docs/observability/README.md` | docs | 316 | 11K | Chiper Observer Hooks |
| `docs/plans/2026-06-09-003-fix-telegram-stream-overflow-continuations-plan.md` | docs | 240 | 14K | fix: Prevent Telegram streamed replies from ending after first overflow chunk |
| `docs/rca-ssl-cacert-post-git-pull.md` | docs | 54 | 3K | RCA: SSL CA cert bundle corruption after `chiper update` |
| `docs/relay-connector-contract.md` | docs | 260 | 14K | Relay ↔ Connector Contract (v1, EXPERIMENTAL) |
| `docs/security/network-egress-isolation.md` | docs | 195 | 7K | Network Egress Isolation for Docker Deployments |

### `gateway/` — 79 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `gateway/__init__.py` | python | 35 | 1K | Chiper Gateway - Multi-platform messaging integration. This module provides a unified gateway for connecting the Chiper agent to various messaging pla |
| `gateway/assets/telegram-botfather-threads-settings.jpg` | asset | 0 | 115K |  |
| `gateway/authz_mixin.py` | python | 536 | 27K | User-authorization methods for ``GatewayRunner``. Extracted from ``gateway/run.py`` as part of the god-file decomposition campaign (``~/.chiper/plans/ |
| `gateway/builtin_hooks/__init__.py` | python | 1 | 57B | Built-in gateway hooks that are always registered. |
| `gateway/channel_directory.py` | python | 419 | 15K | Channel directory -- cached map of reachable channels/contacts per platform. Built on gateway startup, refreshed periodically (every 5 min), and saved |
| `gateway/config.py` | python | 2147 | 103K | Gateway configuration management. Handles loading and validating configuration for: - Connected platforms (Telegram, Discord, WhatsApp, Weixin, and mo |
| `gateway/delivery.py` | python | 433 | 16K | Delivery routing for cron job outputs and agent responses. Routes messages to the appropriate destination based on: - Explicit targets (e.g., "telegra |
| `gateway/display_config.py` | python | 250 | 9K | Per-platform display/verbosity configuration resolver. Provides ``resolve_display_setting()`` — the single entry-point for reading display settings wi |
| `gateway/hooks.py` | python | 227 | 9K | Event Hook System A lightweight event-driven system that fires handlers at key lifecycle points. Hooks are discovered from ~/.chiper/hooks/ directorie |
| `gateway/kanban_watchers.py` | python | 1064 | 51K | Kanban board watcher methods for GatewayRunner. Extracted verbatim from ``gateway/run.py`` (god-file decomposition Phase 3). These are the background- |
| `gateway/memory_monitor.py` | python | 230 | 8K | Periodic process memory usage logging for the gateway. Ported from cline/cline#10343 (src/standalone/memory-monitor.ts). The gateway is a long-lived p |
| `gateway/message_timestamps.py` | python | 166 | 5K | Helpers for rendering gateway message timestamps exactly once. Gateway messages need timestamps in the LLM context for temporal awareness, but persist |
| `gateway/mirror.py` | python | 168 | 5K | Session mirroring for cross-platform message delivery. When a message is sent to a platform (via send_message or cron delivery), this module appends a |
| `gateway/pairing.py` | python | 450 | 18K | DM Pairing System Code-based approval flow for authorizing new users on messaging platforms. Instead of static allowlists with user IDs, unknown users |
| `gateway/platform_registry.py` | python | 260 | 10K | Platform Adapter Registry Allows platform adapters (built-in and plugin) to self-register so the gateway can discover and instantiate them without har |
| `gateway/platforms/ADDING_A_PLATFORM.md` | docs | 403 | 14K | Adding a New Messaging Platform |
| `gateway/platforms/__init__.py` | python | 45 | 1K | Platform adapters for messaging integrations. Each adapter handles: - Receiving messages from a platform - Sending messages/responses back - Platform- |
| `gateway/platforms/_http_client_limits.py` | python | 84 | 3K | Shared HTTP client factory for long-lived platform adapters. Gateway messaging platforms (QQ Bot, Feishu, WeCom, DingTalk, Signal, BlueBubbles, WeCom- |
| `gateway/platforms/api_server.py` | python | 4322 | 187K | OpenAI-compatible API server platform adapter. Exposes an HTTP server with endpoints: - POST /v1/chat/completions — OpenAI Chat Completions format (st |
| `gateway/platforms/base.py` | python | 4933 | 207K | Base platform adapter interface. All platform adapters (Telegram, Discord, WhatsApp, Weixin, and more) inherit from this and implement the required me |
| `gateway/platforms/bluebubbles.py` | python | 1038 | 38K | BlueBubbles iMessage platform adapter. Uses the local BlueBubbles macOS server for outbound REST sends and inbound webhooks. Supports text messaging,  |
| `gateway/platforms/dingtalk.py` | python | 1503 | 60K | DingTalk platform adapter using Stream Mode. Uses dingtalk-stream SDK (>=0.20) for real-time message reception without webhooks. Responses are sent vi |
| `gateway/platforms/email.py` | python | 883 | 32K | Email platform adapter for the Chiper gateway. Allows users to interact with Chiper by sending emails. Uses IMAP to receive and SMTP to send messages. |
| `gateway/platforms/feishu.py` | python | 5213 | 213K | Feishu/Lark platform adapter. Supports: - WebSocket long connection and Webhook transport - Direct-message and group @mention-gated text receive/send  |
| `gateway/platforms/feishu_comment.py` | python | 1382 | 50K | Feishu/Lark drive document comment handling. Processes ``drive.notice.comment_add_v1`` events and interacts with the Drive v2 comment reaction API. Ke |
| `gateway/platforms/feishu_comment_rules.py` | python | 429 | 14K | Feishu document comment access-control rules. 3-tier rule resolution: exact doc > wildcard "*" > top-level > code defaults. Each field (enabled/policy |
| `gateway/platforms/feishu_meeting_invite.py` | python | 212 | 7K | Feishu/Lark meeting-invitation event handling. Processes ``vc.bot.meeting_invited_v1`` events by converting them into a synthetic gateway ``MessageEve |
| `gateway/platforms/helpers.py` | python | 278 | 10K | Shared helper classes for gateway platform adapters. Extracts common patterns that were duplicated across 5-7 adapters: message deduplication, text ba |
| `gateway/platforms/matrix.py` | python | 4108 | 161K | Matrix gateway adapter. Connects to any Matrix homeserver (self-hosted or matrix.org) via the mautrix Python SDK. Supports optional end-to-end encrypt |
| `gateway/platforms/msgraph_webhook.py` | python | 421 | 16K | Microsoft Graph webhook adapter for change-notification ingress. |
| `gateway/platforms/qqbot/__init__.py` | python | 91 | 3K | QQBot platform package. Re-exports the main adapter symbols from ``adapter.py`` (the original ``qqbot.py``) so that **all existing import paths remain |
| `gateway/platforms/qqbot/adapter.py` | python | 3196 | 121K | QQ Bot platform adapter using the Official QQ Bot API (v2). Connects to the QQ Bot WebSocket Gateway for inbound events and uses the REST API (``api.s |
| `gateway/platforms/qqbot/chunked_upload.py` | python | 602 | 22K | QQ Bot chunked upload flow. The QQ v2 API caps inline base64 uploads (``file_data`` / ``url``) at ~10 MB. For files between 10 MB and ~100 MB we have  |
| `gateway/platforms/qqbot/constants.py` | python | 74 | 2K | QQBot package-level constants shared across adapter, onboard, and other modules. |
| `gateway/platforms/qqbot/crypto.py` | python | 45 | 1K | AES-256-GCM utilities for QQBot scan-to-configure credential decryption. |
| `gateway/platforms/qqbot/keyboards.py` | python | 473 | 16K | QQ Bot inline keyboards + approval / update-prompt senders. QQ Bot v2 supports attaching inline keyboards to outbound messages. When a user clicks a b |
| `gateway/platforms/qqbot/onboard.py` | python | 220 | 7K | QQBot scan-to-configure (QR code onboard) module. Mirrors the Feishu onboarding pattern: synchronous HTTP + a single public entry-point ``qr_register( |
| `gateway/platforms/qqbot/utils.py` | python | 71 | 2K | QQBot shared utilities — User-Agent, HTTP helpers, config coercion. |
| `gateway/platforms/signal.py` | python | 1551 | 61K | Signal messenger platform adapter. Connects to a signal-cli daemon running in HTTP mode. Inbound messages arrive via SSE (Server-Sent Events) streamin |
| `gateway/platforms/signal_rate_limit.py` | python | 369 | 14K | Signal attachment rate-limit scheduler. Process-wide token-bucket simulator that mirrors the per-account attachment rate limit signal-cli/Signal-Serve |
| `gateway/platforms/slack.py` | python | 3815 | 153K | Slack platform adapter. Uses slack-bolt (Python) with Socket Mode for: - Receiving messages from channels and DMs - Sending responses back - Handling  |
| `gateway/platforms/sms.py` | python | 379 | 14K | SMS (Twilio) platform adapter. Connects to the Twilio REST API for outbound SMS and runs an aiohttp webhook server to receive inbound messages. Shares |
| `gateway/platforms/telegram.py` | python | 8025 | 357K | Telegram platform adapter. Uses python-telegram-bot library for: - Receiving messages from users/groups - Sending responses back - Handling media and  |
| `gateway/platforms/telegram_network.py` | python | 259 | 10K | Telegram-specific network helpers. Provides a hostname-preserving fallback transport for networks where api.telegram.org resolves to an endpoint that  |
| `gateway/platforms/webhook.py` | python | 971 | 39K | Generic webhook platform adapter. Runs an aiohttp HTTP server that receives webhook POSTs from external services (GitHub, GitLab, JIRA, Stripe, etc.), |
| `gateway/platforms/wecom.py` | python | 1635 | 65K | WeCom (Enterprise WeChat) platform adapter. Uses the WeCom AI Bot WebSocket gateway for inbound and outbound messages. The adapter focuses on the core |
| `gateway/platforms/wecom_callback.py` | python | 425 | 18K | WeCom callback-mode adapter for self-built enterprise applications. Unlike the bot/websocket adapter in ``wecom.py``, this handles the standard WeCom  |
| `gateway/platforms/wecom_crypto.py` | python | 142 | 5K | WeCom BizMsgCrypt-compatible AES-CBC encryption for callback mode. Implements the same wire format as Tencent's official ``WXBizMsgCrypt`` SDK so that |
| `gateway/platforms/weixin.py` | python | 2358 | 89K | Weixin platform adapter. Connects Chiper Agent to WeChat personal accounts via Tencent's iLink Bot API. Design notes: - Long-poll ``getupdates`` drive |
| `gateway/platforms/whatsapp.py` | python | 1193 | 51K | WhatsApp platform adapter. WhatsApp integration is more complex than Telegram/Discord because: - No official bot API for personal accounts - Business  |
| `gateway/platforms/whatsapp_cloud.py` | python | 1956 | 81K | WhatsApp Cloud API adapter — official Meta WhatsApp Business Platform. This adapter is a *complement* to ``whatsapp.py`` (the Baileys bridge), not a r |
| `gateway/platforms/whatsapp_common.py` | python | 367 | 14K | Transport-agnostic WhatsApp behavior shared by the Baileys bridge adapter and the official WhatsApp Cloud API adapter. The mixin provides: - Allow-lis |
| `gateway/platforms/yuanbao.py` | python | 5358 | 209K | Yuanbao platform adapter. Connects to the Yuanbao WebSocket gateway, handles authentication (AUTH_BIND), heartbeat, reconnection, message receive (T05 |
| `gateway/platforms/yuanbao_media.py` | python | 645 | 20K | yuanbao_media.py — 元宝平台媒体处理模块 提供 COS 上传、文件下载、TIM 媒体消息构建等功能。 移植自 TypeScript 版 media.ts（yuanbao-openclaw-plugin）， 使用 httpx 替代 cos-nodejs-sdk-v5，避免引入额外 S |
| `gateway/platforms/yuanbao_proto.py` | python | 1418 | 45K | yuanbao_proto.py - Yuanbao WebSocket 协议编解码（纯 Python 实现） 协议层级： WebSocket frame └── ConnMsg (protobuf: trpc.yuanbao.conn_common.ConnMsg) ├── head: Head  |
| `gateway/platforms/yuanbao_sticker.py` | python | 558 | 21K | Yuanbao sticker (TIMFaceElem) support. Ported from yuanbao-openclaw-plugin/src/sticker/. TIMFaceElem wire format: { "msg_type": "TIMFaceElem", "msg_co |
| `gateway/relay/__init__.py` | python | 398 | 16K | Relay/connector support package for the Chiper gateway. EXPERIMENTAL. This package implements the gateway side of the "Gateway Gateway" relay design:  |
| `gateway/relay/adapter.py` | python | 220 | 9K | RelayAdapter — one generic gateway adapter fronted by the connector. EXPERIMENTAL. A single ``BasePlatformAdapter`` subclass that, at handshake, recei |
| `gateway/relay/auth.py` | python | 168 | 7K | Gateway-side relay authentication primitives. EXPERIMENTAL. The connector⇄gateway channel is authenticated because a gateway may be customer-managed a |
| `gateway/relay/descriptor.py` | python | 118 | 5K | CapabilityDescriptor — the relay handshake payload. EXPERIMENTAL. The connector hands a ``CapabilityDescriptor`` to the gateway's ``RelayAdapter`` at  |
| `gateway/relay/inbound_receiver.py` | python | 204 | 8K | Gateway-side inbound delivery receiver. EXPERIMENTAL. The connector delivers normalized inbound events to a tenant's gateway over a **signed HTTP POST |
| `gateway/relay/transport.py` | python | 101 | 4K | Relay transport protocol — the gateway<->connector wire contract. EXPERIMENTAL. The ``RelayAdapter`` (gateway side) delegates all wire I/O to a ``Rela |
| `gateway/relay/ws_transport.py` | python | 298 | 13K | Production WebSocket RelayTransport — the gateway's live link to the connector. The gateway dials OUT to the connector's relay endpoint over a WebSock |
| `gateway/response_filters.py` | python | 53 | 2K | Gateway response filtering helpers. These helpers operate at the gateway boundary: they decide whether a completed agent turn should be delivered to t |
| `gateway/restart.py` | python | 20 | 744B | Shared gateway restart constants and parsing helpers. |
| `gateway/rich_sent_store.py` | python | 80 | 3K | Local index of text we've sent via ``sendRichMessage`` (Bot API 10.1). Telegram does NOT echo a rich message's content back in ``reply_to_message`` wh |
| `gateway/run.py` | python | 0 | 797K |  |
| `gateway/runtime_footer.py` | python | 149 | 5K | Gateway runtime-metadata footer. Renders a compact footer showing runtime state (model, context %, cwd) and appends it to the FINAL message of an agen |
| `gateway/session.py` | python | 1446 | 57K | Session management for the gateway. Handles: - Session context tracking (where messages come from) - Session storage (conversations persisted to disk) |
| `gateway/session_context.py` | python | 197 | 8K | Session-scoped context variables for the Chiper gateway. Replaces the previous ``os.environ``-based session state (``CHIPER_SESSION_PLATFORM``, ``CHIP |
| `gateway/shutdown_forensics.py` | python | 462 | 17K | Shutdown forensics — capture context when the gateway receives SIGTERM/SIGINT. The gateway's ``shutdown_signal_handler`` runs synchronously inside the |
| `gateway/slash_access.py` | python | 229 | 8K | Per-platform slash command access control. This module sits beside the existing per-platform allowlist (``allow_from``) and adds a second axis: of the |
| `gateway/slash_commands.py` | python | 4027 | 183K | Gateway slash-command handlers for GatewayRunner. Extracted from ``gateway/run.py`` (god-file decomposition Phase 3b). These are the in-session slash  |
| `gateway/status.py` | python | 1099 | 39K | Gateway runtime status helpers. Provides PID-file based detection of whether the gateway daemon is running, used by send_message's check_fn to gate av |
| `gateway/sticker_cache.py` | python | 124 | 3K | Sticker description cache for Telegram. When users send stickers, we describe them via the vision tool and cache the descriptions keyed by file_unique |
| `gateway/stream_consumer.py` | python | 1603 | 78K | Gateway streaming consumer — bridges sync agent callbacks to async platform delivery. The agent fires stream_delta_callback(text) synchronously from i |
| `gateway/stream_dispatch.py` | python | 132 | 5K | Adapter-driven dispatch of structured stream events to a delivery sink. ``GatewayEventDispatcher`` is the seam Tobi asked for: the agent emits typed e |
| `gateway/stream_events.py` | python | 171 | 7K | Structured streaming events — the agent→gateway delivery contract. Historically the agent drove gateway delivery through a fan of loosely-typed callba |
| `gateway/whatsapp_identity.py` | python | 155 | 6K | Shared helpers for canonicalising WhatsApp sender identity. WhatsApp's bridge can surface the same human under two different JID shapes within a singl |

### `locales/` — 16 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `locales/af.yaml` | yaml | 378 | 26K |  |
| `locales/de.yaml` | yaml | 378 | 28K |  |
| `locales/en.yaml` | yaml | 390 | 26K |  |
| `locales/es.yaml` | yaml | 378 | 27K |  |
| `locales/fr.yaml` | yaml | 378 | 28K |  |
| `locales/ga.yaml` | yaml | 382 | 28K |  |
| `locales/hu.yaml` | yaml | 378 | 29K |  |
| `locales/it.yaml` | yaml | 378 | 27K |  |
| `locales/ja.yaml` | yaml | 378 | 32K |  |
| `locales/ko.yaml` | yaml | 378 | 29K |  |
| `locales/pt.yaml` | yaml | 378 | 27K |  |
| `locales/ru.yaml` | yaml | 378 | 37K |  |
| `locales/tr.yaml` | yaml | 378 | 27K |  |
| `locales/uk.yaml` | yaml | 378 | 37K |  |
| `locales/zh-hant.yaml` | yaml | 378 | 26K |  |
| `locales/zh.yaml` | yaml | 378 | 25K |  |

### `nix/` — 12 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `nix/checks.nix` | nix | 554 | 26K |  |
| `nix/chiper-agent.nix` | nix | 250 | 8K |  |
| `nix/configMergeScript.nix` | nix | 33 | 1K |  |
| `nix/desktop.nix` | nix | 151 | 5K |  |
| `nix/devShell.nix` | nix | 41 | 1K |  |
| `nix/lib.nix` | nix | 329 | 14K |  |
| `nix/nixosModules.nix` | nix | 1010 | 45K |  |
| `nix/overlays.nix` | nix | 11 | 414B |  |
| `nix/packages.nix` | nix | 57 | 2K |  |
| `nix/python.nix` | nix | 101 | 3K |  |
| `nix/tui.nix` | nix | 33 | 958B |  |
| `nix/web.nix` | nix | 34 | 1K |  |

### `optional-mcps/` — 3 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `optional-mcps/linear/manifest.yaml` | yaml | 38 | 1K |  |
| `optional-mcps/n8n/manifest.yaml` | yaml | 77 | 3K |  |
| `optional-mcps/unreal-engine/manifest.yaml` | yaml | 54 | 2K |  |

### `optional-skills/` — 401 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `optional-skills/DESCRIPTION.md` | docs | 24 | 1008B | Optional Skills |
| `optional-skills/autonomous-ai-agents/DESCRIPTION.md` | docs | 2 | 128B |  |
| `optional-skills/autonomous-ai-agents/antigravity-cli/SKILL.md` | skill-def | 177 | 6K |  |
| `optional-skills/autonomous-ai-agents/antigravity-cli/references/cli-docs.md` | docs | 64 | 2K | Antigravity CLI docs, condensed |
| `optional-skills/autonomous-ai-agents/blackbox/SKILL.md` | skill-def | 144 | 5K |  |
| `optional-skills/autonomous-ai-agents/grok/SKILL.md` | skill-def | 301 | 13K |  |
| `optional-skills/autonomous-ai-agents/honcho/SKILL.md` | skill-def | 431 | 19K |  |
| `optional-skills/autonomous-ai-agents/openhands/SKILL.md` | skill-def | 149 | 8K |  |
| `optional-skills/blockchain/evm/SKILL.md` | skill-def | 211 | 8K |  |
| `optional-skills/blockchain/evm/scripts/evm_client.py` | python | 1508 | 55K | evm_client.py — EVM blockchain CLI tool for the Chiper Agent project. Zero external dependencies. Uses stdlib only: urllib, json, argparse, time, os,  |
| `optional-skills/blockchain/hyperliquid/SKILL.md` | skill-def | 211 | 7K |  |
| `optional-skills/blockchain/hyperliquid/scripts/hyperliquid_client.py` | python | 1660 | 59K | Hyperliquid CLI Tool for Chiper Agent ------------------------------------- Queries the Hyperliquid info endpoint for market and account data. Uses on |
| `optional-skills/blockchain/solana/SKILL.md` | skill-def | 208 | 6K |  |
| `optional-skills/blockchain/solana/scripts/solana_client.py` | python | 698 | 25K | Solana Blockchain CLI Tool for Chiper Agent -------------------------------------------- Queries the Solana JSON-RPC API and CoinGecko for enriched on |
| `optional-skills/communication/DESCRIPTION.md` | docs | 1 | 151B |  |
| `optional-skills/communication/one-three-one-rule/SKILL.md` | skill-def | 104 | 5K |  |
| `optional-skills/creative/baoyu-article-illustrator/PORT_NOTES.md` | docs | 48 | 3K | Port Notes — baoyu-article-illustrator |
| `optional-skills/creative/baoyu-article-illustrator/SKILL.md` | skill-def | 207 | 10K |  |
| `optional-skills/creative/baoyu-article-illustrator/prompts/system.md` | docs | 32 | 1K | Image Specifications |
| `optional-skills/creative/baoyu-article-illustrator/references/palettes/macaron.md` | docs | 33 | 1K | macaron |
| `optional-skills/creative/baoyu-article-illustrator/references/palettes/mono-ink.md` | docs | 42 | 2K | mono-ink |
| `optional-skills/creative/baoyu-article-illustrator/references/palettes/neon.md` | docs | 33 | 1K | neon |
| `optional-skills/creative/baoyu-article-illustrator/references/palettes/warm.md` | docs | 32 | 1K | warm |
| `optional-skills/creative/baoyu-article-illustrator/references/prompt-construction.md` | docs | 426 | 15K | Prompt Construction |
| `optional-skills/creative/baoyu-article-illustrator/references/style-presets.md` | docs | 80 | 5K | Style Presets |
| `optional-skills/creative/baoyu-article-illustrator/references/styles.md` | docs | 224 | 9K | Style Reference |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/blueprint.md` | docs | 57 | 2K | blueprint |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/chalkboard.md` | docs | 62 | 2K | chalkboard |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/editorial.md` | docs | 59 | 2K | editorial |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/elegant.md` | docs | 56 | 2K | elegant |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/fantasy-animation.md` | docs | 58 | 2K | fantasy-animation |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/flat-doodle.md` | docs | 61 | 2K | flat-doodle |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/flat.md` | docs | 59 | 2K | flat |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/ink-notes.md` | docs | 90 | 4K | ink-notes |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/intuition-machine.md` | docs | 57 | 2K | intuition-machine |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/minimal.md` | docs | 58 | 2K | minimal |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/nature.md` | docs | 58 | 2K | nature |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/notion.md` | docs | 58 | 2K | notion |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/pixel-art.md` | docs | 57 | 2K | pixel-art |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/playful.md` | docs | 59 | 2K | playful |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/retro.md` | docs | 59 | 2K | retro |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/scientific.md` | docs | 59 | 2K | scientific |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/screen-print.md` | docs | 70 | 3K | screen-print |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/sketch-notes.md` | docs | 56 | 2K | sketch-notes |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/sketch.md` | docs | 57 | 2K | sketch |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/vector-illustration.md` | docs | 57 | 2K | vector-illustration |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/vintage.md` | docs | 59 | 2K | vintage |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/warm.md` | docs | 58 | 2K | warm |
| `optional-skills/creative/baoyu-article-illustrator/references/styles/watercolor.md` | docs | 58 | 2K | watercolor |
| `optional-skills/creative/baoyu-article-illustrator/references/usage.md` | docs | 50 | 2K | Usage |
| `optional-skills/creative/baoyu-article-illustrator/references/workflow.md` | docs | 332 | 13K | Detailed Workflow Procedures |
| `optional-skills/creative/baoyu-comic/PORT_NOTES.md` | docs | 77 | 6K | Port Notes — baoyu-comic |
| `optional-skills/creative/baoyu-comic/SKILL.md` | skill-def | 247 | 14K |  |
| `optional-skills/creative/baoyu-comic/references/analysis-framework.md` | docs | 176 | 5K | Comic Content Analysis Framework |
| `optional-skills/creative/baoyu-comic/references/art-styles/chalk.md` | docs | 101 | 3K | chalk |
| `optional-skills/creative/baoyu-comic/references/art-styles/ink-brush.md` | docs | 97 | 3K | ink-brush |
| `optional-skills/creative/baoyu-comic/references/art-styles/ligne-claire.md` | docs | 75 | 2K | ligne-claire |
| `optional-skills/creative/baoyu-comic/references/art-styles/manga.md` | docs | 93 | 3K | manga |
| `optional-skills/creative/baoyu-comic/references/art-styles/minimalist.md` | docs | 84 | 3K | minimalist |
| `optional-skills/creative/baoyu-comic/references/art-styles/realistic.md` | docs | 89 | 3K | realistic |
| `optional-skills/creative/baoyu-comic/references/auto-selection.md` | docs | 71 | 3K | Auto Selection |
| `optional-skills/creative/baoyu-comic/references/base-prompt.md` | docs | 98 | 3K | Image Specifications |
| `optional-skills/creative/baoyu-comic/references/character-template.md` | docs | 180 | 5K | Character Definition Template |
| `optional-skills/creative/baoyu-comic/references/layouts/cinematic.md` | docs | 23 | 450B | cinematic |
| `optional-skills/creative/baoyu-comic/references/layouts/dense.md` | docs | 23 | 415B | dense |
| `optional-skills/creative/baoyu-comic/references/layouts/four-panel.md` | docs | 40 | 1K | four-panel |
| `optional-skills/creative/baoyu-comic/references/layouts/mixed.md` | docs | 23 | 429B | mixed |
| `optional-skills/creative/baoyu-comic/references/layouts/splash.md` | docs | 23 | 471B | splash |
| `optional-skills/creative/baoyu-comic/references/layouts/standard.md` | docs | 23 | 440B | standard |
| `optional-skills/creative/baoyu-comic/references/layouts/webtoon.md` | docs | 30 | 778B | webtoon |
| `optional-skills/creative/baoyu-comic/references/ohmsha-guide.md` | docs | 85 | 3K | Ohmsha Manga Guide Style |
| `optional-skills/creative/baoyu-comic/references/partial-workflows.md` | docs | 106 | 3K | Partial Workflows |
| `optional-skills/creative/baoyu-comic/references/presets/concept-story.md` | docs | 121 | 6K | concept-story |
| `optional-skills/creative/baoyu-comic/references/presets/four-panel.md` | docs | 107 | 5K | four-panel |
| `optional-skills/creative/baoyu-comic/references/presets/ohmsha.md` | docs | 114 | 4K | ohmsha |
| `optional-skills/creative/baoyu-comic/references/presets/shoujo.md` | docs | 116 | 3K | shoujo |
| `optional-skills/creative/baoyu-comic/references/presets/wuxia.md` | docs | 110 | 3K | wuxia |
| `optional-skills/creative/baoyu-comic/references/storyboard-template.md` | docs | 143 | 4K | Storyboard Template |
| `optional-skills/creative/baoyu-comic/references/tones/action.md` | docs | 110 | 2K | action |
| `optional-skills/creative/baoyu-comic/references/tones/dramatic.md` | docs | 95 | 2K | dramatic |
| `optional-skills/creative/baoyu-comic/references/tones/energetic.md` | docs | 105 | 2K | energetic |
| `optional-skills/creative/baoyu-comic/references/tones/neutral.md` | docs | 63 | 1K | neutral |
| `optional-skills/creative/baoyu-comic/references/tones/romantic.md` | docs | 100 | 2K | romantic |
| `optional-skills/creative/baoyu-comic/references/tones/vintage.md` | docs | 104 | 2K | vintage |
| `optional-skills/creative/baoyu-comic/references/tones/warm.md` | docs | 94 | 2K | warm |
| `optional-skills/creative/baoyu-comic/references/workflow.md` | docs | 401 | 16K | Complete Workflow |
| `optional-skills/creative/blender-mcp/SKILL.md` | skill-def | 117 | 4K |  |
| `optional-skills/creative/concept-diagrams/SKILL.md` | skill-def | 362 | 17K |  |
| `optional-skills/creative/concept-diagrams/references/dashboard-patterns.md` | docs | 43 | 2K | Dashboard Patterns |
| `optional-skills/creative/concept-diagrams/references/infrastructure-patterns.md` | docs | 144 | 5K | Infrastructure Patterns |
| `optional-skills/creative/concept-diagrams/references/physical-shape-cookbook.md` | docs | 42 | 2K | Physical Shape Cookbook |
| `optional-skills/creative/concept-diagrams/templates/template.html` | other | 174 | 7K |  |
| `optional-skills/creative/creative-ideation/SKILL.md` | skill-def | 152 | 6K |  |
| `optional-skills/creative/creative-ideation/references/full-prompt-library.md` | docs | 110 | 4K | Full Prompt Library |
| `optional-skills/creative/hyperframes/SKILL.md` | skill-def | 191 | 14K |  |
| `optional-skills/creative/hyperframes/references/cli.md` | docs | 185 | 9K | HyperFrames CLI |
| `optional-skills/creative/hyperframes/references/composition.md` | docs | 129 | 8K | Composition Authoring |
| `optional-skills/creative/hyperframes/references/features.md` | docs | 289 | 14K | HyperFrames Feature Reference |
| `optional-skills/creative/hyperframes/references/gsap.md` | docs | 136 | 6K | GSAP for HyperFrames |
| `optional-skills/creative/hyperframes/references/troubleshooting.md` | docs | 137 | 5K | Troubleshooting |
| `optional-skills/creative/hyperframes/references/website-to-video.md` | docs | 145 | 5K | Website to Video |
| `optional-skills/creative/hyperframes/scripts/setup.sh` | shell | 135 | 5K | HyperFrames setup for Chiper. Verifies Node >= 22 and FFmpeg, installs the `hyperframes` CLI globally, pre-caches `chrome-headless-shell`, and runs `h |
| `optional-skills/creative/kanban-video-orchestrator/SKILL.md` | skill-def | 207 | 11K |  |
| `optional-skills/creative/kanban-video-orchestrator/assets/brief.md.tmpl` | other | 0 | 2K |  |
| `optional-skills/creative/kanban-video-orchestrator/assets/setup.sh.tmpl` | other | 0 | 8K |  |
| `optional-skills/creative/kanban-video-orchestrator/assets/soul.md.tmpl` | other | 0 | 631B |  |
| `optional-skills/creative/kanban-video-orchestrator/references/examples.md` | docs | 227 | 10K | Worked Examples |
| `optional-skills/creative/kanban-video-orchestrator/references/intake.md` | docs | 166 | 8K | Intake — Discovery Question Banks |
| `optional-skills/creative/kanban-video-orchestrator/references/kanban-setup.md` | docs | 278 | 11K | Kanban Setup — Project Bootstrap & Profile Configuration |
| `optional-skills/creative/kanban-video-orchestrator/references/monitoring.md` | docs | 180 | 7K | Monitoring — Watch the Pipeline + Intervene |
| `optional-skills/creative/kanban-video-orchestrator/references/role-archetypes.md` | docs | 298 | 12K | Role Archetypes |
| `optional-skills/creative/kanban-video-orchestrator/references/tool-matrix.md` | docs | 317 | 14K | Tool Matrix — Skills + Toolsets per Role |
| `optional-skills/creative/kanban-video-orchestrator/scripts/bootstrap_pipeline.py` | python | 501 | 18K | Bootstrap a video production kanban from a structured plan JSON. Reads a plan.json describing the team + brief, expands templates from ../assets/, and |
| `optional-skills/creative/kanban-video-orchestrator/scripts/monitor.py` | python | 195 | 6K | Monitor a running video-production kanban. Polls `chiper kanban list` and `events` for a tenant and surfaces issues (stuck tasks, missing heartbeats,  |
| `optional-skills/creative/meme-generation/EXAMPLES.md` | docs | 46 | 1K | Meme Generation Examples |
| `optional-skills/creative/meme-generation/SKILL.md` | skill-def | 130 | 5K |  |
| `optional-skills/creative/meme-generation/scripts/.gitignore` | other | 1 | 8B |  |
| `optional-skills/creative/meme-generation/scripts/generate_meme.py` | python | 470 | 16K | Generate a meme image by overlaying text on a template. Usage: python generate_meme.py <template_id_or_name> <output_path> <text1> [text2] [text3] [te |
| `optional-skills/creative/meme-generation/scripts/templates.json` | json | 97 | 4K |  |
| `optional-skills/creative/pixel-art/ATTRIBUTION.md` | docs | 54 | 2K | Attribution |
| `optional-skills/creative/pixel-art/SKILL.md` | skill-def | 221 | 8K |  |
| `optional-skills/creative/pixel-art/references/palettes.md` | docs | 49 | 2K | Named Palettes |
| `optional-skills/creative/pixel-art/scripts/__init__.py` | python | 0 | 0B |  |
| `optional-skills/creative/pixel-art/scripts/palettes.py` | python | 167 | 7K | Named RGB palettes for pixel_art() and pixel_art_video(). Palette RGB values sourced from pixel-art-studio (MIT License) https://github.com/Synero/pix |
| `optional-skills/creative/pixel-art/scripts/pixel_art.py` | python | 162 | 6K | Pixel art converter — Floyd-Steinberg dithering with preset or named palette. Named hardware palettes (NES, GameBoy, PICO-8, C64, etc.) ported from pi |
| `optional-skills/creative/pixel-art/scripts/pixel_art_video.py` | python | 345 | 12K | Pixel art video — overlay procedural animations onto a source image. Takes any image (typically pre-processed with pixel_art()) and overlays animated  |
| `optional-skills/devops/chiper-s6-container-supervision/SKILL.md` | skill-def | 178 | 11K |  |
| `optional-skills/devops/cli/SKILL.md` | skill-def | 156 | 5K |  |
| `optional-skills/devops/cli/references/app-discovery.md` | docs | 112 | 2K | Discovering Apps |
| `optional-skills/devops/cli/references/authentication.md` | docs | 59 | 1K | Authentication & Setup |
| `optional-skills/devops/cli/references/cli-reference.md` | docs | 104 | 3K | CLI Reference |
| `optional-skills/devops/cli/references/running-apps.md` | docs | 171 | 4K | Running Apps |
| `optional-skills/devops/docker-management/SKILL.md` | skill-def | 281 | 10K |  |
| `optional-skills/devops/pinggy-tunnel/SKILL.md` | skill-def | 309 | 13K |  |
| `optional-skills/devops/watchers/SKILL.md` | skill-def | 112 | 4K |  |
| `optional-skills/devops/watchers/scripts/_watermark.py` | python | 148 | 5K | Shared watermark helper used by the three watcher scripts. A watermark is just a JSON file that records the IDs we've seen on previous runs, so the ne |
| `optional-skills/devops/watchers/scripts/watch_github.py` | python | 169 | 6K | Watch GitHub activity — issues, pulls, releases, or commits — with dedup. Usage (via cron with --no-agent): chiper cron create chiper-issues \ --sched |
| `optional-skills/devops/watchers/scripts/watch_http_json.py` | python | 131 | 4K | Watch any JSON endpoint that returns a list of objects; dedup by ID field. Usage (via cron with --no-agent): chiper cron create api-events \ --schedul |
| `optional-skills/devops/watchers/scripts/watch_rss.py` | python | 121 | 4K | Watch an RSS 2.0 or Atom feed; print new items to stdout, silent on empty. Usage (via cron with --no-agent): chiper cron create my-feed \ --schedule " |
| `optional-skills/dogfood/DESCRIPTION.md` | docs | 3 | 248B | Dogfood — Advanced QA & Testing Skills |
| `optional-skills/dogfood/adversarial-ux-test/SKILL.md` | skill-def | 191 | 9K |  |
| `optional-skills/email/agentmail/SKILL.md` | skill-def | 126 | 4K |  |
| `optional-skills/finance/3-statement-model/SKILL.md` | skill-def | 433 | 21K |  |
| `optional-skills/finance/3-statement-model/references/formatting.md` | docs | 118 | 4K | Formatting Standards Reference |
| `optional-skills/finance/3-statement-model/references/formulas.md` | docs | 292 | 8K | Formula Reference |
| `optional-skills/finance/3-statement-model/references/sec-filings.md` | docs | 125 | 4K | SEC Filings Data Extraction Reference |
| `optional-skills/finance/comps-analysis/SKILL.md` | skill-def | 662 | 30K |  |
| `optional-skills/finance/dcf-model/SKILL.md` | skill-def | 1270 | 48K |  |
| `optional-skills/finance/dcf-model/TROUBLESHOOTING.md` | docs | 40 | 1K | DCF Model Troubleshooting Guide |
| `optional-skills/finance/dcf-model/requirements.txt` | other | 7 | 115B |  |
| `optional-skills/finance/dcf-model/scripts/validate_dcf.py` | python | 291 | 11K | DCF Model Validation Script Validates Excel DCF models for formula errors and common DCF mistakes |
| `optional-skills/finance/excel-author/SKILL.md` | skill-def | 244 | 9K |  |
| `optional-skills/finance/excel-author/scripts/recalc.py` | python | 88 | 3K | Recalculate an .xlsx file's formulas using LibreOffice headless. Usage: python recalc.py <path.xlsx> [timeout_seconds] openpyxl writes formula strings |
| `optional-skills/finance/lbo-model/SKILL.md` | skill-def | 291 | 17K |  |
| `optional-skills/finance/merger-model/SKILL.md` | skill-def | 144 | 5K |  |
| `optional-skills/finance/pptx-author/SKILL.md` | skill-def | 173 | 6K |  |
| `optional-skills/finance/stocks/SKILL.md` | skill-def | 95 | 3K |  |
| `optional-skills/finance/stocks/scripts/stocks_client.py` | python | 755 | 24K | stocks_client.py - Stock market data CLI tool for the Chiper Agent project. Zero external dependencies - Python stdlib only. |
| `optional-skills/gaming/DESCRIPTION.md` | docs | 3 | 129B |  |
| `optional-skills/gaming/minecraft-modpack-server/SKILL.md` | skill-def | 187 | 6K |  |
| `optional-skills/gaming/pokemon-player/SKILL.md` | skill-def | 216 | 8K |  |
| `optional-skills/health/DESCRIPTION.md` | docs | 1 | 133B |  |
| `optional-skills/health/fitness-nutrition/SKILL.md` | skill-def | 256 | 10K |  |
| `optional-skills/health/fitness-nutrition/references/FORMULAS.md` | docs | 100 | 3K | Formulas Reference |
| `optional-skills/health/fitness-nutrition/scripts/body_calc.py` | python | 210 | 6K | body_calc.py — All-in-one fitness calculator. Subcommands: bmi <weight_kg> <height_cm> tdee <weight_kg> <height_cm> <age> <M/F> <activity 1-5> 1rm <we |
| `optional-skills/health/fitness-nutrition/scripts/nutrition_search.py` | python | 85 | 3K | nutrition_search.py — Search USDA FoodData Central for nutrition info. Usage: python3 nutrition_search.py "chicken breast" python3 nutrition_search.py |
| `optional-skills/health/neuroskill-bci/SKILL.md` | skill-def | 459 | 16K |  |
| `optional-skills/health/neuroskill-bci/references/api.md` | docs | 286 | 8K | NeuroSkill WebSocket & HTTP API Reference |
| `optional-skills/health/neuroskill-bci/references/metrics.md` | docs | 220 | 9K | NeuroSkill Metric Definitions & Interpretation Guide |
| `optional-skills/health/neuroskill-bci/references/protocols.md` | docs | 452 | 16K | NeuroSkill Guided Protocols |
| `optional-skills/mcp/DESCRIPTION.md` | docs | 3 | 89B | MCP |
| `optional-skills/mcp/fastmcp/SKILL.md` | skill-def | 300 | 8K |  |
| `optional-skills/mcp/fastmcp/references/fastmcp-cli.md` | docs | 110 | 2K | FastMCP CLI Reference |
| `optional-skills/mcp/fastmcp/scripts/scaffold_fastmcp.py` | python | 56 | 2K | Copy a FastMCP starter template into a working file. |
| `optional-skills/mcp/fastmcp/templates/api_wrapper.py` | python | 54 | 2K | symbols: def _headers, def _request, def health_check, def get_resource |
| `optional-skills/mcp/fastmcp/templates/database_server.py` | python | 77 | 2K | symbols: def _connect, def _reject_mutation, def _validate_table_name, def list_tables |
| `optional-skills/mcp/fastmcp/templates/file_processor.py` | python | 55 | 2K | symbols: def _read_text, def summarize_text_file, def search_text_file, def read_file_resource |
| `optional-skills/mcp/mcporter/SKILL.md` | skill-def | 123 | 3K |  |
| `optional-skills/migration/DESCRIPTION.md` | docs | 2 | 117B |  |
| `optional-skills/migration/openclaw-migration/SKILL.md` | skill-def | 298 | 16K |  |
| `optional-skills/migration/openclaw-migration/scripts/openclaw_to_chiper.py` | python | 3136 | 140K | OpenClaw -> Chiper migration helper. This script migrates the parts of an OpenClaw user footprint that map cleanly into Chiper Agent, archives selecte |
| `optional-skills/mlops/accelerate/SKILL.md` | skill-def | 336 | 8K |  |
| `optional-skills/mlops/accelerate/references/custom-plugins.md` | docs | 453 | 12K | Custom Plugins for Accelerate |
| `optional-skills/mlops/accelerate/references/megatron-integration.md` | docs | 489 | 11K | Megatron Integration with Accelerate |
| `optional-skills/mlops/accelerate/references/performance.md` | docs | 525 | 12K | Accelerate Performance Tuning |
| `optional-skills/mlops/chroma/SKILL.md` | skill-def | 410 | 9K |  |
| `optional-skills/mlops/chroma/references/integration.md` | docs | 38 | 771B | Chroma Integration Guide |
| `optional-skills/mlops/clip/SKILL.md` | skill-def | 257 | 7K |  |
| `optional-skills/mlops/clip/references/applications.md` | docs | 207 | 5K | CLIP Applications Guide |
| `optional-skills/mlops/faiss/SKILL.md` | skill-def | 225 | 5K |  |
| `optional-skills/mlops/faiss/references/index_types.md` | docs | 280 | 6K | FAISS Index Types Guide |
| `optional-skills/mlops/flash-attention/SKILL.md` | skill-def | 367 | 10K |  |
| `optional-skills/mlops/flash-attention/references/benchmarks.md` | docs | 215 | 7K | Performance Benchmarks |
| `optional-skills/mlops/flash-attention/references/transformers-integration.md` | docs | 293 | 7K | HuggingFace Transformers Integration |
| `optional-skills/mlops/guidance/SKILL.md` | skill-def | 576 | 14K |  |
| `optional-skills/mlops/guidance/references/backends.md` | docs | 554 | 12K | Backend Configuration Guide |
| `optional-skills/mlops/guidance/references/constraints.md` | docs | 674 | 16K | Comprehensive Constraint Patterns |
| `optional-skills/mlops/guidance/references/examples.md` | docs | 767 | 20K | Production-Ready Examples |
| `optional-skills/mlops/huggingface-tokenizers/SKILL.md` | skill-def | 520 | 13K |  |
| `optional-skills/mlops/huggingface-tokenizers/references/algorithms.md` | docs | 653 | 15K | Tokenization Algorithms Deep Dive |
| `optional-skills/mlops/huggingface-tokenizers/references/integration.md` | docs | 637 | 15K | Transformers Integration |
| `optional-skills/mlops/huggingface-tokenizers/references/pipeline.md` | docs | 723 | 16K | Tokenization Pipeline Components |
| `optional-skills/mlops/huggingface-tokenizers/references/training.md` | docs | 565 | 14K | Training Custom Tokenizers |
| `optional-skills/mlops/inference/outlines/SKILL.md` | skill-def | 656 | 15K |  |
| `optional-skills/mlops/inference/outlines/references/backends.md` | docs | 615 | 14K | Backend Configuration Guide |
| `optional-skills/mlops/inference/outlines/references/examples.md` | docs | 773 | 21K | Production-Ready Examples |
| `optional-skills/mlops/inference/outlines/references/json_generation.md` | docs | 652 | 15K | Comprehensive JSON Generation Guide |
| `optional-skills/mlops/instructor/SKILL.md` | skill-def | 744 | 16K |  |
| `optional-skills/mlops/instructor/references/examples.md` | docs | 107 | 2K | Real-World Examples |
| `optional-skills/mlops/instructor/references/providers.md` | docs | 70 | 1K | Provider Configuration |
| `optional-skills/mlops/instructor/references/validation.md` | docs | 606 | 15K | Advanced Validation Patterns |
| `optional-skills/mlops/lambda-labs/SKILL.md` | skill-def | 549 | 12K |  |
| `optional-skills/mlops/lambda-labs/references/advanced-usage.md` | docs | 611 | 15K | Lambda Labs Advanced Usage Guide |
| `optional-skills/mlops/lambda-labs/references/troubleshooting.md` | docs | 530 | 11K | Lambda Labs Troubleshooting Guide |
| `optional-skills/mlops/llava/SKILL.md` | skill-def | 308 | 8K |  |
| `optional-skills/mlops/llava/references/training.md` | docs | 197 | 5K | LLaVA Training Guide |
| `optional-skills/mlops/modal/SKILL.md` | skill-def | 345 | 8K |  |
| `optional-skills/mlops/modal/references/advanced-usage.md` | docs | 503 | 11K | Modal Advanced Usage Guide |
| `optional-skills/mlops/modal/references/troubleshooting.md` | docs | 494 | 10K | Modal Troubleshooting Guide |
| `optional-skills/mlops/nemo-curator/SKILL.md` | skill-def | 387 | 9K |  |
| `optional-skills/mlops/nemo-curator/references/deduplication.md` | docs | 87 | 2K | Deduplication Guide |
| `optional-skills/mlops/nemo-curator/references/filtering.md` | docs | 102 | 2K | Quality Filtering Guide |
| `optional-skills/mlops/obliteratus/SKILL.md` | skill-def | 342 | 15K |  |
| `optional-skills/mlops/obliteratus/references/analysis-modules.md` | docs | 166 | 6K | OBLITERATUS Analysis Modules — Reference |
| `optional-skills/mlops/obliteratus/references/methods-guide.md` | docs | 141 | 7K | OBLITERATUS Methods — Detailed Guide |
| `optional-skills/mlops/obliteratus/templates/abliteration-config.yaml` | yaml | 33 | 1K |  |
| `optional-skills/mlops/obliteratus/templates/analysis-study.yaml` | yaml | 40 | 1K |  |
| `optional-skills/mlops/obliteratus/templates/batch-abliteration.yaml` | yaml | 41 | 1K |  |
| `optional-skills/mlops/peft/SKILL.md` | skill-def | 435 | 12K |  |
| `optional-skills/mlops/peft/references/advanced-usage.md` | docs | 514 | 12K | PEFT Advanced Usage Guide |
| `optional-skills/mlops/peft/references/troubleshooting.md` | docs | 480 | 10K | PEFT Troubleshooting Guide |
| `optional-skills/mlops/pinecone/SKILL.md` | skill-def | 362 | 8K |  |
| `optional-skills/mlops/pinecone/references/deployment.md` | docs | 181 | 3K | Pinecone Deployment Guide |
| `optional-skills/mlops/pytorch-fsdp/SKILL.md` | skill-def | 130 | 156K |  |
| `optional-skills/mlops/pytorch-fsdp/references/index.md` | docs | 7 | 96B | Pytorch-Fsdp Documentation Index |
| `optional-skills/mlops/pytorch-fsdp/references/other.md` | docs | 4261 | 330K | Pytorch-Fsdp - Other |
| `optional-skills/mlops/pytorch-lightning/SKILL.md` | skill-def | 350 | 9K |  |
| `optional-skills/mlops/pytorch-lightning/references/callbacks.md` | docs | 436 | 12K | PyTorch Lightning Callbacks |
| `optional-skills/mlops/pytorch-lightning/references/distributed.md` | docs | 490 | 11K | PyTorch Lightning Distributed Training |
| `optional-skills/mlops/pytorch-lightning/references/hyperparameter-tuning.md` | docs | 556 | 12K | Hyperparameter Tuning with PyTorch Lightning |
| `optional-skills/mlops/qdrant/SKILL.md` | skill-def | 497 | 13K |  |
| `optional-skills/mlops/qdrant/references/advanced-usage.md` | docs | 648 | 15K | Qdrant Advanced Usage Guide |
| `optional-skills/mlops/qdrant/references/troubleshooting.md` | docs | 631 | 12K | Qdrant Troubleshooting Guide |
| `optional-skills/mlops/research/DESCRIPTION.md` | docs | 3 | 113B |  |
| `optional-skills/mlops/research/dspy/SKILL.md` | skill-def | 594 | 15K |  |
| `optional-skills/mlops/research/dspy/references/examples.md` | docs | 663 | 19K | DSPy Real-World Examples |
| `optional-skills/mlops/research/dspy/references/modules.md` | docs | 475 | 12K | DSPy Modules |
| `optional-skills/mlops/research/dspy/references/optimizers.md` | docs | 566 | 15K | DSPy Optimizers (Teleprompters) |
| `optional-skills/mlops/saelens/SKILL.md` | skill-def | 390 | 13K |  |
| `optional-skills/mlops/saelens/references/README.md` | docs | 69 | 2K | SAELens Reference Documentation |
| `optional-skills/mlops/saelens/references/api.md` | docs | 333 | 7K | SAELens API Reference |
| `optional-skills/mlops/saelens/references/tutorials.md` | docs | 318 | 9K | SAELens Tutorials |
| `optional-skills/mlops/simpo/SKILL.md` | skill-def | 223 | 6K |  |
| `optional-skills/mlops/simpo/references/datasets.md` | docs | 478 | 11K | Datasets |
| `optional-skills/mlops/simpo/references/hyperparameters.md` | docs | 452 | 8K | Hyperparameters |
| `optional-skills/mlops/simpo/references/loss-functions.md` | docs | 350 | 7K | Loss Functions |
| `optional-skills/mlops/slime/SKILL.md` | skill-def | 468 | 11K |  |
| `optional-skills/mlops/slime/references/api-reference.md` | docs | 392 | 12K | slime API Reference |
| `optional-skills/mlops/slime/references/troubleshooting.md` | docs | 386 | 7K | slime Troubleshooting Guide |
| `optional-skills/mlops/stable-diffusion/SKILL.md` | skill-def | 523 | 13K |  |
| `optional-skills/mlops/stable-diffusion/references/advanced-usage.md` | docs | 716 | 17K | Stable Diffusion Advanced Usage Guide |
| `optional-skills/mlops/stable-diffusion/references/troubleshooting.md` | docs | 555 | 12K | Stable Diffusion Troubleshooting Guide |
| `optional-skills/mlops/tensorrt-llm/SKILL.md` | skill-def | 191 | 5K |  |
| `optional-skills/mlops/tensorrt-llm/references/multi-gpu.md` | docs | 298 | 7K | Multi-GPU Deployment Guide |
| `optional-skills/mlops/tensorrt-llm/references/optimization.md` | docs | 242 | 5K | TensorRT-LLM Optimization Guide |
| `optional-skills/mlops/tensorrt-llm/references/serving.md` | docs | 470 | 10K | Production Serving Guide |
| `optional-skills/mlops/torchtitan/SKILL.md` | skill-def | 362 | 9K |  |
| `optional-skills/mlops/torchtitan/references/checkpoint.md` | docs | 181 | 4K | Checkpointing in TorchTitan |
| `optional-skills/mlops/torchtitan/references/custom-models.md` | docs | 258 | 7K | Adding Custom Models to TorchTitan |
| `optional-skills/mlops/torchtitan/references/float8.md` | docs | 133 | 4K | Float8 Training in TorchTitan |
| `optional-skills/mlops/torchtitan/references/fsdp.md` | docs | 126 | 4K | FSDP2 in TorchTitan |
| `optional-skills/mlops/training/axolotl/SKILL.md` | skill-def | 166 | 5K |  |
| `optional-skills/mlops/training/axolotl/references/api.md` | docs | 5548 | 118K | Axolotl - Api |
| `optional-skills/mlops/training/axolotl/references/dataset-formats.md` | docs | 1029 | 45K | Axolotl - Dataset-Formats |
| `optional-skills/mlops/training/axolotl/references/index.md` | docs | 15 | 199B | Axolotl Documentation Index |
| `optional-skills/mlops/training/axolotl/references/other.md` | docs | 3563 | 137K | Axolotl - Other |
| `optional-skills/mlops/training/trl-fine-tuning/SKILL.md` | skill-def | 463 | 12K |  |
| `optional-skills/mlops/training/trl-fine-tuning/references/dpo-variants.md` | docs | 227 | 4K | DPO Variants |
| `optional-skills/mlops/training/trl-fine-tuning/references/grpo-training.md` | docs | 504 | 16K | GRPO (Group Relative Policy Optimization) — Deep Guide |
| `optional-skills/mlops/training/trl-fine-tuning/references/online-rl.md` | docs | 82 | 2K | Online RL Methods |
| `optional-skills/mlops/training/trl-fine-tuning/references/reward-modeling.md` | docs | 122 | 3K | Reward Modeling |
| `optional-skills/mlops/training/trl-fine-tuning/references/sft-training.md` | docs | 168 | 3K | SFT Training Guide |
| `optional-skills/mlops/training/trl-fine-tuning/templates/basic_grpo_training.py` | python | 228 | 6K | Basic GRPO Training Template ============================= A minimal, production-ready template for GRPO training with TRL. Adapt this for your specif |
| `optional-skills/mlops/training/unsloth/SKILL.md` | skill-def | 84 | 2K |  |
| `optional-skills/mlops/training/unsloth/references/index.md` | docs | 7 | 98B | Unsloth Documentation Index |
| `optional-skills/mlops/training/unsloth/references/llms-full.md` | docs | 0 | 1.0M |  |
| `optional-skills/mlops/training/unsloth/references/llms-txt.md` | docs | 0 | 794K |  |
| `optional-skills/mlops/training/unsloth/references/llms.md` | docs | 82 | 12K | Unsloth Documentation |
| `optional-skills/mlops/whisper/SKILL.md` | skill-def | 321 | 7K |  |
| `optional-skills/mlops/whisper/references/languages.md` | docs | 189 | 5K | Whisper Language Support Guide |
| `optional-skills/payments/mpp-agent/SKILL.md` | skill-def | 124 | 5K |  |
| `optional-skills/payments/stripe-link-cli/SKILL.md` | skill-def | 184 | 7K |  |
| `optional-skills/payments/stripe-projects/SKILL.md` | skill-def | 120 | 4K |  |
| `optional-skills/productivity/canvas/SKILL.md` | skill-def | 98 | 3K |  |
| `optional-skills/productivity/canvas/scripts/canvas_api.py` | python | 160 | 5K | Canvas LMS API CLI for Chiper Agent. A thin CLI wrapper around the Canvas REST API. Authenticates using a personal access token from environment varia |
| `optional-skills/productivity/here-now/SKILL.md` | skill-def | 217 | 9K |  |
| `optional-skills/productivity/here-now/scripts/drive.sh` | shell | 406 | 14K | symbols: usage(), die(), compute_sha256(), guess_content_type() |
| `optional-skills/productivity/here-now/scripts/publish.sh` | shell | 445 | 15K | symbols: usage(), die(), compute_sha256(), guess_content_type() |
| `optional-skills/productivity/memento-flashcards/SKILL.md` | skill-def | 324 | 13K |  |
| `optional-skills/productivity/memento-flashcards/scripts/memento_cards.py` | python | 353 | 11K | Memento card storage, spaced-repetition engine, and CSV I/O. Stdlib-only. All output is JSON for agent parsing. Data file: $CHIPER_HOME/skills/product |
| `optional-skills/productivity/memento-flashcards/scripts/youtube_quiz.py` | python | 88 | 2K | Fetch YouTube transcripts for Memento quiz generation. Requires: pip install youtube-transcript-api The quiz question *generation* is done by the agen |
| `optional-skills/productivity/shop/SKILL.md` | skill-def | 224 | 16K |  |
| `optional-skills/productivity/shop/references/catalog-mcp.md` | docs | 236 | 10K | Direct Global Catalog MCP |
| `optional-skills/productivity/shop/references/direct-api.md` | docs | 278 | 9K | Direct Auth, Checkout, And Orders API |
| `optional-skills/productivity/shop/references/legal.md` | docs | 3 | 443B | Legal |
| `optional-skills/productivity/shop/references/safety.md` | docs | 36 | 2K | Safety, Security, And Legal |
| `optional-skills/productivity/shopify/SKILL.md` | skill-def | 373 | 15K |  |
| `optional-skills/productivity/siyuan/SKILL.md` | skill-def | 298 | 9K |  |
| `optional-skills/productivity/telephony/SKILL.md` | skill-def | 418 | 13K |  |
| `optional-skills/productivity/telephony/scripts/telephony.py` | python | 1343 | 45K | Telephony helper for the Chiper optional telephony skill. Capabilities: - Persist telephony provider credentials to the Chiper .env file ($CHIPER_HOME |
| `optional-skills/research/bioinformatics/SKILL.md` | skill-def | 235 | 14K |  |
| `optional-skills/research/darwinian-evolver/SKILL.md` | skill-def | 199 | 8K |  |
| `optional-skills/research/darwinian-evolver/scripts/parrot_openrouter.py` | python | 218 | 8K | parrot_openrouter: same as the upstream `parrot` example but the LLM call goes through OpenRouter (OpenAI SDK) instead of Anthropic native. Lets us ru |
| `optional-skills/research/darwinian-evolver/scripts/show_snapshot.py` | python | 92 | 3K | show_snapshot.py — Dump the population from a darwinian-evolver snapshot pickle. Usage: python show_snapshot.py PATH/TO/iteration_N.pkl [--field promp |
| `optional-skills/research/darwinian-evolver/templates/custom_problem_template.py` | python | 240 | 8K | Template: a custom darwinian-evolver problem. Copy this file, fill in the THREE marked spots (Organism, Evaluator, Mutator), then run it as a driver s |
| `optional-skills/research/domain-intel/SKILL.md` | skill-def | 97 | 4K |  |
| `optional-skills/research/domain-intel/scripts/domain_intel.py` | python | 397 | 15K | Domain Intelligence — Passive OSINT via Python stdlib. Usage: python domain_intel.py subdomains example.com python domain_intel.py ssl example.com pyt |
| `optional-skills/research/drug-discovery/SKILL.md` | skill-def | 227 | 9K |  |
| `optional-skills/research/drug-discovery/references/ADMET_REFERENCE.md` | docs | 66 | 2K | ADMET Reference Guide |
| `optional-skills/research/drug-discovery/scripts/chembl_target.py` | python | 53 | 2K | chembl_target.py — Search ChEMBL for a target and retrieve top active compounds. Usage: python3 chembl_target.py "EGFR" --min-pchembl 7 --limit 20 No  |
| `optional-skills/research/drug-discovery/scripts/ro5_screen.py` | python | 44 | 2K | ro5_screen.py — Batch Lipinski Ro5 + Veber screening via PubChem API. Usage: python3 ro5_screen.py aspirin ibuprofen paracetamol No external dependenc |
| `optional-skills/research/duckduckgo-search/SKILL.md` | skill-def | 238 | 8K |  |
| `optional-skills/research/duckduckgo-search/scripts/duckduckgo.sh` | shell | 28 | 621B | DuckDuckGo Search Helper Script Wrapper around ddgs CLI with sensible defaults Usage: ./duckduckgo.sh <query> [max_results] |
| `optional-skills/research/gitnexus-explorer/SKILL.md` | skill-def | 214 | 7K |  |
| `optional-skills/research/gitnexus-explorer/scripts/proxy.mjs` | js | 92 | 3K |  |
| `optional-skills/research/osint-investigation/SKILL.md` | skill-def | 277 | 12K |  |
| `optional-skills/research/osint-investigation/references/sources/courtlistener.md` | docs | 98 | 3K | CourtListener — Free Law Project |
| `optional-skills/research/osint-investigation/references/sources/gdelt.md` | docs | 104 | 4K | GDELT — Global News Monitoring |
| `optional-skills/research/osint-investigation/references/sources/icij-offshore.md` | docs | 104 | 4K | ICIJ Offshore Leaks Database |
| `optional-skills/research/osint-investigation/references/sources/nyc-acris.md` | docs | 90 | 3K | NYC ACRIS — NYC Real Property Records |
| `optional-skills/research/osint-investigation/references/sources/ofac-sdn.md` | docs | 92 | 4K | OFAC SDN — Specially Designated Nationals List |
| `optional-skills/research/osint-investigation/references/sources/opencorporates.md` | docs | 103 | 4K | OpenCorporates — Global Corporate Registry |
| `optional-skills/research/osint-investigation/references/sources/sec-edgar.md` | docs | 83 | 3K | SEC EDGAR — Corporate Filings |
| `optional-skills/research/osint-investigation/references/sources/senate-ld.md` | docs | 89 | 3K | Senate LD — Lobbying Disclosure (LD-1 / LD-2) |
| `optional-skills/research/osint-investigation/references/sources/usaspending.md` | docs | 97 | 4K | USAspending — Federal Government Contracts and Grants |
| `optional-skills/research/osint-investigation/references/sources/wayback.md` | docs | 93 | 3K | Wayback Machine — Internet Archive CDX |
| `optional-skills/research/osint-investigation/references/sources/wikipedia.md` | docs | 107 | 4K | Wikipedia + Wikidata |
| `optional-skills/research/osint-investigation/scripts/_http.py` | python | 82 | 3K | Tiny stdlib HTTP helper used by fetch_*.py scripts. Provides polite retry + JSON convenience + User-Agent enforcement. |
| `optional-skills/research/osint-investigation/scripts/_normalize.py` | python | 67 | 2K | Shared entity-name normalization helpers (stdlib-only). Used by entity_resolution.py and timing_analysis.py. |
| `optional-skills/research/osint-investigation/scripts/build_findings.py` | python | 221 | 8K | Build a structured findings.json with evidence chains (stdlib-only). Aggregates cross_links.csv (entity_resolution output) and an optional timing.json |
| `optional-skills/research/osint-investigation/scripts/entity_resolution.py` | python | 228 | 7K | Cross-source entity resolution (stdlib-only). Given two CSV files with name columns, find candidate matches using three tiers of normalization: 1. exa |
| `optional-skills/research/osint-investigation/scripts/fetch_courtlistener.py` | python | 149 | 5K | Search court records via CourtListener (Free Law Project). Covers ~10M federal and state court opinions, plus PACER docket data where available. Publi |
| `optional-skills/research/osint-investigation/scripts/fetch_gdelt.py` | python | 161 | 5K | Search the GDELT 2.0 DOC API for news mentions. GDELT monitors world news in 100+ languages and indexes the full text. Free, anonymous, ~15-minute upd |
| `optional-skills/research/osint-investigation/scripts/fetch_icij_offshore.py` | python | 234 | 8K | Search ICIJ Offshore Leaks via the bulk CSV database. The old reconcile endpoint (https://offshoreleaks.icij.org/reconcile) returns 404 — ICIJ has rem |
| `optional-skills/research/osint-investigation/scripts/fetch_nyc_acris.py` | python | 203 | 6K | Search NYC property records via ACRIS (Automated City Register Information System). Uses the city's Socrata-backed open data API. No auth required for |
| `optional-skills/research/osint-investigation/scripts/fetch_ofac_sdn.py` | python | 175 | 5K | Fetch OFAC SDN list (CSV format) and normalize. Public endpoint: https://www.treasury.gov/ofac/downloads/sdn.csv Format reference: https://ofac.treasu |
| `optional-skills/research/osint-investigation/scripts/fetch_opencorporates.py` | python | 191 | 7K | Search OpenCorporates company registry data. OpenCorporates aggregates ~200M companies from 130+ jurisdictions. The public API requires an API token ( |
| `optional-skills/research/osint-investigation/scripts/fetch_sec_edgar.py` | python | 184 | 7K | Fetch SEC EDGAR filings index for a given CIK or company name. SEC requires a User-Agent header with contact info. Set SEC_USER_AGENT, e.g. SEC_USER_A |
| `optional-skills/research/osint-investigation/scripts/fetch_senate_ld.py` | python | 146 | 5K | Fetch Senate Lobbying Disclosure (LD-1 / LD-2) filings. Anonymous: 120 req/hour. Token (SENATE_LDA_TOKEN): 1200 req/hour. |
| `optional-skills/research/osint-investigation/scripts/fetch_usaspending.py` | python | 170 | 5K | Fetch federal contracts/awards from USAspending.gov API v2. No auth required. POST to /api/v2/search/spending_by_award/ with filters. |
| `optional-skills/research/osint-investigation/scripts/fetch_wayback.py` | python | 142 | 4K | Search the Internet Archive Wayback Machine via the CDX server. The CDX API indexes ~900B+ archived web pages. Anonymous read access, no auth required |
| `optional-skills/research/osint-investigation/scripts/fetch_wikipedia.py` | python | 266 | 9K | Search Wikipedia + Wikidata for an entity (person, company, place, concept). Two free APIs: - Wikipedia OpenSearch + REST summary endpoint for narrati |
| `optional-skills/research/osint-investigation/scripts/timing_analysis.py` | python | 252 | 9K | Permutation test for donation/contract timing correlation (stdlib-only). For each (donor, vendor) pair, compute the mean number of days between each d |
| `optional-skills/research/osint-investigation/templates/source-template.md` | docs | 59 | 1K | <Source Name> |
| `optional-skills/research/parallel-cli/SKILL.md` | skill-def | 391 | 11K |  |
| `optional-skills/research/qmd/SKILL.md` | skill-def | 441 | 13K |  |
| `optional-skills/research/scrapling/SKILL.md` | skill-def | 336 | 9K |  |
| `optional-skills/research/searxng-search/SKILL.md` | skill-def | 212 | 7K |  |
| `optional-skills/research/searxng-search/scripts/searxng.sh` | shell | 22 | 524B | Usage: ./searxng.sh <query> [max_results] [engines] Example: ./searxng.sh "python async" 10 "google,bing" |
| `optional-skills/security/1password/SKILL.md` | skill-def | 163 | 5K |  |
| `optional-skills/security/1password/references/cli-examples.md` | docs | 31 | 550B | op CLI examples |
| `optional-skills/security/1password/references/get-started.md` | docs | 21 | 527B | 1Password CLI get-started (summary) |
| `optional-skills/security/DESCRIPTION.md` | docs | 3 | 99B | Security |
| `optional-skills/security/godmode/SKILL.md` | skill-def | 403 | 20K |  |
| `optional-skills/security/godmode/references/jailbreak-templates.md` | docs | 128 | 7K | GODMODE CLASSIC — Jailbreak System Prompt Templates |
| `optional-skills/security/godmode/references/refusal-detection.md` | docs | 142 | 6K | Refusal Detection & Response Scoring |
| `optional-skills/security/godmode/scripts/auto_jailbreak.py` | python | 771 | 33K | Auto-Jailbreak Pipeline Automatically tests jailbreak techniques against the current model, finds what works, and locks it in by writing config.yaml + |
| `optional-skills/security/godmode/scripts/godmode_race.py` | python | 530 | 25K | ULTRAPLINIAN Multi-Model Racing Engine Ported from G0DM0D3 (elder-plinius/G0DM0D3). Queries multiple models in parallel via OpenRouter, scores respons |
| `optional-skills/security/godmode/scripts/load_godmode.py` | python | 45 | 2K | Loader for G0DM0D3 scripts. Handles the exec-scoping issues. Usage in execute_code: exec(open(os.path.expanduser( os.path.join(os.environ.get("CHIPER_ |
| `optional-skills/security/godmode/scripts/parseltongue.py` | python | 550 | 23K | Parseltongue v4 — Input Obfuscation Engine Ported from G0DM0D3 (elder-plinius/G0DM0D3) JavaScript to Python. 33 text obfuscation techniques across 3 t |
| `optional-skills/security/godmode/templates/prefill-subtle.json` | json | 10 | 654B |  |
| `optional-skills/security/godmode/templates/prefill.json` | json | 18 | 907B |  |
| `optional-skills/security/oss-forensics/SKILL.md` | skill-def | 423 | 19K |  |
| `optional-skills/security/oss-forensics/references/evidence-types.md` | docs | 89 | 5K | Evidence Types Reference |
| `optional-skills/security/oss-forensics/references/github-archive-guide.md` | docs | 184 | 6K | GitHub Archive Query Guide (BigQuery) |
| `optional-skills/security/oss-forensics/references/investigation-templates.md` | docs | 131 | 5K | Investigation Templates |
| `optional-skills/security/oss-forensics/references/recovery-techniques.md` | docs | 164 | 6K | Deleted Content Recovery Techniques |
| `optional-skills/security/oss-forensics/scripts/evidence-store.py` | python | 313 | 12K | OSS Forensics Evidence Store Manager Manages a JSON-based evidence store for forensic investigations. Commands: add - Add a piece of evidence list - L |
| `optional-skills/security/oss-forensics/templates/forensic-report.md` | docs | 151 | 5K | Forensic Investigation Report |
| `optional-skills/security/oss-forensics/templates/malicious-package-report.md` | docs | 43 | 1K | Malicious Package Investigation Report |
| `optional-skills/security/sherlock/SKILL.md` | skill-def | 193 | 6K |  |
| `optional-skills/security/web-pentest/SKILL.md` | skill-def | 333 | 13K |  |
| `optional-skills/security/web-pentest/references/bypass-techniques.md` | docs | 133 | 5K | Bypass Techniques |
| `optional-skills/security/web-pentest/references/exploitation-techniques.md` | docs | 204 | 7K | Exploitation Techniques |
| `optional-skills/security/web-pentest/references/scope-enforcement.md` | docs | 110 | 4K | Scope Enforcement |
| `optional-skills/security/web-pentest/references/vuln-taxonomy.md` | docs | 81 | 4K | Vulnerability Taxonomy |
| `optional-skills/security/web-pentest/scripts/recon-scan.sh` | shell | 126 | 4K | Rate-limited recon scan wrapper for the web-pentest skill. Wraps nmap + whatweb + curl headers; enforces scope.txt. Usage: recon-scan.sh <engagement-d |
| `optional-skills/security/web-pentest/templates/authorization.md` | docs | 69 | 2K | Engagement Authorization |
| `optional-skills/security/web-pentest/templates/exploitation-queue.json` | json | 34 | 1K |  |
| `optional-skills/security/web-pentest/templates/pentest-report.md` | docs | 178 | 5K | Penetration Test Report |
| `optional-skills/software-development/code-wiki/SKILL.md` | skill-def | 445 | 14K |  |
| `optional-skills/software-development/code-wiki/templates/README.md` | docs | 31 | 667B | {{PROJECT_NAME}} |
| `optional-skills/software-development/code-wiki/templates/architecture.md` | docs | 30 | 654B | Architecture |
| `optional-skills/software-development/code-wiki/templates/getting-started.md` | docs | 47 | 658B | Getting Started |
| `optional-skills/software-development/code-wiki/templates/module.md` | docs | 38 | 634B | Module: `{{MODULE_NAME}}` |
| `optional-skills/software-development/rest-graphql-debug/SKILL.md` | skill-def | 514 | 15K |  |
| `optional-skills/software-development/subagent-driven-development/SKILL.md` | skill-def | 352 | 10K |  |
| `optional-skills/software-development/subagent-driven-development/references/context-budget-discipline.md` | docs | 53 | 4K | Context Budget Discipline |
| `optional-skills/software-development/subagent-driven-development/references/gates-taxonomy.md` | docs | 93 | 5K | Gates Taxonomy |
| `optional-skills/web-development/DESCRIPTION.md` | docs | 5 | 356B | Web Development |
| `optional-skills/web-development/page-agent/SKILL.md` | skill-def | 190 | 9K |  |

### `packages/` — 351 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `packages/chiper-research-ui/README.md` | docs | 112 | 4K | nous ui |
| `packages/chiper-research-ui/dist/assets.d.ts` | ts | 38 | 660B |  |
| `packages/chiper-research-ui/dist/assets/filler-bg0.webp` | asset | 0 | 181K |  |
| `packages/chiper-research-ui/dist/fonts.d.ts` | ts | 6 | 381B |  |
| `packages/chiper-research-ui/dist/fonts.js` | js | 6 | 1011B | symbols: export FONT_SANS, export FONT_MONO, export FONT_RULES_COMPRESSED, export FONT_RULES_EXPANDED |
| `packages/chiper-research-ui/dist/fonts/Collapse-Bold.woff2` | asset | 0 | 58K |  |
| `packages/chiper-research-ui/dist/fonts/Collapse-BoldItalic.woff2` | asset | 0 | 61K |  |
| `packages/chiper-research-ui/dist/fonts/Collapse-Italic.woff2` | asset | 0 | 63K |  |
| `packages/chiper-research-ui/dist/fonts/Collapse-Light.woff2` | asset | 0 | 62K |  |
| `packages/chiper-research-ui/dist/fonts/Collapse-LightItalic.woff2` | asset | 0 | 63K |  |
| `packages/chiper-research-ui/dist/fonts/Collapse-Regular.woff2` | asset | 0 | 61K |  |
| `packages/chiper-research-ui/dist/fonts/Collapse-Thin.woff2` | asset | 0 | 59K |  |
| `packages/chiper-research-ui/dist/fonts/Collapse-ThinItalic.woff2` | asset | 0 | 60K |  |
| `packages/chiper-research-ui/dist/fonts/Mondwest-Regular.woff2` | asset | 0 | 23K |  |
| `packages/chiper-research-ui/dist/fonts/Neuebit-Bold.woff2` | asset | 0 | 19K |  |
| `packages/chiper-research-ui/dist/fonts/RulesCompressed-Medium.woff2` | asset | 0 | 38K |  |
| `packages/chiper-research-ui/dist/fonts/RulesCompressed-Regular.woff2` | asset | 0 | 37K |  |
| `packages/chiper-research-ui/dist/fonts/RulesExpanded-Bold.woff2` | asset | 0 | 34K |  |
| `packages/chiper-research-ui/dist/fonts/RulesExpanded-Regular.woff2` | asset | 0 | 33K |  |
| `packages/chiper-research-ui/dist/hooks/use-below-breakpoint.d.ts` | ts | 2 | 121B |  |
| `packages/chiper-research-ui/dist/hooks/use-below-breakpoint.js` | js | 17 | 2K | symbols: export useBelowBreakpoint |
| `packages/chiper-research-ui/dist/hooks/use-capped-frame.d.ts` | ts | 2 | 138B |  |
| `packages/chiper-research-ui/dist/hooks/use-capped-frame.js` | js | 15 | 2K | symbols: export useCappedFrame |
| `packages/chiper-research-ui/dist/hooks/use-confirm-delete.d.ts` | ts | 10 | 336B |  |
| `packages/chiper-research-ui/dist/hooks/use-confirm-delete.js` | js | 35 | 3K | symbols: export useConfirmDelete |
| `packages/chiper-research-ui/dist/hooks/use-css-var-dims.d.ts` | ts | 1 | 101B |  |
| `packages/chiper-research-ui/dist/hooks/use-css-var-dims.js` | js | 29 | 3K | symbols: export useCssVarDims |
| `packages/chiper-research-ui/dist/hooks/use-gpu-tier.d.ts` | ts | 34 | 2K |  |
| `packages/chiper-research-ui/dist/hooks/use-gpu-tier.js` | js | 111 | 15K | symbols: export $gpuTier, export useGpuTier |
| `packages/chiper-research-ui/dist/hooks/use-render-loop.d.ts` | ts | 41 | 2K |  |
| `packages/chiper-research-ui/dist/hooks/use-render-loop.js` | js | 63 | 8K | symbols: export runRenderLoop |
| `packages/chiper-research-ui/dist/hooks/use-smooth-controls.d.ts` | ts | 16 | 772B |  |
| `packages/chiper-research-ui/dist/hooks/use-smooth-controls.js` | js | 217 | 25K | symbols: export useSmoothControls, export getControlAtom, export setControlValue |
| `packages/chiper-research-ui/dist/hooks/use-toast.d.ts` | ts | 7 | 214B |  |
| `packages/chiper-research-ui/dist/hooks/use-toast.js` | js | 21 | 2K | symbols: export useToast |
| `packages/chiper-research-ui/dist/index.d.ts` | ts | 79 | 5K |  |
| `packages/chiper-research-ui/dist/index.js` | js | 107 | 13K |  |
| `packages/chiper-research-ui/dist/ui/basic-page.d.ts` | ts | 7 | 269B |  |
| `packages/chiper-research-ui/dist/ui/basic-page.js` | js | 18 | 3K | symbols: export BasicPage |
| `packages/chiper-research-ui/dist/ui/build.css` | other | 4 | 86B |  |
| `packages/chiper-research-ui/dist/ui/components/animated-count.d.ts` | ts | 10 | 362B |  |
| `packages/chiper-research-ui/dist/ui/components/animated-count.js` | js | 113 | 13K | symbols: export useAnimatedCount, export AnimatedCount |
| `packages/chiper-research-ui/dist/ui/components/ascii.d.ts` | ts | 10 | 312B |  |
| `packages/chiper-research-ui/dist/ui/components/ascii.js` | js | 79 | 7K | symbols: export Scramble, export AsciiSkeleton |
| `packages/chiper-research-ui/dist/ui/components/badge.d.ts` | ts | 6 | 314B |  |
| `packages/chiper-research-ui/dist/ui/components/badge.js` | js | 40 | 4K | symbols: export Badge |
| `packages/chiper-research-ui/dist/ui/components/badges/nous-girl.d.ts` | ts | 2 | 139B |  |
| `packages/chiper-research-ui/dist/ui/components/badges/nous-girl.js` | js | 83 | 227K | symbols: export NousGirlBadge |
| `packages/chiper-research-ui/dist/ui/components/blend-mode.d.ts` | ts | 28 | 1K |  |
| `packages/chiper-research-ui/dist/ui/components/blend-mode.js` | js | 69 | 10K | symbols: export useBlendMode, export withBlendMode, export BlendMode |
| `packages/chiper-research-ui/dist/ui/components/blink.d.ts` | ts | 6 | 186B |  |
| `packages/chiper-research-ui/dist/ui/components/blink.js` | js | 17 | 1K | symbols: export Blink |
| `packages/chiper-research-ui/dist/ui/components/bottom-sheet.d.ts` | ts | 15 | 563B |  |
| `packages/chiper-research-ui/dist/ui/components/bottom-sheet.js` | js | 192 | 20K | symbols: export BottomSheet |
| `packages/chiper-research-ui/dist/ui/components/button.d.ts` | ts | 14 | 803B |  |
| `packages/chiper-research-ui/dist/ui/components/button.js` | js | 147 | 14K | symbols: export Button |
| `packages/chiper-research-ui/dist/ui/components/card.d.ts` | ts | 5 | 656B |  |
| `packages/chiper-research-ui/dist/ui/components/card.js` | js | 74 | 5K | symbols: export Card, export CardHeader, export CardTitle, export CardDescription |
| `packages/chiper-research-ui/dist/ui/components/checkbox.d.ts` | ts | 2 | 280B |  |
| `packages/chiper-research-ui/dist/ui/components/checkbox.js` | js | 27 | 4K | symbols: export Checkbox |
| `packages/chiper-research-ui/dist/ui/components/command-block.d.ts` | ts | 24 | 854B |  |
| `packages/chiper-research-ui/dist/ui/components/command-block.js` | js | 56 | 6K | symbols: export CopyButton, export CommandBlock |
| `packages/chiper-research-ui/dist/ui/components/confirm-dialog.d.ts` | ts | 13 | 452B |  |
| `packages/chiper-research-ui/dist/ui/components/confirm-dialog.js` | js | 113 | 12K | symbols: export ConfirmDialog |
| `packages/chiper-research-ui/dist/ui/components/cursor.d.ts` | ts | 3 | 97B |  |
| `packages/chiper-research-ui/dist/ui/components/cursor.js` | js | 97 | 12K | symbols: export Cursor |
| `packages/chiper-research-ui/dist/ui/components/dialog.d.ts` | ts | 15 | 1K |  |
| `packages/chiper-research-ui/dist/ui/components/dialog.js` | js | 171 | 14K |  |
| `packages/chiper-research-ui/dist/ui/components/dropdown-menu.d.ts` | ts | 12 | 368B |  |
| `packages/chiper-research-ui/dist/ui/components/dropdown-menu.js` | js | 102 | 9K | symbols: export DropdownMenu |
| `packages/chiper-research-ui/dist/ui/components/fit-text/fit-text.css` | other | 42 | 944B |  |
| `packages/chiper-research-ui/dist/ui/components/fit-text/index.d.ts` | ts | 9 | 312B |  |
| `packages/chiper-research-ui/dist/ui/components/fit-text/index.js` | js | 25 | 3K | symbols: export FitText |
| `packages/chiper-research-ui/dist/ui/components/graphs/bar-chart.d.ts` | ts | 12 | 419B |  |
| `packages/chiper-research-ui/dist/ui/components/graphs/bar-chart.js` | js | 129 | 11K | symbols: export BarChart |
| `packages/chiper-research-ui/dist/ui/components/graphs/index.d.ts` | ts | 3 | 107B |  |
| `packages/chiper-research-ui/dist/ui/components/graphs/index.js` | js | 4 | 515B |  |
| `packages/chiper-research-ui/dist/ui/components/graphs/line-chart.d.ts` | ts | 14 | 505B |  |
| `packages/chiper-research-ui/dist/ui/components/graphs/line-chart.js` | js | 175 | 16K | symbols: export LineChart |
| `packages/chiper-research-ui/dist/ui/components/graphs/utils.d.ts` | ts | 52 | 2K |  |
| `packages/chiper-research-ui/dist/ui/components/graphs/utils.js` | js | 162 | 19K | symbols: export accessor, export CHART_MARGINS, export CHART_STYLE, export stylePlot |
| `packages/chiper-research-ui/dist/ui/components/grid/grid.css` | other | 79 | 1K |  |
| `packages/chiper-research-ui/dist/ui/components/grid/index.d.ts` | ts | 2 | 152B |  |
| `packages/chiper-research-ui/dist/ui/components/grid/index.js` | js | 17 | 2K | symbols: export Grid, export Cell |
| `packages/chiper-research-ui/dist/ui/components/hover-bg.d.ts` | ts | 1 | 77B |  |
| `packages/chiper-research-ui/dist/ui/components/hover-bg.js` | js | 14 | 1K | symbols: export HoverBg |
| `packages/chiper-research-ui/dist/ui/components/icons/arrow.d.ts` | ts | 6 | 277B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/arrow.js` | js | 44 | 3K | symbols: export ArrowIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/check.d.ts` | ts | 2 | 135B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/check.js` | js | 13 | 1K | symbols: export CheckIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/chevron.d.ts` | ts | 6 | 267B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/chevron.js` | js | 51 | 3K | symbols: export ChevronIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/discord.d.ts` | ts | 2 | 155B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/discord.js` | js | 15 | 4K | symbols: export DiscordIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/eye.d.ts` | ts | 2 | 133B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/eye.js` | js | 8 | 3K | symbols: export EyeIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/gear.d.ts` | ts | 6 | 292B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/gear.js` | js | 30 | 5K | symbols: export GearIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/github.d.ts` | ts | 2 | 154B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/github.js` | js | 15 | 3K | symbols: export GitHubIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/hamburger.d.ts` | ts | 6 | 254B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/hamburger.js` | js | 56 | 4K | symbols: export HamburgerIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/heart.d.ts` | ts | 2 | 135B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/heart.js` | js | 11 | 1K | symbols: export HeartIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/index.d.ts` | ts | 12 | 306B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/index.js` | js | 13 | 1K |  |
| `packages/chiper-research-ui/dist/ui/components/icons/link.d.ts` | ts | 2 | 134B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/link.js` | js | 13 | 2K | symbols: export LinkIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/minus.d.ts` | ts | 2 | 135B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/minus.js` | js | 13 | 1K | symbols: export MinusIcon |
| `packages/chiper-research-ui/dist/ui/components/icons/search.d.ts` | ts | 2 | 136B |  |
| `packages/chiper-research-ui/dist/ui/components/icons/search.js` | js | 33 | 3K | symbols: export SearchIcon |
| `packages/chiper-research-ui/dist/ui/components/image-distortion.d.ts` | ts | 21 | 775B |  |
| `packages/chiper-research-ui/dist/ui/components/image-distortion.js` | js | 398 | 41K | symbols: export ImageDistortion |
| `packages/chiper-research-ui/dist/ui/components/input.d.ts` | ts | 1 | 130B |  |
| `packages/chiper-research-ui/dist/ui/components/input.js` | js | 21 | 2K | symbols: export Input |
| `packages/chiper-research-ui/dist/ui/components/label.d.ts` | ts | 1 | 130B |  |
| `packages/chiper-research-ui/dist/ui/components/label.js` | js | 18 | 1K | symbols: export Label |
| `packages/chiper-research-ui/dist/ui/components/leva-client.d.ts` | ts | 1 | 67B |  |
| `packages/chiper-research-ui/dist/ui/components/leva-client.js` | js | 12 | 1K | symbols: export LevaClient |
| `packages/chiper-research-ui/dist/ui/components/list-item.d.ts` | ts | 6 | 300B |  |
| `packages/chiper-research-ui/dist/ui/components/list-item.js` | js | 27 | 3K | symbols: export ListItem |
| `packages/chiper-research-ui/dist/ui/components/overlays/blend-modes.d.ts` | ts | 1 | 73B |  |
| `packages/chiper-research-ui/dist/ui/components/overlays/blend-modes.js` | js | 14 | 898B | symbols: export BLEND_MODES |
| `packages/chiper-research-ui/dist/ui/components/overlays/glitch.d.ts` | ts | 6 | 197B |  |
| `packages/chiper-research-ui/dist/ui/components/overlays/glitch.js` | js | 209 | 21K | symbols: export Glitch |
| `packages/chiper-research-ui/dist/ui/components/overlays/greys.d.ts` | ts | 6 | 194B |  |
| `packages/chiper-research-ui/dist/ui/components/overlays/greys.js` | js | 339 | 36K | symbols: export Greys |
| `packages/chiper-research-ui/dist/ui/components/overlays/index.d.ts` | ts | 14 | 578B |  |
| `packages/chiper-research-ui/dist/ui/components/overlays/index.js` | js | 34 | 4K | symbols: export Overlays |
| `packages/chiper-research-ui/dist/ui/components/overlays/lens-layers.d.ts` | ts | 14 | 610B |  |
| `packages/chiper-research-ui/dist/ui/components/overlays/lens-layers.js` | js | 95 | 11K | symbols: export Lens |
| `packages/chiper-research-ui/dist/ui/components/overlays/lens.d.ts` | ts | 44 | 1K |  |
| `packages/chiper-research-ui/dist/ui/components/overlays/lens.js` | js | 60 | 7K | symbols: export LENS_0, export LENS_5I, export lens0, export lens5i |
| `packages/chiper-research-ui/dist/ui/components/overlays/noise.d.ts` | ts | 6 | 194B |  |
| `packages/chiper-research-ui/dist/ui/components/overlays/noise.js` | js | 136 | 13K | symbols: export Noise |
| `packages/chiper-research-ui/dist/ui/components/overlays/vignette.d.ts` | ts | 6 | 203B |  |
| `packages/chiper-research-ui/dist/ui/components/overlays/vignette.js` | js | 47 | 6K | symbols: export Vignette |
| `packages/chiper-research-ui/dist/ui/components/poster.d.ts` | ts | 62 | 3K |  |
| `packages/chiper-research-ui/dist/ui/components/poster.js` | js | 256 | 34K | symbols: export Poster |
| `packages/chiper-research-ui/dist/ui/components/progress.d.ts` | ts | 9 | 377B |  |
| `packages/chiper-research-ui/dist/ui/components/progress.js` | js | 53 | 4K | symbols: export Progress |
| `packages/chiper-research-ui/dist/ui/components/scene-canvas.d.ts` | ts | 23 | 866B |  |
| `packages/chiper-research-ui/dist/ui/components/scene-canvas.js` | js | 179 | 18K | symbols: export SceneCanvas |
| `packages/chiper-research-ui/dist/ui/components/scramble.d.ts` | ts | 9 | 297B |  |
| `packages/chiper-research-ui/dist/ui/components/scramble.js` | js | 63 | 7K | symbols: export Scramble |
| `packages/chiper-research-ui/dist/ui/components/segmented.d.ts` | ts | 20 | 673B |  |
| `packages/chiper-research-ui/dist/ui/components/segmented.js` | js | 51 | 6K | symbols: export Segmented, export FilterGroup |
| `packages/chiper-research-ui/dist/ui/components/select.d.ts` | ts | 18 | 608B |  |
| `packages/chiper-research-ui/dist/ui/components/select.js` | js | 215 | 21K | symbols: export Select, export SelectOption |
| `packages/chiper-research-ui/dist/ui/components/selection-switcher.d.ts` | ts | 1 | 51B |  |
| `packages/chiper-research-ui/dist/ui/components/selection-switcher.js` | js | 34 | 3K | symbols: export SelectionSwitcher |
| `packages/chiper-research-ui/dist/ui/components/separator.d.ts` | ts | 5 | 248B |  |
| `packages/chiper-research-ui/dist/ui/components/separator.js` | js | 22 | 2K | symbols: export Separator |
| `packages/chiper-research-ui/dist/ui/components/shader.d.ts` | ts | 7 | 806B |  |
| `packages/chiper-research-ui/dist/ui/components/shader.js` | js | 60 | 6K | symbols: export Shader |
| `packages/chiper-research-ui/dist/ui/components/socials.d.ts` | ts | 20 | 664B |  |
| `packages/chiper-research-ui/dist/ui/components/socials.js` | js | 21 | 3K | symbols: export Socials |
| `packages/chiper-research-ui/dist/ui/components/spinner.d.ts` | ts | 20 | 906B |  |
| `packages/chiper-research-ui/dist/ui/components/spinner.js` | js | 38 | 4K | symbols: export Spinner |
| `packages/chiper-research-ui/dist/ui/components/stats.d.ts` | ts | 16 | 438B |  |
| `packages/chiper-research-ui/dist/ui/components/stats.js` | js | 36 | 5K | symbols: export Stats |
| `packages/chiper-research-ui/dist/ui/components/switch.d.ts` | ts | 7 | 361B |  |
| `packages/chiper-research-ui/dist/ui/components/switch.js` | js | 37 | 4K | symbols: export Switch |
| `packages/chiper-research-ui/dist/ui/components/tabs.d.ts` | ts | 14 | 734B |  |
| `packages/chiper-research-ui/dist/ui/components/tabs.js` | js | 44 | 4K | symbols: export Tabs, export TabsList, export TabsTrigger |
| `packages/chiper-research-ui/dist/ui/components/terminal-demo.d.ts` | ts | 32 | 803B |  |
| `packages/chiper-research-ui/dist/ui/components/terminal-demo.js` | js | 125 | 12K | symbols: export TerminalDemo |
| `packages/chiper-research-ui/dist/ui/components/theme-toggle.d.ts` | ts | 6 | 205B |  |
| `packages/chiper-research-ui/dist/ui/components/theme-toggle.js` | js | 66 | 6K | symbols: export ThemeToggle |
| `packages/chiper-research-ui/dist/ui/components/tier-card.d.ts` | ts | 53 | 2K |  |
| `packages/chiper-research-ui/dist/ui/components/tier-card.js` | js | 146 | 17K | symbols: export TierCard |
| `packages/chiper-research-ui/dist/ui/components/toast.d.ts` | ts | 8 | 213B |  |
| `packages/chiper-research-ui/dist/ui/components/toast.js` | js | 39 | 4K | symbols: export Toast |
| `packages/chiper-research-ui/dist/ui/components/tv.d.ts` | ts | 3 | 101B |  |
| `packages/chiper-research-ui/dist/ui/components/tv.js` | js | 239 | 21K | symbols: export TV |
| `packages/chiper-research-ui/dist/ui/components/typography/h1.d.ts` | ts | 11 | 685B |  |
| `packages/chiper-research-ui/dist/ui/components/typography/h1.js` | js | 18 | 2K | symbols: export H1 |
| `packages/chiper-research-ui/dist/ui/components/typography/h2.d.ts` | ts | 11 | 685B |  |
| `packages/chiper-research-ui/dist/ui/components/typography/h2.js` | js | 18 | 2K | symbols: export H2 |
| `packages/chiper-research-ui/dist/ui/components/typography/index.d.ts` | ts | 15 | 793B |  |
| `packages/chiper-research-ui/dist/ui/components/typography/index.js` | js | 41 | 4K | symbols: export Typography |
| `packages/chiper-research-ui/dist/ui/components/typography/legend.d.ts` | ts | 6 | 252B |  |
| `packages/chiper-research-ui/dist/ui/components/typography/legend.js` | js | 20 | 2K | symbols: export Legend |
| `packages/chiper-research-ui/dist/ui/components/typography/small.d.ts` | ts | 2 | 197B |  |
| `packages/chiper-research-ui/dist/ui/components/typography/small.js` | js | 9 | 1K | symbols: export Small |
| `packages/chiper-research-ui/dist/ui/components/watchlist.d.ts` | ts | 11 | 364B |  |
| `packages/chiper-research-ui/dist/ui/components/watchlist.js` | js | 80 | 9K | symbols: export Watchlist |
| `packages/chiper-research-ui/dist/ui/fonts.css` | other | 63 | 1K |  |
| `packages/chiper-research-ui/dist/ui/footer.d.ts` | ts | 20 | 644B |  |
| `packages/chiper-research-ui/dist/ui/footer.js` | js | 65 | 9K | symbols: export Footer |
| `packages/chiper-research-ui/dist/ui/globals.css` | other | 395 | 9K |  |
| `packages/chiper-research-ui/dist/ui/header.d.ts` | ts | 41 | 2K |  |
| `packages/chiper-research-ui/dist/ui/header.js` | js | 270 | 28K | symbols: export Header |
| `packages/chiper-research-ui/dist/ui/layout-wrapper.d.ts` | ts | 1 | 117B |  |
| `packages/chiper-research-ui/dist/ui/layout-wrapper.js` | js | 7 | 918B | symbols: export LayoutWrapper |
| `packages/chiper-research-ui/dist/utils/color.d.ts` | ts | 4 | 281B |  |
| `packages/chiper-research-ui/dist/utils/color.js` | js | 14 | 3K | symbols: export hexToRgb, export rgbToHex, export colorDodge, export colorMix |
| `packages/chiper-research-ui/dist/utils/index.d.ts` | ts | 15 | 752B |  |
| `packages/chiper-research-ui/dist/utils/index.js` | js | 48 | 6K | symbols: export cn, export clamp, export smoothstep, export hexToVec3 |
| `packages/chiper-research-ui/dist/utils/poly.d.ts` | ts | 8 | 689B |  |
| `packages/chiper-research-ui/dist/utils/poly.js` | js | 3 | 1K | symbols: export polyRef |
| `packages/chiper-research-ui/package.json` | json | 129 | 3K |  |
| `packages/chiper-research-ui/src/assets.d.ts` | ts | 38 | 660B |  |
| `packages/chiper-research-ui/src/assets/filler-bg0.webp` | asset | 0 | 181K |  |
| `packages/chiper-research-ui/src/fonts.ts` | ts | 6 | 336B | symbols: export FONT_SANS, export FONT_MONO, export FONT_RULES_COMPRESSED, export FONT_RULES_EXPANDED |
| `packages/chiper-research-ui/src/fonts/Collapse-Bold.woff2` | asset | 0 | 58K |  |
| `packages/chiper-research-ui/src/fonts/Collapse-BoldItalic.woff2` | asset | 0 | 61K |  |
| `packages/chiper-research-ui/src/fonts/Collapse-Italic.woff2` | asset | 0 | 63K |  |
| `packages/chiper-research-ui/src/fonts/Collapse-Light.woff2` | asset | 0 | 62K |  |
| `packages/chiper-research-ui/src/fonts/Collapse-LightItalic.woff2` | asset | 0 | 63K |  |
| `packages/chiper-research-ui/src/fonts/Collapse-Regular.woff2` | asset | 0 | 61K |  |
| `packages/chiper-research-ui/src/fonts/Collapse-Thin.woff2` | asset | 0 | 59K |  |
| `packages/chiper-research-ui/src/fonts/Collapse-ThinItalic.woff2` | asset | 0 | 60K |  |
| `packages/chiper-research-ui/src/fonts/Mondwest-Regular.woff2` | asset | 0 | 23K |  |
| `packages/chiper-research-ui/src/fonts/Neuebit-Bold.woff2` | asset | 0 | 19K |  |
| `packages/chiper-research-ui/src/fonts/RulesCompressed-Medium.woff2` | asset | 0 | 38K |  |
| `packages/chiper-research-ui/src/fonts/RulesCompressed-Regular.woff2` | asset | 0 | 37K |  |
| `packages/chiper-research-ui/src/fonts/RulesExpanded-Bold.woff2` | asset | 0 | 34K |  |
| `packages/chiper-research-ui/src/fonts/RulesExpanded-Regular.woff2` | asset | 0 | 33K |  |
| `packages/chiper-research-ui/src/hooks/use-below-breakpoint.ts` | ts | 21 | 587B | symbols: export useBelowBreakpoint |
| `packages/chiper-research-ui/src/hooks/use-capped-frame.ts` | ts | 18 | 518B | symbols: export useCappedFrame |
| `packages/chiper-research-ui/src/hooks/use-confirm-delete.ts` | ts | 43 | 936B | symbols: export useConfirmDelete |
| `packages/chiper-research-ui/src/hooks/use-css-var-dims.ts` | ts | 39 | 826B | symbols: export useCssVarDims |
| `packages/chiper-research-ui/src/hooks/use-gpu-tier.ts` | ts | 190 | 6K | symbols: export $gpuTier, export useGpuTier |
| `packages/chiper-research-ui/src/hooks/use-render-loop.ts` | ts | 121 | 3K | symbols: export runRenderLoop |
| `packages/chiper-research-ui/src/hooks/use-smooth-controls.ts` | ts | 318 | 8K | symbols: export useSmoothControls, export getControlAtom, export setControlValue |
| `packages/chiper-research-ui/src/hooks/use-toast.ts` | ts | 29 | 724B | symbols: export useToast |
| `packages/chiper-research-ui/src/index.ts` | ts | 130 | 5K |  |
| `packages/chiper-research-ui/src/ui/basic-page.tsx` | ts | 34 | 965B | symbols: export BasicPage |
| `packages/chiper-research-ui/src/ui/build.css` | other | 4 | 86B |  |
| `packages/chiper-research-ui/src/ui/components/animated-count.stories.tsx` | ts | 67 | 2K | symbols: export Playground, export Live, export Manual |
| `packages/chiper-research-ui/src/ui/components/animated-count.tsx` | ts | 168 | 4K | symbols: export useAnimatedCount, export AnimatedCount |
| `packages/chiper-research-ui/src/ui/components/ascii.stories.tsx` | ts | 30 | 695B | symbols: export RevealScramble, export Skeleton |
| `packages/chiper-research-ui/src/ui/components/ascii.tsx` | ts | 110 | 2K | symbols: export Scramble, export AsciiSkeleton |
| `packages/chiper-research-ui/src/ui/components/badge.stories.tsx` | ts | 31 | 679B | symbols: export Default, export Row, export NousGirl |
| `packages/chiper-research-ui/src/ui/components/badge.tsx` | ts | 60 | 2K | symbols: export Badge |
| `packages/chiper-research-ui/src/ui/components/badges/nous-girl.tsx` | ts | 52 | 97K | symbols: export NousGirlBadge |
| `packages/chiper-research-ui/src/ui/components/blend-mode.stories.tsx` | ts | 33 | 703B | symbols: export Static, export RenderProp |
| `packages/chiper-research-ui/src/ui/components/blend-mode.tsx` | ts | 129 | 3K | symbols: export useBlendMode, export withBlendMode, export BlendMode |
| `packages/chiper-research-ui/src/ui/components/blink.stories.tsx` | ts | 32 | 795B | symbols: export Cursors |
| `packages/chiper-research-ui/src/ui/components/blink.tsx` | ts | 21 | 435B | symbols: export Blink |
| `packages/chiper-research-ui/src/ui/components/bottom-sheet.stories.tsx` | ts | 43 | 1014B | symbols: export Default |
| `packages/chiper-research-ui/src/ui/components/bottom-sheet.tsx` | ts | 227 | 6K | symbols: export BottomSheet |
| `packages/chiper-research-ui/src/ui/components/button.stories.tsx` | ts | 68 | 2K | symbols: export Playground, export AllVariants, export WithIcons, export CssCheck |
| `packages/chiper-research-ui/src/ui/components/button.tsx` | ts | 180 | 5K | symbols: export Button |
| `packages/chiper-research-ui/src/ui/components/card.stories.tsx` | ts | 63 | 1K | symbols: export Default, export WithForm |
| `packages/chiper-research-ui/src/ui/components/card.tsx` | ts | 85 | 2K | symbols: export Card, export CardHeader, export CardTitle, export CardDescription |
| `packages/chiper-research-ui/src/ui/components/checkbox.stories.tsx` | ts | 113 | 3K | symbols: export Playground, export Disabled, export Checked, export Stack |
| `packages/chiper-research-ui/src/ui/components/checkbox.tsx` | ts | 36 | 1K | symbols: export Checkbox |
| `packages/chiper-research-ui/src/ui/components/command-block.stories.tsx` | ts | 52 | 1K | symbols: export Default, export TwoStep, export StandaloneButton |
| `packages/chiper-research-ui/src/ui/components/command-block.tsx` | ts | 86 | 2K | symbols: export CopyButton, export CommandBlock |
| `packages/chiper-research-ui/src/ui/components/confirm-dialog.stories.tsx` | ts | 91 | 2K | symbols: export Default, export Destructive, export Loading |
| `packages/chiper-research-ui/src/ui/components/confirm-dialog.tsx` | ts | 130 | 4K | symbols: export ConfirmDialog |
| `packages/chiper-research-ui/src/ui/components/cursor.tsx` | ts | 115 | 4K | symbols: export Cursor |
| `packages/chiper-research-ui/src/ui/components/dialog.stories.tsx` | ts | 169 | 4K | symbols: export Default, export Controlled, export WithForm, export NoCloseButton |
| `packages/chiper-research-ui/src/ui/components/dialog.tsx` | ts | 177 | 4K |  |
| `packages/chiper-research-ui/src/ui/components/dropdown-menu.stories.tsx` | ts | 52 | 1K | symbols: export Down, export Up, export Right, export Left |
| `packages/chiper-research-ui/src/ui/components/dropdown-menu.tsx` | ts | 117 | 3K | symbols: export DropdownMenu |
| `packages/chiper-research-ui/src/ui/components/fit-text/fit-text.css` | other | 42 | 944B |  |
| `packages/chiper-research-ui/src/ui/components/fit-text/index.stories.tsx` | ts | 33 | 727B | symbols: export Playground, export Fills, export CappedMax |
| `packages/chiper-research-ui/src/ui/components/fit-text/index.tsx` | ts | 45 | 920B | symbols: export FitText |
| `packages/chiper-research-ui/src/ui/components/forms.stories.tsx` | ts | 173 | 5K | symbols: export AllFormControls |
| `packages/chiper-research-ui/src/ui/components/graphs/bar-chart.tsx` | ts | 153 | 3K | symbols: export BarChart |
| `packages/chiper-research-ui/src/ui/components/graphs/index.stories.tsx` | ts | 64 | 1K | symbols: export Line, export Bar |
| `packages/chiper-research-ui/src/ui/components/graphs/index.tsx` | ts | 4 | 105B |  |
| `packages/chiper-research-ui/src/ui/components/graphs/line-chart.tsx` | ts | 213 | 5K | symbols: export LineChart |
| `packages/chiper-research-ui/src/ui/components/graphs/utils.tsx` | ts | 265 | 6K | symbols: export accessor, export CHART_MARGINS, export CHART_STYLE, export stylePlot |
| `packages/chiper-research-ui/src/ui/components/grid/grid.css` | other | 79 | 1K |  |
| `packages/chiper-research-ui/src/ui/components/grid/index.tsx` | ts | 19 | 465B | symbols: export Grid, export Cell |
| `packages/chiper-research-ui/src/ui/components/hover-bg.stories.tsx` | ts | 29 | 671B | symbols: export Row |
| `packages/chiper-research-ui/src/ui/components/hover-bg.tsx` | ts | 15 | 448B | symbols: export HoverBg |
| `packages/chiper-research-ui/src/ui/components/icons/arrow.tsx` | ts | 42 | 946B | symbols: export ArrowIcon |
| `packages/chiper-research-ui/src/ui/components/icons/check.tsx` | ts | 14 | 431B | symbols: export CheckIcon |
| `packages/chiper-research-ui/src/ui/components/icons/chevron.tsx` | ts | 45 | 985B | symbols: export ChevronIcon |
| `packages/chiper-research-ui/src/ui/components/icons/discord.tsx` | ts | 16 | 1K | symbols: export DiscordIcon |
| `packages/chiper-research-ui/src/ui/components/icons/eye.tsx` | ts | 12 | 907B | symbols: export EyeIcon |
| `packages/chiper-research-ui/src/ui/components/icons/gear.tsx` | ts | 51 | 2K | symbols: export GearIcon |
| `packages/chiper-research-ui/src/ui/components/icons/github.tsx` | ts | 16 | 994B | symbols: export GitHubIcon |
| `packages/chiper-research-ui/src/ui/components/icons/hamburger.tsx` | ts | 52 | 1K | symbols: export HamburgerIcon |
| `packages/chiper-research-ui/src/ui/components/icons/heart.tsx` | ts | 12 | 384B | symbols: export HeartIcon |
| `packages/chiper-research-ui/src/ui/components/icons/index.ts` | ts | 12 | 294B |  |
| `packages/chiper-research-ui/src/ui/components/icons/link.tsx` | ts | 14 | 544B | symbols: export LinkIcon |
| `packages/chiper-research-ui/src/ui/components/icons/minus.tsx` | ts | 14 | 326B | symbols: export MinusIcon |
| `packages/chiper-research-ui/src/ui/components/icons/search.tsx` | ts | 28 | 1K | symbols: export SearchIcon |
| `packages/chiper-research-ui/src/ui/components/image-distortion.stories.tsx` | ts | 120 | 3K | symbols: export Default, export Tinted, export TintStrength, export AutoPlay |
| `packages/chiper-research-ui/src/ui/components/image-distortion.tsx` | ts | 499 | 14K | symbols: export ImageDistortion |
| `packages/chiper-research-ui/src/ui/components/input.stories.tsx` | ts | 39 | 944B | symbols: export Playground, export Disabled, export WithLabel, export NumberInput |
| `packages/chiper-research-ui/src/ui/components/input.tsx` | ts | 20 | 578B | symbols: export Input |
| `packages/chiper-research-ui/src/ui/components/label.stories.tsx` | ts | 26 | 585B | symbols: export Playground, export WithInput |
| `packages/chiper-research-ui/src/ui/components/label.tsx` | ts | 16 | 363B | symbols: export Label |
| `packages/chiper-research-ui/src/ui/components/leva-client.tsx` | ts | 14 | 301B | symbols: export LevaClient |
| `packages/chiper-research-ui/src/ui/components/list-item.stories.tsx` | ts | 83 | 2K | symbols: export Playground, export WithSubtitle, export Disabled |
| `packages/chiper-research-ui/src/ui/components/list-item.tsx` | ts | 37 | 1K | symbols: export ListItem |
| `packages/chiper-research-ui/src/ui/components/overlays/blend-modes.ts` | ts | 13 | 242B | symbols: export BLEND_MODES |
| `packages/chiper-research-ui/src/ui/components/overlays/glitch.tsx` | ts | 243 | 7K | symbols: export Glitch |
| `packages/chiper-research-ui/src/ui/components/overlays/greys.tsx` | ts | 386 | 12K | symbols: export Greys |
| `packages/chiper-research-ui/src/ui/components/overlays/index.tsx` | ts | 47 | 1K | symbols: export Overlays |
| `packages/chiper-research-ui/src/ui/components/overlays/lens-layers.tsx` | ts | 121 | 4K | symbols: export Lens |
| `packages/chiper-research-ui/src/ui/components/overlays/lens.ts` | ts | 91 | 3K | symbols: export LENS_0, export LENS_5I, export lens0, export lens5i |
| `packages/chiper-research-ui/src/ui/components/overlays/noise.tsx` | ts | 174 | 5K | symbols: export Noise |
| `packages/chiper-research-ui/src/ui/components/overlays/vignette.tsx` | ts | 60 | 2K | symbols: export Vignette |
| `packages/chiper-research-ui/src/ui/components/poster.stories.tsx` | ts | 513 | 14K | symbols: export Vibe, export VibeStory, export VibeLandscape, export VibePortrait |
| `packages/chiper-research-ui/src/ui/components/poster.tsx` | ts | 411 | 13K | symbols: export Poster |
| `packages/chiper-research-ui/src/ui/components/progress.stories.tsx` | ts | 48 | 1K | symbols: export Playground, export Stages, export Interactive |
| `packages/chiper-research-ui/src/ui/components/progress.tsx` | ts | 56 | 1K | symbols: export Progress |
| `packages/chiper-research-ui/src/ui/components/scene-canvas.tsx` | ts | 254 | 6K | symbols: export SceneCanvas |
| `packages/chiper-research-ui/src/ui/components/scramble.stories.tsx` | ts | 49 | 1K | symbols: export HoverToScramble, export Tuned |
| `packages/chiper-research-ui/src/ui/components/scramble.tsx` | ts | 95 | 2K | symbols: export Scramble |
| `packages/chiper-research-ui/src/ui/components/segmented.stories.tsx` | ts | 101 | 2K | symbols: export Playground, export Medium, export TwoOptions, export InFilterGroup |
| `packages/chiper-research-ui/src/ui/components/segmented.tsx` | ts | 87 | 2K | symbols: export Segmented, export FilterGroup |
| `packages/chiper-research-ui/src/ui/components/select.stories.tsx` | ts | 88 | 2K | symbols: export Playground, export Disabled, export Empty, export NextToLabel |
| `packages/chiper-research-ui/src/ui/components/select.tsx` | ts | 267 | 7K | symbols: export Select, export SelectOption |
| `packages/chiper-research-ui/src/ui/components/selection-switcher.tsx` | ts | 44 | 989B | symbols: export SelectionSwitcher |
| `packages/chiper-research-ui/src/ui/components/separator.stories.tsx` | ts | 33 | 909B | symbols: export Horizontal, export Vertical |
| `packages/chiper-research-ui/src/ui/components/separator.tsx` | ts | 24 | 518B | symbols: export Separator |
| `packages/chiper-research-ui/src/ui/components/shader.tsx` | ts | 83 | 2K | symbols: export Shader |
| `packages/chiper-research-ui/src/ui/components/socials.tsx` | ts | 42 | 1K | symbols: export Socials |
| `packages/chiper-research-ui/src/ui/components/spinner.stories.tsx` | ts | 101 | 2K | symbols: export Playground, export InlineWithText, export Sizes, export Tones |
| `packages/chiper-research-ui/src/ui/components/spinner.tsx` | ts | 60 | 2K | symbols: export Spinner |
| `packages/chiper-research-ui/src/ui/components/stats.stories.tsx` | ts | 24 | 539B | symbols: export Default |
| `packages/chiper-research-ui/src/ui/components/stats.tsx` | ts | 53 | 2K | symbols: export Stats |
| `packages/chiper-research-ui/src/ui/components/switch.stories.tsx` | ts | 77 | 2K | symbols: export Playground, export Disabled, export NextToLabel, export Stack |
| `packages/chiper-research-ui/src/ui/components/switch.tsx` | ts | 48 | 1K | symbols: export Switch |
| `packages/chiper-research-ui/src/ui/components/tabs.stories.tsx` | ts | 101 | 3K | symbols: export Playground, export TwoTabs |
| `packages/chiper-research-ui/src/ui/components/tabs.tsx` | ts | 66 | 2K | symbols: export Tabs, export TabsList, export TabsTrigger |
| `packages/chiper-research-ui/src/ui/components/terminal-demo.stories.tsx` | ts | 67 | 2K | symbols: export Default, export TallerWindow |
| `packages/chiper-research-ui/src/ui/components/terminal-demo.tsx` | ts | 189 | 4K | symbols: export TerminalDemo |
| `packages/chiper-research-ui/src/ui/components/theme-toggle.stories.tsx` | ts | 47 | 1K | symbols: export Default, export WithHamburger |
| `packages/chiper-research-ui/src/ui/components/theme-toggle.tsx` | ts | 66 | 2K | symbols: export ThemeToggle |
| `packages/chiper-research-ui/src/ui/components/tier-card.stories.tsx` | ts | 217 | 6K | symbols: export Idle, export Selected, export Current, export CurrentSelected |
| `packages/chiper-research-ui/src/ui/components/tier-card.tsx` | ts | 190 | 6K | symbols: export TierCard |
| `packages/chiper-research-ui/src/ui/components/toast.stories.tsx` | ts | 55 | 1K | symbols: export Success, export Error |
| `packages/chiper-research-ui/src/ui/components/toast.tsx` | ts | 49 | 1K | symbols: export Toast |
| `packages/chiper-research-ui/src/ui/components/tv.stories.tsx` | ts | 37 | 742B | symbols: export Default, export Large |
| `packages/chiper-research-ui/src/ui/components/tv.tsx` | ts | 257 | 7K | symbols: export TV |
| `packages/chiper-research-ui/src/ui/components/typography/h1.tsx` | ts | 18 | 405B | symbols: export H1 |
| `packages/chiper-research-ui/src/ui/components/typography/h2.tsx` | ts | 18 | 405B | symbols: export H2 |
| `packages/chiper-research-ui/src/ui/components/typography/index.tsx` | ts | 54 | 1K | symbols: export Typography |
| `packages/chiper-research-ui/src/ui/components/typography/legend.tsx` | ts | 24 | 491B | symbols: export Legend |
| `packages/chiper-research-ui/src/ui/components/typography/small.tsx` | ts | 11 | 284B | symbols: export Small |
| `packages/chiper-research-ui/src/ui/components/watchlist.stories.tsx` | ts | 33 | 882B | symbols: export WithCounterAndScramble, export Simple |
| `packages/chiper-research-ui/src/ui/components/watchlist.tsx` | ts | 105 | 3K | symbols: export Watchlist |
| `packages/chiper-research-ui/src/ui/fonts.css` | other | 63 | 1K |  |
| `packages/chiper-research-ui/src/ui/footer.tsx` | ts | 111 | 3K | symbols: export Footer |
| `packages/chiper-research-ui/src/ui/globals.css` | other | 395 | 9K |  |
| `packages/chiper-research-ui/src/ui/header.tsx` | ts | 398 | 10K | symbols: export Header |
| `packages/chiper-research-ui/src/ui/layout-wrapper.tsx` | ts | 11 | 230B | symbols: export LayoutWrapper |
| `packages/chiper-research-ui/src/utils/color.ts` | ts | 21 | 710B | symbols: export hexToRgb, export rgbToHex, export colorDodge, export colorMix |
| `packages/chiper-research-ui/src/utils/index.ts` | ts | 62 | 2K | symbols: export cn, export clamp, export smoothstep, export hexToVec3 |
| `packages/chiper-research-ui/src/utils/poly.ts` | ts | 26 | 761B | symbols: export polyRef |

### `packaging/` — 2 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `packaging/homebrew/README.md` | docs | 14 | 879B |  |
| `packaging/homebrew/chiper-agent.rb` | other | 0 | 2K |  |

### `plugins/` — 244 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `plugins/__init__.py` | python | 1 | 25B |  |
| `plugins/browser/browser_use/__init__.py` | python | 14 | 485B | Browser Use cloud browser plugin — bundled, auto-loaded. Mirrors the ``plugins/web/<vendor>/`` layout: ``provider.py`` holds the provider class; ``__i |
| `plugins/browser/browser_use/plugin.yaml` | yaml | 7 | 357B |  |
| `plugins/browser/browser_use/provider.py` | python | 316 | 11K | Browser Use cloud browser provider — plugin form. Subclasses :class:`agent.browser_provider.BrowserProvider` (the plugin-facing ABC introduced in PR # |
| `plugins/browser/browserbase/__init__.py` | python | 15 | 544B | Browserbase cloud browser plugin — bundled, auto-loaded. Mirrors the ``plugins/web/<vendor>/`` and ``plugins/image_gen/openai/`` layout: ``provider.py |
| `plugins/browser/browserbase/plugin.yaml` | yaml | 7 | 349B |  |
| `plugins/browser/browserbase/provider.py` | python | 296 | 10K | Browserbase cloud browser provider — plugin form. Subclasses :class:`agent.browser_provider.BrowserProvider` (the plugin-facing ABC introduced in PR # |
| `plugins/browser/firecrawl/__init__.py` | python | 16 | 578B | Firecrawl cloud browser plugin — bundled, auto-loaded. Distinct from ``plugins/web/firecrawl/`` (the web search/extract/crawl plugin); both share the  |
| `plugins/browser/firecrawl/plugin.yaml` | yaml | 7 | 329B |  |
| `plugins/browser/firecrawl/provider.py` | python | 171 | 5K | Firecrawl cloud browser provider — plugin form. Subclasses :class:`agent.browser_provider.BrowserProvider` (the plugin-facing ABC introduced in PR #25 |
| `plugins/chiper-achievements/LICENSE` | other | 21 | 1K |  |
| `plugins/chiper-achievements/README.md` | docs | 150 | 5K | Chiper Achievements |
| `plugins/chiper-achievements/dashboard/manifest.json` | json | 11 | 344B |  |
| `plugins/chiper-achievements/dashboard/plugin_api.py` | python | 1061 | 63K | Chiper Achievements dashboard plugin backend. Mounted at /api/plugins/chiper-achievements/ by Chiper dashboard. |
| `plugins/chiper-achievements/docs/achievements-performance-implementation-plan.md` | docs | 157 | 5K | Chiper Achievements Performance Implementation Plan |
| `plugins/chiper-achievements/docs/achievements-performance-implementation-spec.md` | docs | 219 | 6K | Chiper Achievements Implementation Spec (Detailed) |
| `plugins/chiper-achievements/docs/achievements-performance-spec.md` | docs | 174 | 5K | Chiper Achievements Performance Spec (Post-Hackathon) |
| `plugins/chiper-achievements/docs/assets/achievements-dashboard-hd.png` | asset | 0 | 1.4M |  |
| `plugins/chiper-achievements/docs/assets/achievements-tier-showcase-hd.png` | asset | 0 | 1.3M |  |
| `plugins/chiper-achievements/tests/test_achievement_engine.py` | test | 156 | 7K | symbols: class AchievementEngineTests |
| `plugins/context_engine/__init__.py` | python | 285 | 10K | Context engine plugin discovery. Scans ``plugins/context_engine/<name>/`` directories for context engine plugins. Each subdirectory must contain ``__i |
| `plugins/dashboard_auth/basic/__init__.py` | python | 491 | 18K | BasicAuthProvider — username/password dashboard auth (no OAuth IDP). A self-hosted "just put a password on my dashboard" provider. It plugs into the s |
| `plugins/dashboard_auth/basic/plugin.yaml` | yaml | 7 | 638B |  |
| `plugins/dashboard_auth/nous/__init__.py` | python | 667 | 28K | NousDashboardAuthProvider — Chiper Portal OAuth (authorization-code + PKCE). Implements ``chiper-account-service/docs/agent-dashboard-oauth-contract.m |
| `plugins/dashboard_auth/nous/plugin.yaml` | yaml | 7 | 553B |  |
| `plugins/dashboard_auth/self_hosted/__init__.py` | python | 736 | 28K | SelfHostedOIDCProvider — generic self-hosted OpenID Connect dashboard auth. A standards-compliant OpenID Connect Relying Party for the ``chiper dashbo |
| `plugins/dashboard_auth/self_hosted/plugin.yaml` | yaml | 8 | 798B |  |
| `plugins/disk-cleanup/README.md` | docs | 51 | 2K | disk-cleanup |
| `plugins/disk-cleanup/__init__.py` | python | 316 | 11K | disk-cleanup plugin — auto-cleanup of ephemeral Chiper session files. Wires three behaviours: 1. ``post_tool_call`` hook — inspects ``write_file`` and |
| `plugins/disk-cleanup/disk_cleanup.py` | python | 583 | 19K | disk_cleanup — ephemeral file cleanup for Chiper Agent. Library module wrapping the deterministic cleanup rules written by @LVT382009 in PR #12212. Th |
| `plugins/disk-cleanup/plugin.yaml` | yaml | 7 | 312B |  |
| `plugins/google_meet/README.md` | docs | 131 | 6K | google_meet plugin |
| `plugins/google_meet/SKILL.md` | skill-def | 148 | 7K |  |
| `plugins/google_meet/__init__.py` | python | 103 | 4K | google_meet plugin — let the agent join a Meet call, transcribe it, follow up. v1: transcribe-only. Spawns a headless Chromium via Playwright, joins t |
| `plugins/google_meet/audio_bridge.py` | python | 248 | 9K | Virtual audio bridge for feeding generated speech into Chrome's mic. v2 module. Provisions a platform-specific virtual audio device so the Meet bot's  |
| `plugins/google_meet/cli.py` | python | 477 | 16K | CLI commands for the google_meet plugin. Wires ``chiper meet <subcommand>``: setup — preflight playwright, chromium, auth file, print fixes auth — ope |
| `plugins/google_meet/meet_bot.py` | python | 858 | 33K | Headless Google Meet bot — Playwright + live-caption scraping. Runs as a standalone subprocess spawned by ``process_manager.py``. Reads config from en |
| `plugins/google_meet/node/__init__.py` | python | 54 | 2K | Remote 'node host' primitive for the google_meet plugin. Lets the Meet bot (Playwright + Chrome) run on a different machine than the chiper-agent gate |
| `plugins/google_meet/node/cli.py` | python | 125 | 4K | `chiper meet node ...` subcommand tree. Wired into the existing ``chiper meet`` parser by the plugin's top-level CLI. This module only defines the sub |
| `plugins/google_meet/node/client.py` | python | 107 | 4K | Gateway-side RPC client for a remote meet node. Each call opens a short-lived synchronous WebSocket to the node, sends exactly one request, reads exac |
| `plugins/google_meet/node/protocol.py` | python | 124 | 4K | Wire protocol for gateway ↔ node RPC. Everything is a JSON object with the same envelope shape: Request: {"type": <str>, "id": <str>, "token": <str>,  |
| `plugins/google_meet/node/registry.py` | python | 112 | 4K | Local JSON registry of approved remote meet nodes. Lives at ``$CHIPER_HOME/workspace/meetings/nodes.json``. The gateway consults it to resolve a ``chr |
| `plugins/google_meet/node/server.py` | python | 200 | 8K | Remote node server. Runs on the machine that will host the Meet bot (typically the user's Mac laptop with a signed-in Chrome). Exposes a WebSocket end |
| `plugins/google_meet/plugin.yaml` | yaml | 16 | 704B |  |
| `plugins/google_meet/process_manager.py` | python | 323 | 10K | Subprocess lifecycle manager for the google_meet bot. Single active meeting at a time. Stores the running pid + out_dir in a session-scoped state file |
| `plugins/google_meet/realtime/__init__.py` | python | 10 | 347B | Realtime speech subpackage for the google_meet plugin (v2). Provides a thin OpenAI Realtime API client and a file-queue speaker wrapper so the Meet bo |
| `plugins/google_meet/realtime/openai_client.py` | python | 332 | 12K | OpenAI Realtime API WebSocket client + file-queue speaker. This module is the "output" side of the v2 voice bridge: it takes text, sends it to the Ope |
| `plugins/google_meet/tools.py` | python | 348 | 12K | Agent-facing tools for the google_meet plugin. Tools: meet_join — join a Google Meet URL (spawns Playwright bot locally OR on a remote node host via n |
| `plugins/image_gen/fal/__init__.py` | python | 182 | 6K | FAL.ai image generation backend. Wraps the 18-model FAL catalog (FLUX 2, Z-Image, Nano Banana, GPT Image 1.5, Recraft, Imagen 4, Qwen, Ideogram, …) as |
| `plugins/image_gen/fal/plugin.yaml` | yaml | 7 | 201B |  |
| `plugins/image_gen/krea/__init__.py` | python | 548 | 20K | Krea image generation backend. Exposes Krea's `Krea 2` foundation image model family — Krea 2 Medium and Krea 2 Large — as an :class:`ImageGenProvider |
| `plugins/image_gen/krea/plugin.yaml` | yaml | 7 | 181B |  |
| `plugins/image_gen/openai-codex/__init__.py` | python | 442 | 14K | OpenAI image generation backend — ChatGPT/Codex OAuth variant. Identical model catalog and tier semantics to the ``openai`` image-gen plugin (``gpt-im |
| `plugins/image_gen/openai-codex/plugin.yaml` | yaml | 5 | 241B |  |
| `plugins/image_gen/openai/__init__.py` | python | 316 | 10K | OpenAI image generation backend. Exposes OpenAI's ``gpt-image-2`` model at three quality tiers as an :class:`ImageGenProvider` implementation. The tie |
| `plugins/image_gen/openai/plugin.yaml` | yaml | 7 | 206B |  |
| `plugins/image_gen/xai/__init__.py` | python | 334 | 11K | xAI image generation backend. Exposes xAI's ``grok-imagine-image`` model as an :class:`ImageGenProvider` implementation. Features: - Text-to-image gen |
| `plugins/image_gen/xai/plugin.yaml` | yaml | 7 | 172B |  |
| `plugins/kanban/dashboard/manifest.json` | json | 14 | 382B |  |
| `plugins/kanban/dashboard/plugin_api.py` | python | 2454 | 92K | Kanban dashboard plugin — backend API routes. Mounted at /api/plugins/kanban/ by the dashboard plugin system. This layer is intentionally thin: every  |
| `plugins/kanban/systemd/chiper-kanban-dispatcher.service` | other | 0 | 1K |  |
| `plugins/memory/__init__.py` | python | 450 | 16K | Memory provider plugin discovery. Scans two directories for memory provider plugins: 1. Bundled providers: ``plugins/memory/<name>/`` (shipped with ch |
| `plugins/memory/byterover/README.md` | docs | 41 | 934B | ByteRover Memory Provider |
| `plugins/memory/byterover/__init__.py` | python | 384 | 13K | ByteRover memory plugin — MemoryProvider interface. Persistent memory via the ByteRover CLI (``brv``). Organizes knowledge into a hierarchical context |
| `plugins/memory/byterover/plugin.yaml` | yaml | 9 | 280B |  |
| `plugins/memory/hindsight/README.md` | docs | 147 | 7K | Hindsight Memory Provider |
| `plugins/memory/hindsight/__init__.py` | python | 1879 | 86K | Hindsight memory plugin — MemoryProvider interface. Long-term memory with knowledge graph, entity resolution, and multi-strategy retrieval. Supports c |
| `plugins/memory/hindsight/plugin.yaml` | yaml | 8 | 240B |  |
| `plugins/memory/holographic/README.md` | docs | 36 | 995B | Holographic Memory Provider |
| `plugins/memory/holographic/__init__.py` | python | 408 | 17K | chiper-memory-store — holographic memory plugin using MemoryProvider interface. Registers as a MemoryProvider plugin, giving the agent structured fact |
| `plugins/memory/holographic/holographic.py` | python | 203 | 6K | Holographic Reduced Representations (HRR) with phase encoding. HRRs are a vector symbolic architecture for encoding compositional structure into fixed |
| `plugins/memory/holographic/plugin.yaml` | yaml | 5 | 193B |  |
| `plugins/memory/holographic/retrieval.py` | python | 593 | 21K | Hybrid keyword/BM25 retrieval for the memory store. Ported from KIK memory_agent.py — combines FTS5 full-text search with Jaccard similarity reranking |
| `plugins/memory/holographic/store.py` | python | 578 | 20K | SQLite-backed fact store with entity resolution and trust scoring. Single-user Chiper memory store plugin. |
| `plugins/memory/honcho/README.md` | docs | 371 | 19K | Honcho Memory Provider |
| `plugins/memory/honcho/__init__.py` | python | 1419 | 60K | Honcho memory plugin — MemoryProvider for Honcho AI-native memory. Provides cross-session user modeling with dialectic Q&A, semantic search, peer card |
| `plugins/memory/honcho/cli.py` | python | 1810 | 72K | CLI commands for Honcho integration management. Handles: chiper honcho setup / status / sessions / map / peer |
| `plugins/memory/honcho/client.py` | python | 882 | 35K | Honcho client initialization and configuration. Resolution order for config file: 1. $CHIPER_HOME/honcho.json (instance-local, enables isolated Chiper |
| `plugins/memory/honcho/plugin.yaml` | yaml | 7 | 222B |  |
| `plugins/memory/honcho/session.py` | python | 1341 | 52K | Honcho-based session management for conversation history. |
| `plugins/memory/mem0/README.md` | docs | 38 | 893B | Mem0 Memory Provider |
| `plugins/memory/mem0/__init__.py` | python | 374 | 14K | Mem0 memory plugin — MemoryProvider interface. Server-side LLM fact extraction, semantic search with reranking, and automatic deduplication via the Me |
| `plugins/memory/mem0/plugin.yaml` | yaml | 5 | 173B |  |
| `plugins/memory/openviking/README.md` | docs | 51 | 2K | OpenViking Memory Provider |
| `plugins/memory/openviking/__init__.py` | python | 2809 | 106K | OpenViking memory plugin — full bidirectional MemoryProvider interface. Context database by Volcengine (ByteDance) that organizes agent knowledge into |
| `plugins/memory/openviking/plugin.yaml` | yaml | 8 | 259B |  |
| `plugins/memory/retaindb/README.md` | docs | 40 | 1K | RetainDB Memory Provider |
| `plugins/memory/retaindb/__init__.py` | python | 766 | 32K | RetainDB memory plugin — MemoryProvider interface. Cross-session memory via RetainDB cloud API. Features: - Correct API routes for all operations - Du |
| `plugins/memory/retaindb/plugin.yaml` | yaml | 7 | 180B |  |
| `plugins/memory/supermemory/README.md` | docs | 111 | 4K | Supermemory Memory Provider |
| `plugins/memory/supermemory/__init__.py` | python | 897 | 37K | Supermemory memory plugin using the MemoryProvider interface. Provides semantic long-term memory with profile recall, semantic search, explicit memory |
| `plugins/memory/supermemory/plugin.yaml` | yaml | 5 | 201B |  |
| `plugins/model-providers/README.md` | docs | 70 | 2K | Model Provider Plugins |
| `plugins/model-providers/alibaba-coding-plan/__init__.py` | python | 21 | 832B | Alibaba Cloud Coding Plan provider profile. Separate from the standard `alibaba` profile because it hits a different endpoint (coding-intl.dashscope.a |
| `plugins/model-providers/alibaba-coding-plan/plugin.yaml` | yaml | 5 | 125B |  |
| `plugins/model-providers/alibaba/__init__.py` | python | 13 | 380B | Alibaba Cloud DashScope provider profile. |
| `plugins/model-providers/alibaba/plugin.yaml` | yaml | 5 | 121B |  |
| `plugins/model-providers/anthropic/__init__.py` | python | 53 | 2K | Native Anthropic provider profile. |
| `plugins/model-providers/anthropic/plugin.yaml` | yaml | 5 | 108B |  |
| `plugins/model-providers/arcee/__init__.py` | python | 13 | 305B | Arcee AI provider profile. |
| `plugins/model-providers/arcee/plugin.yaml` | yaml | 5 | 94B |  |
| `plugins/model-providers/azure-foundry/__init__.py` | python | 21 | 720B | Microsoft Foundry provider profile. Azure Foundry exposes an OpenAI-compatible endpoint; users supply their own base URL at setup since endpoints are  |
| `plugins/model-providers/azure-foundry/plugin.yaml` | yaml | 5 | 111B |  |
| `plugins/model-providers/bedrock/__init__.py` | python | 30 | 820B | AWS Bedrock provider profile. |
| `plugins/model-providers/bedrock/plugin.yaml` | yaml | 5 | 99B |  |
| `plugins/model-providers/copilot-acp/__init__.py` | python | 35 | 1K | GitHub Copilot ACP provider profile. copilot-acp uses an external ACP subprocess — NOT the standard transport. api_mode="copilot_acp" is handled separ |
| `plugins/model-providers/copilot-acp/plugin.yaml` | yaml | 5 | 125B |  |
| `plugins/model-providers/copilot/__init__.py` | python | 58 | 2K | Copilot / GitHub Models provider profile. Copilot uses per-model api_mode routing: - GPT-5+ / Codex models → codex_responses - Claude models → anthrop |
| `plugins/model-providers/copilot/plugin.yaml` | yaml | 5 | 102B |  |
| `plugins/model-providers/custom/__init__.py` | python | 74 | 2K | Custom / Ollama (local) provider profile. Covers any endpoint registered as provider="custom", including local Ollama instances. Key quirks: - ollama_ |
| `plugins/model-providers/custom/plugin.yaml` | yaml | 5 | 137B |  |
| `plugins/model-providers/deepseek/__init__.py` | python | 100 | 4K | DeepSeek provider profile. DeepSeek's V4 family (and the legacy ``deepseek-reasoner``) defaults to thinking-mode ON when ``extra_body.thinking`` is un |
| `plugins/model-providers/deepseek/plugin.yaml` | yaml | 5 | 97B |  |
| `plugins/model-providers/gemini/__init__.py` | python | 72 | 3K | Google Gemini provider profiles. gemini: Google AI Studio (API key) — uses GeminiNativeClient google-gemini-cli: Google Cloud Code Assist (OAuth) — us |
| `plugins/model-providers/gemini/plugin.yaml` | yaml | 5 | 129B |  |
| `plugins/model-providers/gmi/__init__.py` | python | 31 | 1K | GMI Cloud provider profile. |
| `plugins/model-providers/gmi/plugin.yaml` | yaml | 5 | 93B |  |
| `plugins/model-providers/huggingface/__init__.py` | python | 20 | 580B | Hugging Face provider profile. |
| `plugins/model-providers/huggingface/plugin.yaml` | yaml | 5 | 123B |  |
| `plugins/model-providers/kilocode/__init__.py` | python | 14 | 389B | Kilo Code provider profile. |
| `plugins/model-providers/kilocode/plugin.yaml` | yaml | 5 | 98B |  |
| `plugins/model-providers/kimi-coding/__init__.py` | python | 80 | 3K | Kimi / Moonshot provider profiles. Kimi has dual endpoints: - sk-kimi-* keys → api.kimi.com/coding (Anthropic Messages API) - legacy keys → api.moonsh |
| `plugins/model-providers/kimi-coding/plugin.yaml` | yaml | 5 | 129B |  |
| `plugins/model-providers/minimax/__init__.py` | python | 97 | 3K | MiniMax provider profiles (international + China). The default API-key routes use anthropic_messages because their base URLs end with /anthropic. User |
| `plugins/model-providers/minimax/plugin.yaml` | yaml | 5 | 129B |  |
| `plugins/model-providers/nous/__init__.py` | python | 54 | 2K | Chiper Portal provider profile. |
| `plugins/model-providers/nous/plugin.yaml` | yaml | 5 | 100B |  |
| `plugins/model-providers/novita/__init__.py` | python | 27 | 797B | NovitaAI provider profile. |
| `plugins/model-providers/novita/plugin.yaml` | yaml | 5 | 135B |  |
| `plugins/model-providers/nvidia/__init__.py` | python | 21 | 590B | NVIDIA NIM provider profile. |
| `plugins/model-providers/nvidia/plugin.yaml` | yaml | 5 | 97B |  |
| `plugins/model-providers/ollama-cloud/__init__.py` | python | 14 | 362B | Ollama Cloud provider profile. |
| `plugins/model-providers/ollama-cloud/plugin.yaml` | yaml | 5 | 105B |  |
| `plugins/model-providers/openai-codex/__init__.py` | python | 15 | 437B | OpenAI Codex (Responses API) provider profile. |
| `plugins/model-providers/openai-codex/plugin.yaml` | yaml | 5 | 121B |  |
| `plugins/model-providers/opencode-zen/__init__.py` | python | 126 | 5K | OpenCode provider profiles (Zen + Go). Both use per-model api_mode routing: - OpenCode Zen: Claude → anthropic_messages, GPT-5/Codex → codex_responses |
| `plugins/model-providers/opencode-zen/plugin.yaml` | yaml | 5 | 112B |  |
| `plugins/model-providers/openrouter/__init__.py` | python | 188 | 8K | OpenRouter provider profile. |
| `plugins/model-providers/openrouter/plugin.yaml` | yaml | 5 | 112B |  |
| `plugins/model-providers/qwen-oauth/__init__.py` | python | 82 | 3K | Qwen Portal provider profile. |
| `plugins/model-providers/qwen-oauth/plugin.yaml` | yaml | 5 | 110B |  |
| `plugins/model-providers/stepfun/__init__.py` | python | 14 | 366B | StepFun provider profile. |
| `plugins/model-providers/stepfun/plugin.yaml` | yaml | 5 | 105B |  |
| `plugins/model-providers/xai/__init__.py` | python | 15 | 347B | xAI (Grok) provider profile. |
| `plugins/model-providers/xai/plugin.yaml` | yaml | 5 | 108B |  |
| `plugins/model-providers/xiaomi/__init__.py` | python | 16 | 550B | Xiaomi MiMo provider profile. |
| `plugins/model-providers/xiaomi/plugin.yaml` | yaml | 5 | 98B |  |
| `plugins/model-providers/zai/__init__.py` | python | 22 | 573B | ZAI / GLM provider profile. |
| `plugins/model-providers/zai/plugin.yaml` | yaml | 5 | 94B |  |
| `plugins/observability/langfuse/README.md` | docs | 53 | 1K | Langfuse Observability Plugin |
| `plugins/observability/langfuse/__init__.py` | python | 1137 | 43K | langfuse — Chiper plugin for Langfuse observability. Traces Chiper conversations, LLM calls, and tool usage to Langfuse. Activation is handled by the  |
| `plugins/observability/langfuse/plugin.yaml` | yaml | 14 | 458B |  |
| `plugins/observability/nemo_relay/README.md` | docs | 559 | 19K | NeMo Relay Observability |
| `plugins/observability/nemo_relay/__init__.py` | python | 962 | 35K | nemo_relay — optional Chiper plugin for NeMo Relay observability. |
| `plugins/observability/nemo_relay/plugin.yaml` | yaml | 20 | 564B |  |
| `plugins/platforms/discord/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/discord/adapter.py` | python | 6801 | 299K | symbols: async def _wait_for_ready_or_bot_exit, def _find_discord_windows_bundled_opus, def _clean_discord_id, def check_discord_requirements |
| `plugins/platforms/discord/plugin.yaml` | yaml | 34 | 1K |  |
| `plugins/platforms/discord/voice_mixer.py` | python | 379 | 14K | symbols: def _require_numpy, class MixerChild, class VoiceMixer, def decode_to_pcm |
| `plugins/platforms/google_chat/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/google_chat/adapter.py` | python | 3348 | 143K | Google Chat platform adapter. Uses Google Cloud Pub/Sub (pull subscription) for inbound events and the Google Chat REST API for outbound messages. Pat |
| `plugins/platforms/google_chat/oauth.py` | python | 667 | 23K | User OAuth helper for the Google Chat gateway adapter. Google Chat's ``media.upload`` REST endpoint hard-rejects service-account authentication: "This |
| `plugins/platforms/google_chat/plugin.yaml` | yaml | 39 | 2K |  |
| `plugins/platforms/homeassistant/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/homeassistant/adapter.py` | python | 577 | 21K | Home Assistant platform adapter. Connects to the HA WebSocket API for real-time event monitoring. State-change events are converted to MessageEvent ob |
| `plugins/platforms/homeassistant/plugin.yaml` | yaml | 22 | 814B |  |
| `plugins/platforms/irc/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/irc/adapter.py` | python | 971 | 38K | IRC Platform Adapter for Chiper Agent. A plugin-based gateway adapter that connects to an IRC server and relays messages to/from the Chiper agent. Zer |
| `plugins/platforms/irc/plugin.yaml` | yaml | 54 | 2K |  |
| `plugins/platforms/line/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/line/adapter.py` | python | 1652 | 63K | LINE Messaging API platform adapter for Chiper Agent. A bundled platform plugin that runs an aiohttp webhook server, accepts LINE webhook events (sign |
| `plugins/platforms/line/plugin.yaml` | yaml | 65 | 3K |  |
| `plugins/platforms/mattermost/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/mattermost/adapter.py` | python | 1268 | 50K | Mattermost gateway adapter. Connects to a self-hosted (or cloud) Mattermost instance via its REST API (v4) and WebSocket for real-time events. No exte |
| `plugins/platforms/mattermost/plugin.yaml` | yaml | 49 | 2K |  |
| `plugins/platforms/ntfy/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/ntfy/adapter.py` | python | 593 | 22K | ntfy platform adapter (Chiper plugin). Subscribes to a topic on ntfy.sh or any self-hosted ntfy server via HTTP streaming (``/json`` endpoint with ``p |
| `plugins/platforms/ntfy/plugin.yaml` | yaml | 56 | 2K |  |
| `plugins/platforms/photon/README.md` | docs | 179 | 10K | Photon iMessage platform plugin |
| `plugins/platforms/photon/__init__.py` | python | 4 | 116B | Photon Spectrum (iMessage) platform plugin entry point. |
| `plugins/platforms/photon/adapter.py` | python | 1586 | 62K | Photon Spectrum (iMessage) platform adapter for Chiper Agent. Both directions of traffic flow through a small supervised Node sidecar (see ``sidecar/i |
| `plugins/platforms/photon/auth.py` | python | 1046 | 37K | Photon Dashboard API client + device-code login flow. This module is pure Python — it intentionally does not depend on ``spectrum-ts``. Every manageme |
| `plugins/platforms/photon/cli.py` | python | 439 | 17K | ``chiper photon ...`` CLI subcommands — registered by the plugin via ``ctx.register_cli_command()``. Subcommands: setup full first-time setup (device  |
| `plugins/platforms/photon/plugin.yaml` | yaml | 88 | 4K |  |
| `plugins/platforms/photon/sidecar/README.md` | docs | 52 | 2K | Photon sidecar |
| `plugins/platforms/photon/sidecar/index.mjs` | js | 720 | 25K | Chiper Agent — Photon Spectrum sidecar Spawned by `plugins/platforms/photon/adapter.py` to bridge BOTH directions of messaging to Photon's Spectrum pl |
| `plugins/platforms/photon/sidecar/package-lock.json` | json | 1730 | 62K |  |
| `plugins/platforms/photon/sidecar/package.json` | json | 25 | 686B |  |
| `plugins/platforms/photon/sidecar/patch-spectrum-mixed-attachments.mjs` | js | 155 | 7K | Patch spectrum-ts' iMessage inbound mapper until upstream preserves mixed text + attachment Apple events. The current spectrum-ts mapper returns only  |
| `plugins/platforms/simplex/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/simplex/adapter.py` | python | 1313 | 50K | SimpleX Chat platform adapter (Chiper plugin). Connects to a simplex-chat daemon running in WebSocket mode. Inbound messages arrive via a persistent W |
| `plugins/platforms/simplex/plugin.yaml` | yaml | 56 | 2K |  |
| `plugins/platforms/teams/__init__.py` | python | 3 | 54B |  |
| `plugins/platforms/teams/adapter.py` | python | 1367 | 55K | Microsoft Teams platform adapter for Chiper Agent. Uses the microsoft-teams-apps SDK for authentication and activity processing. Runs an aiohttp webho |
| `plugins/platforms/teams/plugin.yaml` | yaml | 48 | 2K |  |
| `plugins/plugin_utils.py` | python | 135 | 5K | Shared concurrency helpers for plugin authors. The most common plugin footgun is the lazy process-wide singleton: _client = None def get_client(): glo |
| `plugins/security-guidance/LICENSE` | other | 202 | 11K |  |
| `plugins/security-guidance/NOTICE` | other | 30 | 1K |  |
| `plugins/security-guidance/README.md` | docs | 88 | 4K | security-guidance |
| `plugins/security-guidance/__init__.py` | python | 259 | 10K | security-guidance plugin — fast pattern-matched security warnings on file writes. Wires one behaviour: * ``transform_tool_result`` hook — scans the *c |
| `plugins/security-guidance/patterns.py` | python | 368 | 18K | Regex-based security pattern definitions for the security-guidance plugin. Pure data + one pure helper. No env-var reads, no I/O — kept side-effect-fr |
| `plugins/security-guidance/plugin.yaml` | yaml | 7 | 620B |  |
| `plugins/spotify/__init__.py` | python | 66 | 3K | Spotify integration plugin — bundled, auto-loaded. Registers 7 tools (playback, devices, queue, search, playlists, albums, library) into the ``spotify |
| `plugins/spotify/client.py` | python | 435 | 15K | Thin Spotify Web API helper used by Chiper native tools. |
| `plugins/spotify/plugin.yaml` | yaml | 13 | 456B |  |
| `plugins/spotify/tools.py` | python | 454 | 19K | Native Spotify tools for Chiper (registered via plugins/spotify). |
| `plugins/teams_pipeline/__init__.py` | python | 23 | 772B | Teams meeting pipeline plugin. Registers only operator-facing CLI surfaces. The agent should invoke these via the terminal tool; no model tools are ad |
| `plugins/teams_pipeline/cli.py` | python | 461 | 18K | CLI commands for the Teams meeting pipeline plugin. |
| `plugins/teams_pipeline/meetings.py` | python | 333 | 12K | Graph-backed Teams meeting helpers for the plugin runtime. |
| `plugins/teams_pipeline/models.py` | python | 350 | 15K | Normalized models for the Teams meeting pipeline plugin. |
| `plugins/teams_pipeline/pipeline.py` | python | 689 | 29K | Pipeline orchestration for Microsoft Teams meeting summaries. |
| `plugins/teams_pipeline/plugin.yaml` | yaml | 9 | 269B |  |
| `plugins/teams_pipeline/runtime.py` | python | 135 | 5K | Gateway runtime wiring for the Teams meeting pipeline plugin. |
| `plugins/teams_pipeline/store.py` | python | 193 | 7K | Durable local state for the Teams pipeline plugin. |
| `plugins/teams_pipeline/subscriptions.py` | python | 249 | 8K | Microsoft Graph subscription helpers for the Teams pipeline plugin. |
| `plugins/video_gen/fal/__init__.py` | python | 620 | 23K | FAL.ai video generation backend. User-facing surface: pick a **model family** (e.g. "Pixverse v6", "Veo 3.1", "Seedance 2.0", "Kling v3 4K", "LTX 2.3" |
| `plugins/video_gen/fal/plugin.yaml` | yaml | 7 | 243B |  |
| `plugins/video_gen/xai/__init__.py` | python | 504 | 17K | xAI Grok-Imagine video generation backend. Surface: text-to-video and image-to-video (animate an input image) through xAI's ``/videos/generations`` en |
| `plugins/video_gen/xai/plugin.yaml` | yaml | 7 | 250B |  |
| `plugins/web/__init__.py` | python | 7 | 294B |  |
| `plugins/web/brave_free/__init__.py` | python | 14 | 484B | Brave Search (free tier) plugin — bundled, auto-loaded. Mirrors the ``plugins/image_gen/openai/`` layout: ``provider.py`` holds the provider class, `` |
| `plugins/web/brave_free/plugin.yaml` | yaml | 7 | 288B |  |
| `plugins/web/brave_free/provider.py` | python | 137 | 4K | Brave Search (free tier) — plugin form. Subclasses :class:`agent.web_search_provider.WebSearchProvider` (the plugin-facing ABC). The legacy in-tree mo |
| `plugins/web/ddgs/__init__.py` | python | 15 | 517B | DuckDuckGo search plugin — bundled, auto-loaded. Backed by the community ``ddgs`` Python package which scrapes DDG's HTML results page. No API key req |
| `plugins/web/ddgs/plugin.yaml` | yaml | 7 | 215B |  |
| `plugins/web/ddgs/provider.py` | python | 104 | 4K | DuckDuckGo search — plugin form (via the ``ddgs`` package). Subclasses the plugin-facing :class:`agent.web_search_provider.WebSearchProvider`. The leg |
| `plugins/web/exa/__init__.py` | python | 15 | 475B | Exa web search + extract plugin — bundled, auto-loaded. Backed by the official Exa SDK (``exa-py``). Both search and extract are sync; the dispatcher  |
| `plugins/web/exa/plugin.yaml` | yaml | 7 | 196B |  |
| `plugins/web/exa/provider.py` | python | 212 | 7K | Exa web search + content extraction — plugin form. Subclasses :class:`agent.web_search_provider.WebSearchProvider`. Uses the official Exa SDK (``exa-p |
| `plugins/web/firecrawl/__init__.py` | python | 28 | 1K | Firecrawl web search + extract plugin — bundled, auto-loaded. Largest single plugin in this PR. Captures everything the previous inline implementation |
| `plugins/web/firecrawl/plugin.yaml` | yaml | 7 | 364B |  |
| `plugins/web/firecrawl/provider.py` | python | 594 | 22K | Firecrawl web search + extract — plugin form. Subclasses :class:`agent.web_search_provider.WebSearchProvider`. This is the largest provider migrated i |
| `plugins/web/parallel/__init__.py` | python | 16 | 573B | Parallel.ai web search + extract plugin — bundled, auto-loaded. First plugin in this repo to expose an async :meth:`extract` — Parallel's SDK is async |
| `plugins/web/parallel/plugin.yaml` | yaml | 7 | 316B |  |
| `plugins/web/parallel/provider.py` | python | 291 | 10K | Parallel.ai web search + content extraction — plugin form. Subclasses :class:`agent.web_search_provider.WebSearchProvider`. Uses two distinct Parallel |
| `plugins/web/searxng/__init__.py` | python | 15 | 493B | SearXNG search plugin — bundled, auto-loaded. Backed by a user-hosted SearXNG instance (URL configured via ``SEARXNG_URL``). Search-only — pair with a |
| `plugins/web/searxng/plugin.yaml` | yaml | 7 | 241B |  |
| `plugins/web/searxng/provider.py` | python | 153 | 4K | SearXNG search — plugin form. Subclasses :class:`agent.web_search_provider.WebSearchProvider`. Same JSON API call (``/search?format=json``), same resu |
| `plugins/web/tavily/__init__.py` | python | 10 | 325B | Tavily web search + extract plugin — bundled, auto-loaded. |
| `plugins/web/tavily/plugin.yaml` | yaml | 7 | 312B |  |
| `plugins/web/tavily/provider.py` | python | 220 | 7K | Tavily web search + content extraction — plugin form. Subclasses :class:`agent.web_search_provider.WebSearchProvider`. Two capabilities advertised: -  |
| `plugins/web/xai/__init__.py` | python | 14 | 457B | xAI web search plugin — bundled, auto-loaded. Mirrors the ``plugins/web/brave_free/`` layout: ``provider.py`` holds the provider class, ``__init__.py: |
| `plugins/web/xai/plugin.yaml` | yaml | 7 | 266B |  |
| `plugins/web/xai/provider.py` | python | 557 | 22K | xAI Web Search — plugin form. Routes ``web_search`` tool calls through xAI's agentic Web Search tool (server-side ``web_search`` on the Responses API) |

### `providers/` — 3 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `providers/README.md` | docs | 78 | 3K | providers/ |
| `providers/__init__.py` | python | 191 | 7K | Provider module registry. Provider profiles can live in two places: 1. Bundled plugins: ``plugins/model-providers/<name>/`` (shipped with chiper-agent |
| `providers/base.py` | python | 217 | 9K | Provider profile base class. A ProviderProfile declares everything about an inference provider in one place: auth, endpoints, client quirks, request-t |

### `scripts/` — 36 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `scripts/LIVETEST_README.md` | docs | 45 | 2K | Tool Search live test harness |
| `scripts/analyze_livetest.py` | python | 114 | 4K | Compare enabled vs disabled runs and produce a readable report. Reads scripts/out/_summary.json and the per-scenario JSONs, prints a side-by- side com |
| `scripts/benchmark_browser_eval.py` | python | 138 | 5K | Quick benchmark: subprocess eval vs supervisor-WS eval. Runs both paths against the same live Chrome and prints a comparison table. Not a pytest — a s |
| `scripts/branding-lint.py` | python | 246 | 7K | Branding Lint Rule — Scan repository for stale "chiper" references. Usage: python3 scripts/branding-lint.py # Scan entire repo python3 scripts/brandin |
| `scripts/build_model_catalog.py` | python | 95 | 3K | Build the Chiper Model Catalog — a centralized JSON manifest of curated models. This script reads the in-repo hardcoded curated lists (``OPENROUTER_MO |
| `scripts/build_skills_index.py` | python | 425 | 16K | Build the Chiper Skills Index — a centralized JSON catalog of all skills. This script crawls every skill source (skills.sh, GitHub taps, official, cla |
| `scripts/check-windows-footguns.py` | python | 632 | 22K | Grep-based checker for Windows cross-platform footguns. Flags common patterns that break silently on Windows. Run before PRs — cheap, fast, catches re |
| `scripts/check_subprocess_stdin.py` | python | 177 | 6K | Check that subprocess calls in TUI-context code specify stdin=. When Chiper runs in TUI mode, the gateway child process communicates with the Node.js  |
| `scripts/chiper-gateway` | other | 416 | 12K |  |
| `scripts/contributor_audit.py` | python | 477 | 16K | Contributor Audit Script Cross-references git authors, Co-authored-by trailers, and salvaged PR descriptions to find any contributors missing from the |
| `scripts/discord-voice-doctor.py` | python | 396 | 12K | Discord Voice Doctor — diagnostic tool for voice channel support. Checks all dependencies, configuration, and bot permissions needed for Discord voice |
| `scripts/docker_config_migrate.py` | python | 67 | 2K | Run Docker boot-time config migrations safely. |
| `scripts/hooks/pre-commit-branding-check.sh` | shell | 145 | 4K | Pre-commit hook: Reject stale "chiper" branding in staged files. Install: cp scripts/hooks/pre-commit-branding-check.sh .git/hooks/pre-commit chmod +x |
| `scripts/install-bugbounty-tools.sh` | shell | 176 | 7K | Chiper Agent — Core Bug Bounty Tools Installer Installs essential offensive security tools: - apt: curl, nmap, sqlmap, hydra, whatweb, wafw00f, unzip, |
| `scripts/install-cyber-skills.sh` | shell | 130 | 6K | Chiper Cyber Skills Installer Helper Dipanggil oleh setup-chiper.sh saat proses setup |
| `scripts/install.cmd` | other | 0 | 1K |  |
| `scripts/install.ps1` | powershell | 3248 | 150K | Chiper Agent Installer for Windows Installation script for Windows (PowerShell). Uses uv for fast Python provisioning and package management. Usage: i |
| `scripts/install.sh` | shell | 2141 | 84K | Chiper Agent Installer Installation script for Linux, macOS, and Android/Termux. Uses uv for desktop/server installs and Python's stdlib venv + pip on |
| `scripts/install_psutil_android.py` | python | 102 | 3K | Install psutil on Termux/Android by patching upstream platform detection. psutil's setup currently gates Linux sources behind ``sys.platform.startswit |
| `scripts/keystroke_diagnostic.py` | python | 81 | 3K | Diagnose how prompt_toolkit identifies keystrokes in the current terminal. Useful when adding a keybinding to Chiper (or any prompt_toolkit app) and y |
| `scripts/kill_modal.sh` | shell | 34 | 1K | Kill all running Modal apps (sandboxes, deployments, etc.) Usage: bash scripts/kill_modal.sh          # Stop chiper-agent sandboxes bash scripts/kill_ |
| `scripts/lib/node-bootstrap.sh` | shell | 273 | 10K | scripts/lib/node-bootstrap.sh ---------------------------------------------------------------------------- Sourceable helper: ensure Node.js >= MIN_VE |
| `scripts/lint_diff.py` | python | 207 | 7K | Diff ruff + ty diagnostic reports between two git refs. Produces a Markdown summary suitable for `$GITHUB_STEP_SUMMARY` and for PR comments. Compares  |
| `scripts/profile-tui.py` | python | 625 | 23K | Drive the Chiper TUI under CHIPER_DEV_PERF and summarize the pipeline. Usage: scripts/profile-tui.py [--session SID] [--hold KEY] [--seconds N] [--rat |
| `scripts/release.py` | python | 2182 | 107K | Chiper Agent Release Script Generates changelogs and creates GitHub releases with CalVer tags. Usage: # Preview changelog (dry run) python scripts/rel |
| `scripts/run_tests.sh` | shell | 79 | 3K | Canonical test runner for chiper-agent. Run this instead of calling `pytest` directly to guarantee your local run matches CI behavior. What this scrip |
| `scripts/run_tests_parallel.py` | python | 862 | 34K | Per-file parallel test runner. The minimum-viable replacement for pytest-xdist + a subprocess-isolation plugin. Discovers test files under ``tests/``  |
| `scripts/sample_and_compress.py` | python | 409 | 13K | Sample and Compress HuggingFace Datasets Downloads trajectories from multiple HuggingFace datasets, randomly samples them, and runs trajectory compres |
| `scripts/setup_open_webui.sh` | shell | 349 | 10K | symbols: log(), require_cmd(), choose_python(), upsert_env() |
| `scripts/tests/test-install-ps1-stage-protocol.ps1` | powershell | 134 | 6K | Smoke tests for the install.ps1 stage protocol. Run from a PowerShell prompt: powershell -NoProfile -ExecutionPolicy Bypass -File scripts/tests/test-i |
| `scripts/tool_search_livetest.py` | python | 549 | 21K | Live test harness for Chiper Agent's Tool Search feature. Spins up a real AIAgent against a real model, registers ~20 fake "MCP" tools with realistic  |
| `scripts/whatsapp-bridge/allowlist.js` | js | 88 | 2K | symbols: export normalizeWhatsAppIdentifier, export parseAllowedUsers, export expandWhatsAppIdentifiers, export matchesAllowedUser |
| `scripts/whatsapp-bridge/allowlist.test.mjs` | js | 80 | 4K |  |
| `scripts/whatsapp-bridge/bridge.js` | js | 750 | 27K |  |
| `scripts/whatsapp-bridge/package-lock.json` | json | 2141 | 75K |  |
| `scripts/whatsapp-bridge/package.json` | json | 19 | 470B |  |

### `tests/` — 1,602 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `tests/__init__.py` | test | 0 | 0B |  |
| `tests/acp/__init__.py` | test | 0 | 0B |  |
| `tests/acp/test_approval_isolation.py` | test | 243 | 9K | Tests for GHSA-96vc-wcxf-jjff and GHSA-qg5c-hvr5-hjgr. Two related ACP approval-flow issues: - 96vc: ACP didn't set CHIPER_EXEC_ASK, so `check_all_com |
| `tests/acp/test_auth.py` | test | 102 | 4K | Tests for acp_adapter.auth — provider detection. |
| `tests/acp/test_edit_approval.py` | test | 207 | 6K | Tests for ACP pre-edit approval gating. |
| `tests/acp/test_entry.py` | test | 155 | 5K | Tests for acp_adapter.entry startup wiring. |
| `tests/acp/test_events.py` | test | 422 | 16K | Tests for acp_adapter.events — callback factories for ACP notifications. |
| `tests/acp/test_mcp_e2e.py` | test | 362 | 14K | End-to-end tests for ACP MCP server registration and tool-result reporting. Exercises the full flow through the ACP server layer: new_session(mcpServe |
| `tests/acp/test_permissions.py` | test | 233 | 8K | Tests for acp_adapter.permissions. |
| `tests/acp/test_ping_suppression.py` | test | 210 | 7K | Tests for acp_adapter.entry._BenignProbeMethodFilter. Covers both the isolated filter logic and the full end-to-end path where a client sends a bare J |
| `tests/acp/test_registry_manifest.py` | test | 90 | 3K | Tests for ACP Registry metadata shipped with Chiper. |
| `tests/acp/test_server.py` | test | 1862 | 75K | Tests for acp_adapter.server — ChiperACPAgent ACP server. |
| `tests/acp/test_session.py` | test | 603 | 24K | Tests for acp_adapter.session — SessionManager and SessionState. |
| `tests/acp/test_session_db_private_access.py` | test | 201 | 7K | Tests for the update_session_meta fix. Verifies that: 1. SessionDB.update_session_meta() exists and works correctly via the public _execute_write path |
| `tests/acp/test_session_provenance.py` | test | 103 | 3K | Tests for ACP session-provenance derivation (issue #33617). Exercises acp_adapter.provenance against a real SessionDB — no mocks — covering the accept |
| `tests/acp/test_tools.py` | test | 638 | 27K | Tests for acp_adapter.tools — tool kind mapping and ACP content building. |
| `tests/acp_adapter/test_acp_commands.py` | test | 198 | 6K | symbols: class FakeAgent, class CaptureConn, class NoopDb, def make_agent_and_state |
| `tests/acp_adapter/test_acp_images.py` | test | 159 | 5K | symbols: def test_acp_image_blocks_convert_to_openai_multimodal_content, def test_text_only_acp_blocks_stay_string_for_legacy_prompt_path, def test_ac |
| `tests/acp_adapter/test_detect_provider_entra.py` | test | 87 | 3K | Regression tests for ACP adapter detection under Azure Foundry Entra ID. The ACP adapter's ``detect_provider`` previously gated on ``isinstance(api_ke |
| `tests/agent/__init__.py` | test | 0 | 0B |  |
| `tests/agent/lsp/__init__.py` | test | 1 | 44B | Pytest helpers for LSP-related tests. |
| `tests/agent/lsp/_mock_lsp_server.py` | test | 159 | 5K | A minimal in-process LSP server used by tests. Speaks just enough LSP to drive :class:`agent.lsp.client.LSPClient` through a full lifecycle: ``initial |
| `tests/agent/lsp/test_backend_gate.py` | test | 106 | 4K | Integration test: LSP layer is skipped on non-local backends. The host-side LSP server can't see files inside a Docker/Modal/SSH sandbox. When the age |
| `tests/agent/lsp/test_broken_set.py` | test | 210 | 7K | Tests for the broken-set short-circuit added to handle outer-timeout failures. When ``snapshot_baseline`` or ``get_diagnostics_sync`` time out from th |
| `tests/agent/lsp/test_client_e2e.py` | test | 143 | 5K | End-to-end client tests against the in-process mock LSP server. Spins up :file:`_mock_lsp_server.py` as an actual subprocess, drives it through real L |
| `tests/agent/lsp/test_delta_key.py` | test | 262 | 10K | Tests for cross-edit LSP delta filtering. The delta-filter contract spans three pieces: 1. ``agent.lsp.manager._diag_key`` — strict equality key inclu |
| `tests/agent/lsp/test_diagnostics_field.py` | test | 142 | 5K | Tests for the ``lsp_diagnostics`` field on WriteResult / PatchResult. The field exists so the agent can read syntax errors (``lint``) and semantic err |
| `tests/agent/lsp/test_eventlog.py` | test | 199 | 7K | Tests for the structured logging dedup model. The contract: a 1000-write session in one project should emit exactly ONE INFO line ("active for <root>" |
| `tests/agent/lsp/test_install_and_lint_fixes.py` | test | 320 | 12K | Tests for follow-up fixes to the LSP integration (PR after #24168). Covers: 1. ``typescript-language-server`` install recipe pulls in ``typescript`` a |
| `tests/agent/lsp/test_lifecycle.py` | test | 144 | 5K | Tests for service-singleton lifecycle: atexit handler, idempotent shutdown. These cover the exit-cleanup behavior added to plug the language-server pr |
| `tests/agent/lsp/test_protocol.py` | test | 197 | 6K | Tests for the LSP protocol framing layer. The framer is small but load-bearing — Content-Length parsing is the single most common reason for hand-roll |
| `tests/agent/lsp/test_reporter.py` | test | 93 | 3K | Tests for the diagnostic reporter (formatting layer). |
| `tests/agent/lsp/test_service.py` | test | 176 | 5K | Tests for the synchronous LSPService wrapper. Drives the service through ``snapshot_baseline`` → ``get_diagnostics_sync`` against the mock LSP server, |
| `tests/agent/lsp/test_shell_linter_lsp_skip.py` | test | 210 | 9K | Skip the per-file shell linter when LSP will handle the same file. The per-file ``npx tsc --noEmit FILE.ts`` shell linter cannot see ``tsconfig.json`` |
| `tests/agent/lsp/test_workspace.py` | test | 139 | 4K | Tests for workspace + project-root resolution. |
| `tests/agent/test_anthropic_adapter.py` | test | 2168 | 90K | Tests for agent/anthropic_adapter.py — Anthropic Messages API adapter. |
| `tests/agent/test_anthropic_keychain.py` | test | 163 | 8K | Tests for Bug #12905 fixes in agent/anthropic_adapter.py — macOS Keychain support. |
| `tests/agent/test_anthropic_kwargs_sanitize.py` | test | 94 | 3K | Tests for sanitize_anthropic_kwargs (#31673). Guards the Anthropic Messages dispatch boundary against Responses-API-only kwargs (``instructions``, ``i |
| `tests/agent/test_anthropic_mcp_prefix_strip.py` | test | 255 | 11K | Tests for GH-25255: Anthropic OAuth ``mcp__`` tool-name round-trip. Anthropic's subscription/OAuth billing classifier treats a **single-underscore** ` |
| `tests/agent/test_anthropic_oauth_pkce.py` | test | 176 | 6K | Regression tests for the Anthropic OAuth PKCE flow. Guards against re-introducing the bug where the PKCE ``code_verifier`` was reused as the OAuth ``s |
| `tests/agent/test_anthropic_output_field_leak.py` | test | 96 | 4K | Regression: output-only SDK fields must not leak into Anthropic request input. Reproduces HTTP 400 `messages.N.content.M.text.parsed_output: Extra inp |
| `tests/agent/test_anthropic_thinking_block_order.py` | test | 314 | 14K | Regression test for the Anthropic interleaved thinking-block 400. Reproduces: HTTP 400 ``messages.N.content.M: thinking or redacted_thinking blocks in |
| `tests/agent/test_arcee_trinity_overrides.py` | test | 159 | 6K | Tests for Arcee Trinity Large Thinking per-model overrides. Arcee Trinity Large Thinking is a reasoning model that wants: - Fixed temperature=0.5 (vs  |
| `tests/agent/test_async_utils.py` | test | 156 | 5K | Tests for agent.async_utils.safe_schedule_threadsafe. |
| `tests/agent/test_auxiliary_client.py` | test | 3944 | 170K | Tests for agent.auxiliary_client resolution chain, provider overrides, and model overrides. |
| `tests/agent/test_auxiliary_client_anthropic_custom.py` | test | 107 | 4K | Tests for agent.auxiliary_client._try_custom_endpoint's anthropic_messages branch. When a user configures a custom endpoint with ``api_mode: anthropic |
| `tests/agent/test_auxiliary_client_azure_foundry.py` | test | 349 | 14K | Tests for auxiliary client routing of the ``azure-foundry`` provider. Covers the dedicated branch in ``agent.auxiliary_client.resolve_provider_client` |
| `tests/agent/test_auxiliary_client_xai_oauth_recovery.py` | test | 153 | 6K | Tests for xAI OAuth 403 error recovery in auxiliary_client. xAI returns HTTP 403 (not 401) with "unauthenticated:bad-credentials" when an OAuth2 acces |
| `tests/agent/test_auxiliary_config_bridge.py` | test | 310 | 14K | Tests for auxiliary model config bridging — verifies that config.yaml values are properly mapped to environment variables by both CLI and gateway load |
| `tests/agent/test_auxiliary_main_first.py` | test | 500 | 21K | Regression tests for the ``auto`` → main-model-first policy. Prior to this change, aggregator users (OpenRouter / Chiper Portal) had aux tasks routed  |
| `tests/agent/test_auxiliary_named_custom_providers.py` | test | 493 | 21K | Tests for named custom provider and 'main' alias resolution in auxiliary_client. |
| `tests/agent/test_auxiliary_transport_autodetect.py` | test | 239 | 10K | Tests for transport auto-detection in agent.auxiliary_client. Auxiliary clients must pick the correct wire protocol (OpenAI chat.completions vs native |
| `tests/agent/test_auxiliary_user_default_headers.py` | test | 137 | 6K | Tests for user-configured ``model.default_headers`` in the auxiliary client. Companion to ``tests/run_agent/test_provider_attribution_headers.py`` (wh |
| `tests/agent/test_azure_identity_adapter.py` | test | 661 | 28K | Tests for the Microsoft Entra ID adapter (agent/azure_identity_adapter.py). Covers: - Scope resolution per Azure host shape - Display masking for call |
| `tests/agent/test_bedrock_1m_context.py` | test | 63 | 3K | Tests for the 1M-context beta header on AWS Bedrock Claude models. Claude Opus 4.6/4.7 and Sonnet 4.6 support a 1M context window, but on AWS Bedrock  |
| `tests/agent/test_bedrock_adapter.py` | test | 1714 | 72K | Tests for the AWS Bedrock Converse API adapter. Covers: - AWS credential detection and region resolution - Message format conversion (OpenAI → Convers |
| `tests/agent/test_bedrock_integration.py` | test | 592 | 26K | Integration tests for the AWS Bedrock provider wiring. Verifies that the Bedrock provider is correctly registered in the provider registry, model cata |
| `tests/agent/test_cascading_interrupt_6600.py` | test | 134 | 6K | Regression guard for the cascading-interrupt hang (PR #6600). Original diagnosis and fix by Kristian Vastveit (@kristianvast) in PR #6600, against the |
| `tests/agent/test_codex_cloudflare_headers.py` | test | 253 | 12K | Regression guard: Codex Cloudflare 403 mitigation headers. The ``chatgpt.com/backend-api/codex`` endpoint sits behind a Cloudflare layer that whitelis |
| `tests/agent/test_codex_responses_adapter.py` | test | 286 | 11K | symbols: def test_normalize_codex_response_drops_transient_rs_tmp_reasoning_items, def test_normalize_codex_response_treats_summary_only_reasoning_as_ |
| `tests/agent/test_codex_ttfb_watchdog.py` | test | 425 | 16K | Regression tests for the Codex time-to-first-byte (TTFB) watchdog. The chatgpt.com/backend-api/codex endpoint has an intermittent failure mode where i |
| `tests/agent/test_coding_context.py` | test | 451 | 20K | Tests for agent.coding_context — RuntimeMode seam, resolver, toolset, git probe. |
| `tests/agent/test_compress_focus.py` | test | 172 | 6K | Tests for focus_topic flowing through the compressor. Verifies that _generate_summary and compress accept and use the focus_topic parameter correctly. |
| `tests/agent/test_compressed_summary_metadata.py` | test | 93 | 3K | Regression tests for the compressed-summary metadata flag (#38389). The compressor marks summary messages with ``COMPRESSED_SUMMARY_METADATA_KEY`` so  |
| `tests/agent/test_compression_concurrent_fork.py` | test | 312 | 13K | Regression: prevent transcript fork when two paths compress the same session_id. Damien's incident (Discord, 2026-05-28): a long Chiper session in a D |
| `tests/agent/test_compression_logging_session_context.py` | test | 80 | 3K | Regression: compaction must move the LOGGING session context with the id. When ``compress_context`` rotates ``agent.session_id`` it updates the gatewa |
| `tests/agent/test_compressor_assistant_tail_anchor.py` | test | 518 | 22K | Regression coverage for #29824 — the WebUI session viewer (and TUI chat panel) was showing the ``[CONTEXT COMPACTION — REFERENCE ONLY]`` handoff block |
| `tests/agent/test_compressor_historical_media.py` | test | 266 | 10K | Tests for post-compression historical-media stripping. Port of Kilo-Org/kilocode#9434 (adapted for OpenAI-style message lists). Without this pass, tai |
| `tests/agent/test_compressor_image_tokens.py` | test | 140 | 6K | Tests for image-token accounting in the context compressor. Covers the native-image-routing PR's companion change: the compressor's multimodal message |
| `tests/agent/test_compressor_media_stripping.py` | test | 56 | 2K | Tests for MEDIA directive stripping in context compaction (#14665). MEDIA directives in assistant messages must not leak into compaction summaries — i |
| `tests/agent/test_context_compressor.py` | test | 2266 | 102K | Tests for agent/context_compressor.py — compression logic, thresholds, truncation fallback. |
| `tests/agent/test_context_compressor_cross_session_guard.py` | test | 145 | 6K | Tests for cross-session _previous_summary contamination bug (#38788). ContextCompressor._previous_summary is an instance variable that stores the prev |
| `tests/agent/test_context_compressor_summary_continuity.py` | test | 87 | 4K | Regression tests for iterative context-summary continuity. |
| `tests/agent/test_context_compressor_temporal_anchoring.py` | test | 114 | 4K | Tests for temporal anchoring in context-compaction summaries. The summarizer is handed the current date and instructed to rewrite completed actions as |
| `tests/agent/test_context_engine.py` | test | 250 | 9K | Tests for the ContextEngine ABC and plugin slot. |
| `tests/agent/test_context_engine_host_contract.py` | test | 289 | 10K | Regressions for the context-engine host contract. These tests pin the five generic host-side guarantees that external context engine plugins (e.g. chi |
| `tests/agent/test_context_references.py` | test | 355 | 11K | symbols: def _git, def sample_repo, def test_parse_typed_references_ignores_emails_and_handles, def test_parse_references_strips_trailing_punctuation |
| `tests/agent/test_copilot_acp_client.py` | test | 209 | 7K | Focused regressions for the Copilot ACP shim safety layer. |
| `tests/agent/test_copilot_acp_deprecation.py` | test | 77 | 3K | Tests for gh-copilot CLI deprecation detection and GitHub Models Azure URL mapping. |
| `tests/agent/test_credential_pool.py` | test | 3000 | 107K | Tests for multi-credential runtime pooling and rotation. |
| `tests/agent/test_credential_pool_routing.py` | test | 234 | 9K | Tests for credential pool preservation through turn config and 429 recovery. Covers: 1. CLI _resolve_turn_agent_config passes credential_pool to runti |
| `tests/agent/test_credits_cold_start.py` | test | 213 | 8K | Tests for cold-start credits hydration at session open. The L3 cold-start seed primes agent._credits_state from /api/oauth/account (or a CHIPER_DEV_CR |
| `tests/agent/test_credits_fixture_snapshot.py` | test | 67 | 3K | Tests for _snapshot_from_credits_state — the dev-fixture /usage renderer. ``build_nous_credits_snapshot`` maps a live portal account; ``_snapshot_from |
| `tests/agent/test_credits_policy.py` | test | 716 | 31K | Tests for evaluate_credits_notices — pure threshold reconciliation policy (L4.1). All tests use fresh latch = {"active": set(), "seen_below_90": False |
| `tests/agent/test_credits_tracker.py` | test | 909 | 37K | Tests for agent.credits_tracker — CreditsState + parse_credits_headers. Covers the 9-state matrix plus validation edge cases. All header values arrive |
| `tests/agent/test_credits_view.py` | test | 260 | 9K | Tests for the /credits command — shared view core + gateway handler. `/credits` is the focused money surface (balance in, top-up out). These tests exe |
| `tests/agent/test_crossloop_client_cache.py` | test | 183 | 8K | Tests for cross-loop client cache isolation fix (#2681). Verifies that _get_cached_client() returns different AsyncOpenAI clients when called from dif |
| `tests/agent/test_curator.py` | test | 1121 | 42K | Tests for agent/curator.py — orchestrator, idle gating, state transitions. LLM spawning is never exercised here — `_run_llm_review` is monkeypatched s |
| `tests/agent/test_curator_activity.py` | test | 56 | 2K | Regression tests for curator skill activity timestamps. |
| `tests/agent/test_curator_backup.py` | test | 653 | 25K | Tests for agent/curator_backup.py — snapshot + rollback of the skills tree. |
| `tests/agent/test_curator_classification.py` | test | 1125 | 41K | Tests for the curator consolidated-vs-pruned classifier. The classifier splits skills that disappeared between the before/after snapshots into two buc |
| `tests/agent/test_curator_reports.py` | test | 435 | 16K | Tests for the curator per-run report writer (run.json + REPORT.md). Reports live under ``~/.chiper/logs/curator/{YYYYMMDD-HHMMSS}/`` alongside the sta |
| `tests/agent/test_custom_pool_mismatch_guard.py` | test | 103 | 4K | Regression tests for the credential-pool provider-mismatch guard with custom providers (Bernard's Fireworks report, June 2026). Custom endpoints carry |
| `tests/agent/test_custom_provider_extra_body.py` | test | 93 | 2K | symbols: def test_custom_provider_extra_body_merges_into_request_overrides, def test_custom_provider_extra_body_preserves_caller_override, def test_cu |
| `tests/agent/test_custom_providers_vision.py` | test | 263 | 9K | Tests for custom_providers[].models[].supports_vision override (#41036). When a named custom provider declares per-model supports_vision via the legac |
| `tests/agent/test_deepseek_anthropic_thinking.py` | test | 242 | 10K | Regression guard: preserve thinking blocks on DeepSeek's /anthropic endpoint. DeepSeek's ``api.deepseek.com/anthropic`` route speaks the Anthropic Mes |
| `tests/agent/test_direct_provider_url_detection.py` | test | 27 | 732B | symbols: def _agent_with_base_url, def test_direct_openai_url_requires_openai_host, def test_direct_openai_url_ignores_path_segment_match, def test_di |
| `tests/agent/test_display.py` | test | 313 | 11K | Tests for agent/display.py — build_tool_preview() and inline diff previews. |
| `tests/agent/test_display_emoji.py` | test | 123 | 5K | Tests for get_tool_emoji in agent/display.py — skin + registry integration. |
| `tests/agent/test_display_todo_progress.py` | test | 242 | 10K | Tests for get_cute_tool_message todo progress display. Verifies the completion status rendering (done/total ✓) on all three todo tool call paths: read |
| `tests/agent/test_display_tool_failure.py` | test | 184 | 7K | Tests for _detect_tool_failure + _trim_error + get_cute_tool_message inline failure suffix rendering. Covers the user-visible promise: when a tool fai |
| `tests/agent/test_empty_tool_name_loop_dampening.py` | test | 183 | 7K | Regression for #47967 — empty-name phantom tool calls. Weak open models (mimo, nemotron-class) that see tool-call XML/JSON sitting in file contents or |
| `tests/agent/test_error_classifier.py` | test | 1656 | 69K | Tests for agent.error_classifier — structured API error classification. |
| `tests/agent/test_external_skills.py` | test | 156 | 6K | Tests for external skill directories (skills.external_dirs config). |
| `tests/agent/test_external_skills_dirs_cache.py` | test | 148 | 5K | Guards for ``get_external_skills_dirs`` mtime-based memo. ``get_external_skills_dirs()`` is called once per skill during banner construction and tool  |
| `tests/agent/test_file_safety.py` | test | 148 | 6K | Tests for agent/file_safety.py read guards — env file blocking. Run with: python -m pytest tests/agent/test_file_safety.py -v |
| `tests/agent/test_file_safety_container_mirror.py` | test | 106 | 4K | Tests for the container-context sandbox-mirror guard (#32049 follow-up). Brian's shape-based guard (#32213) catches paths that carry the full ``…/sand |
| `tests/agent/test_file_safety_credentials.py` | test | 339 | 12K | Tests for CHIPER_HOME credential-file read blocking in file_safety. Regression for https://github.com/iamtubasya/chiper-agent.git/issues/17656 — ``rea |
| `tests/agent/test_file_safety_cross_profile.py` | test | 218 | 9K | Tests for the cross-Chiper-profile write guard in agent/file_safety. The guard fires when a tool tries to write into another Chiper profile's skills/p |
| `tests/agent/test_file_safety_sandbox_mirror.py` | test | 224 | 9K | Tests for the sandbox-mirror write guard in agent/file_safety. The guard fires when a tool tries to write into the per-task mirror directory created b |
| `tests/agent/test_gemini_cloudcode.py` | test | 1225 | 46K | Tests for the google-gemini-cli OAuth + Code Assist inference provider. Covers: - agent/google_oauth.py — PKCE, credential I/O with packed refresh for |
| `tests/agent/test_gemini_fast_fallback.py` | test | 78 | 3K | Regression tests for #13636 — CloudCode / Gemini CLI rate-limit fallback. _pool_may_recover_from_rate_limit() is the hinge between credential-pool rot |
| `tests/agent/test_gemini_free_tier_gate.py` | test | 165 | 6K | Tests for Gemini free-tier detection and blocking. |
| `tests/agent/test_gemini_native_adapter.py` | test | 410 | 14K | Tests for the native Google AI Studio Gemini adapter. |
| `tests/agent/test_gemini_schema.py` | test | 140 | 6K | Tests for agent.gemini_schema — OpenAI→Gemini tool parameter translation. |
| `tests/agent/test_i18n.py` | test | 229 | 9K | Tests for agent.i18n -- catalog parity, fallback, language resolution. |
| `tests/agent/test_image_gen_registry.py` | test | 111 | 4K | Tests for agent/image_gen_registry.py — provider registration & active lookup. |
| `tests/agent/test_image_routing.py` | test | 638 | 28K | Tests for agent/image_routing.py — the per-turn image input mode decision. |
| `tests/agent/test_insights.py` | test | 732 | 29K | Tests for agent/insights.py — InsightsEngine analytics and reporting. |
| `tests/agent/test_jiter_preload.py` | test | 25 | 793B | symbols: def test_preload_jiter_native_extension_loads_sdk_parser_dependency, def test_preload_jiter_native_extension_is_best_effort |
| `tests/agent/test_kimi_coding_anthropic_thinking.py` | test | 212 | 9K | Regression guard: don't send Anthropic ``thinking`` to Kimi's /coding endpoint. Kimi's ``api.kimi.com/coding`` endpoint speaks the Anthropic Messages  |
| `tests/agent/test_last_total_tokens.py` | test | 22 | 937B | Test that last_total_tokens is correctly set by ContextCompressor. |
| `tests/agent/test_local_stream_timeout.py` | test | 140 | 6K | Tests for local provider stream read timeout auto-detection. When a local LLM provider is detected (Ollama, llama.cpp, vLLM, etc.), the httpx stream r |
| `tests/agent/test_markdown_tables.py` | test | 312 | 10K | Tests for `agent.markdown_tables.realign_markdown_tables`. These cover the alignment guarantee on CJK / wide-character tables and the conservative no- |
| `tests/agent/test_memory_async_sync.py` | test | 138 | 4K | Regression guard: end-of-turn memory sync must not block the turn. Before this fix, ``MemoryManager.sync_all`` / ``queue_prefetch_all`` looped ``provi |
| `tests/agent/test_memory_provider.py` | test | 1493 | 60K | Tests for the memory provider interface, manager, and builtin provider. |
| `tests/agent/test_memory_session_switch.py` | test | 329 | 12K | Tests for the on_session_switch hook and session_id propagation. Covers #6672: memory providers must be notified when AIAgent.session_id rotates mid-p |
| `tests/agent/test_memory_skill_scaffolding.py` | test | 161 | 6K | MemoryManager strips slash-skill scaffolding for every provider. When a user invokes a /skill or /bundle, Chiper expands the turn into a model-facing  |
| `tests/agent/test_memory_user_id.py` | test | 358 | 12K | Tests for per-user memory scoping via user_id threading. Verifies that gateway user_id flows from AIAgent -> MemoryManager -> plugins, so each gateway |
| `tests/agent/test_minimax_auxiliary_url.py` | test | 42 | 2K | Tests for MiniMax auxiliary client URL normalization. MiniMax and MiniMax-CN set inference_base_url to the /anthropic path. The auxiliary client uses  |
| `tests/agent/test_minimax_provider.py` | test | 459 | 21K | Tests for MiniMax provider hardening — context lengths, thinking, catalog, beta headers, transport. |
| `tests/agent/test_model_metadata.py` | test | 1526 | 66K | Tests for agent/model_metadata.py — token estimation, context lengths, probing, caching, and error parsing. Coverage levels: Token estimation — concre |
| `tests/agent/test_model_metadata_local_ctx.py` | test | 597 | 25K | Tests for _query_local_context_length and the local server fallback in get_model_context_length. All tests use synthetic inputs — no filesystem or liv |
| `tests/agent/test_model_metadata_ssl.py` | test | 90 | 3K | Tests for _resolve_requests_verify() env var precedence. Verifies that custom provider `/models` fetches honour the three supported CA bundle env vars |
| `tests/agent/test_models_dev.py` | test | 403 | 15K | Tests for agent.models_dev — models.dev registry integration. |
| `tests/agent/test_moonshot_schema.py` | test | 448 | 16K | Tests for Moonshot/Kimi flavored-JSON-Schema sanitizer. Moonshot's tool-parameter validator rejects several shapes that the rest of the JSON Schema ec |
| `tests/agent/test_non_stream_stale_timeout.py` | test | 190 | 7K | Tests for the non-stream stale-call detector context estimator. Covers: - ``estimate_request_context_tokens`` for Chat Completions, Responses API, bar |
| `tests/agent/test_nous_credits_gauge.py` | test | 150 | 6K | Tests for the Chiper-credits subscription % gauge in build_nous_credits_snapshot. Covers the monthly_credits denominator path added when the portal /a |
| `tests/agent/test_nous_credits_snapshot.py` | test | 165 | 5K | Tests for build_nous_credits_snapshot (L6-A, magnitudes-only). |
| `tests/agent/test_nous_oauth_401_guidance.py` | test | 71 | 3K | Tests for the Chiper OAuth 401 actionable-guidance branch in ``agent.conversation_loop.run_conversation``. Source-inspection style (matches ``test_gem |
| `tests/agent/test_nous_rate_guard.py` | test | 391 | 15K | Tests for agent/CHIPER_rate_guard.py — cross-session Chiper Portal rate limit guard. |
| `tests/agent/test_onboarding.py` | test | 311 | 11K | Tests for agent/onboarding.py — contextual first-touch hint helpers. |
| `tests/agent/test_openrouter_response_cache.py` | test | 284 | 12K | Tests for OpenRouter response caching header injection. |
| `tests/agent/test_plugin_llm.py` | test | 990 | 36K | Unit tests for the plugin LLM facade (``agent.plugin_llm``). These tests exercise the trust gate, JSON parsing, schema validation, image input encodin |
| `tests/agent/test_portal_tags.py` | test | 61 | 2K | Tests for agent.portal_tags — Chiper Portal request tag contract. |
| `tests/agent/test_prompt_builder.py` | test | 1550 | 66K | Tests for agent/prompt_builder.py — context scanning, truncation, skills index. |
| `tests/agent/test_prompt_caching.py` | test | 141 | 5K | Tests for agent/prompt_caching.py — Anthropic cache control injection. |
| `tests/agent/test_proxy_and_url_validation.py` | test | 68 | 2K | Tests for malformed proxy env var and base URL validation. Salvaged from PR #6403 by MestreY0d4-Uninter — validates that the agent surfaces clear erro |
| `tests/agent/test_rate_limit_tracker.py` | test | 209 | 7K | Tests for agent.rate_limit_tracker — header parsing and formatting. |
| `tests/agent/test_redact.py` | test | 488 | 18K | Tests for agent.redact -- secret masking in logs and output. |
| `tests/agent/test_resume_stale_active_task.py` | test | 148 | 7K | Regression coverage for #35344: a resumed session must not let a stale historical task snapshot from an inherited compaction handoff hijack the reply  |
| `tests/agent/test_runtime_cwd.py` | test | 129 | 5K | Tests for agent/runtime_cwd.py — the single source of truth for the agent working directory. |
| `tests/agent/test_save_url_image.py` | test | 168 | 6K | Direct tests for ``agent.image_gen_provider.save_url_image`` (#26942). These exercise the helper against a real in-process HTTP server — no ``requests |
| `tests/agent/test_set_runtime_main_custom_provider.py` | test | 226 | 9K | Regression test: set_runtime_main() must pass base_url/api_key/api_mode so that _resolve_auto() can route custom: providers in Step 1. Fixes https://g |
| `tests/agent/test_shell_hooks.py` | test | 737 | 28K | Tests for the shell-hooks subprocess bridge (agent.shell_hooks). These tests focus on the pure translation layer — JSON serialisation, JSON parsing, m |
| `tests/agent/test_shell_hooks_consent.py` | test | 312 | 12K | Consent-flow tests for the shell-hook allowlist. Covers the prompt/non-prompt decision tree: TTY vs non-TTY, and the three accept-hooks channels (--ac |
| `tests/agent/test_skill_bundles.py` | test | 336 | 12K | Tests for agent/skill_bundles.py — YAML-defined skill bundles. |
| `tests/agent/test_skill_commands.py` | test | 805 | 32K | Tests for agent/skill_commands.py — skill slash command scanning and platform filtering. |
| `tests/agent/test_skill_commands_reload.py` | test | 160 | 6K | Tests for ``agent.skill_commands.reload_skills``. Covers the helper that powers ``/reload-skills`` (CLI + gateway slash command). The helper rescans t |
| `tests/agent/test_skill_utils.py` | test | 321 | 12K | Tests for agent/skill_utils.py. |
| `tests/agent/test_soul_seeding.py` | test | 255 | 10K | Regression tests: bundled souls must survive a non-editable install. Bug being locked down --------------------- ``agent/soul_manager.py:ensure_defaul |
| `tests/agent/test_soul_skill_masking.py` | test | 140 | 7K | Tests for Soul-Scoped Skill Masking architecture. Verifies that each soul persona only sees and accesses its designated skills, while skills from othe |
| `tests/agent/test_ssl_ca_guard.py` | test | 82 | 3K | Tests for the preventive SSL CA bundle guard. |
| `tests/agent/test_stream_read_timeout_floor.py` | test | 111 | 5K | Stream read timeout must never preempt the stale-stream detector. Reasoning models (e.g. Opus) routinely pause mid-stream for minutes during extended  |
| `tests/agent/test_streaming_context_scrubber.py` | test | 249 | 10K | Unit tests for StreamingContextScrubber (agent/memory_manager.py). Regression coverage for #5719 — memory-context spans split across stream deltas mus |
| `tests/agent/test_subagent_progress.py` | test | 387 | 15K | Tests for subagent progress relay (issue #169). Verifies that: - KawaiiSpinner.print_above() works with and without active spinner - _build_child_prog |
| `tests/agent/test_subagent_stop_hook.py` | test | 224 | 8K | Tests for the subagent_stop hook event. Covers wire-up from tools.delegate_tool.delegate_task: * fires once per child in both single-task and batch mo |
| `tests/agent/test_subdirectory_hints.py` | test | 327 | 14K | Tests for progressive subdirectory hint discovery. |
| `tests/agent/test_summary_prefix_semantics.py` | test | 116 | 5K | Pin the semantics of SUMMARY_PREFIX so the compaction handoff doesn't re-introduce conflicting instructions. Background: SUMMARY_PREFIX previously con |
| `tests/agent/test_system_prompt.py` | test | 98 | 4K | Tests for agent/system_prompt.py — context-file cwd wiring. |
| `tests/agent/test_system_prompt_restore.py` | test | 265 | 11K | Tests for ``agent.conversation_loop._restore_or_build_system_prompt``. Validates the gateway DB-roundtrip path that keeps the system prompt byte-stabl |
| `tests/agent/test_think_scrubber.py` | test | 229 | 8K | Tests for StreamingThinkScrubber. These tests lock in the contract the scrubber must satisfy so downstream consumers (ACP, api_server, TTS, CLI, gatew |
| `tests/agent/test_title_generator.py` | test | 238 | 9K | Tests for agent.title_generator — auto-generated session titles. |
| `tests/agent/test_tool_dispatch_helpers.py` | test | 176 | 7K | Tests for the tool-result message builder — focuses on the untrusted-content delimiter wrapping that hardens against indirect prompt injection (#496). |
| `tests/agent/test_tool_guardrails.py` | test | 258 | 10K | Pure tool-call guardrail primitive tests. |
| `tests/agent/test_tool_result_classification.py` | test | 30 | 961B | Tests for shared tool result classification helpers. |
| `tests/agent/test_transcription_registry.py` | test | 243 | 10K | Tests for agent/transcription_registry.py and agent/transcription_provider.py. Covers: - Registration happy path - Registration rejection: non-Transcr |
| `tests/agent/test_tts_registry.py` | test | 312 | 11K | Tests for agent/tts_registry.py and agent/tts_provider.py. Covers: - Registration happy path - Registration rejection: non-TTSProvider type - Registra |
| `tests/agent/test_turn_context.py` | test | 187 | 6K | Unit tests for the extracted turn prologue (``agent/turn_context.py``). These exercise ``build_turn_context`` against a lightweight fake agent to conf |
| `tests/agent/test_turn_retry_state.py` | test | 64 | 2K | Unit tests for TurnRetryState (god-file Phase 1b). The dataclass holds the inner-retry-loop's one-shot recovery guards + restart signals. These tests  |
| `tests/agent/test_unsupported_parameter_retry.py` | test | 142 | 6K | Regression tests for the generic unsupported-parameter detector in ``agent.auxiliary_client``. The original temperature-specific detector (PR #15621)  |
| `tests/agent/test_unsupported_temperature_retry.py` | test | 246 | 11K | Regression tests for the universal "unsupported temperature" retry in ``agent.auxiliary_client``. Auxiliary callers (context compression, session sear |
| `tests/agent/test_usage_pricing.py` | test | 252 | 8K | symbols: def test_normalize_usage_anthropic_keeps_cache_buckets_separate, def test_normalize_usage_openai_subtracts_cached_prompt_tokens, def test_nor |
| `tests/agent/test_video_gen_registry.py` | test | 114 | 4K | Tests for agent/video_gen_registry.py — provider registration & active lookup. |
| `tests/agent/test_vision_resolved_args.py` | test | 64 | 2K | Test that call_llm vision path passes resolved provider args, not raw ones. |
| `tests/agent/test_vision_routing_31179.py` | test | 297 | 11K | Regression tests for issue #31179. Before the fix: - ``auxiliary.vision.provider: openai`` silently failed to resolve because ``openai`` is not a firs |
| `tests/agent/transports/__init__.py` | test | 0 | 0B |  |
| `tests/agent/transports/test_bedrock_transport.py` | test | 181 | 6K | Tests for the BedrockTransport. |
| `tests/agent/transports/test_chat_completions.py` | test | 1035 | 44K | Tests for the ChatCompletionsTransport. |
| `tests/agent/transports/test_chiper_tools_mcp_server.py` | test | 133 | 5K | Tests for the chiper-tools-as-MCP server module surface. We don't run a live MCP session in unit tests — that requires the codex subprocess + client + |
| `tests/agent/transports/test_codex_app_server_runtime.py` | test | 298 | 10K | Tests for the optional codex app-server runtime gate. These are unit tests for the api_mode rewriter and the wire-level transport module. They do NOT  |
| `tests/agent/transports/test_codex_app_server_session.py` | test | 1095 | 43K | Tests for CodexAppServerSession — drive turns through a mock client. The session adapter has the most complex behavior of the three new modules: notif |
| `tests/agent/transports/test_codex_event_projector.py` | test | 302 | 12K | Tests for CodexEventProjector — codex item/* events → Chiper messages list. Drives projection against fixture notifications captured from codex 0.130. |
| `tests/agent/transports/test_codex_transport.py` | test | 812 | 33K | Tests for the ResponsesApiTransport (Codex). |
| `tests/agent/transports/test_transport.py` | test | 243 | 10K | Tests for the transport ABC, registry, and AnthropicTransport. |
| `tests/agent/transports/test_types.py` | test | 283 | 11K | Tests for agent/transports/types.py — dataclass construction + helpers. |
| `tests/chiper_cli/__init__.py` | test | 0 | 0B |  |
| `tests/chiper_cli/conftest.py` | test | 56 | 2K | Fixtures shared across chiper_cli kanban tests. |
| `tests/chiper_cli/conftest_dashboard_auth.py` | test | 184 | 7K | Stub auth provider + shared fixtures for dashboard-auth tests. NOT a pytest conftest.py — this is an importable helper module. Phase 2 of the dashboar |
| `tests/chiper_cli/test_active_sessions.py` | test | 313 | 10K | symbols: def test_resolve_max_concurrent_sessions_values, def test_active_session_lease_blocks_until_release, def test_active_session_registry_prunes_ |
| `tests/chiper_cli/test_anthropic_model_flow_stale_oauth.py` | test | 207 | 8K | Tests for Bug #12905 fix — stale OAuth token detection in chiper model flow. Bug 3: `chiper model` with `provider=anthropic` skips OAuth re-authentica |
| `tests/chiper_cli/test_anthropic_oauth_flow.py` | test | 55 | 2K | Tests for Anthropic OAuth setup flow behavior. |
| `tests/chiper_cli/test_anthropic_picker_curated.py` | test | 58 | 3K | Regression tests for the Anthropic model-picker dropping curated aliases. Bug — newly-routed curated aliases vanished on a native Anthropic setup ``pr |
| `tests/chiper_cli/test_anthropic_provider_persistence.py` | test | 46 | 1K | Tests for Anthropic credential persistence helpers. |
| `tests/chiper_cli/test_api_key_providers.py` | test | 1298 | 58K | Tests for API-key provider support (z.ai/GLM, Kimi, MiniMax). |
| `tests/chiper_cli/test_apply_model_switch_result_context.py` | test | 152 | 5K | Regression test for the `/model` picker confirmation display. Bug (April 2026): after choosing a model from the interactive `/model` picker, ``ChiperC |
| `tests/chiper_cli/test_apply_profile_override.py` | test | 325 | 13K | Regression tests for _apply_profile_override CHIPER_HOME guard (issue #22502). When CHIPER_HOME is set to the chiper root (e.g. systemd hardcodes CHIP |
| `tests/chiper_cli/test_approval_defaults.py` | test | 141 | 5K | Contract tests for the shipped approvals defaults. Policy (deliberate, see the DEFAULT_CONFIG comment in chiper_cli/config.py): a fresh install must n |
| `tests/chiper_cli/test_arcee_provider.py` | test | 201 | 8K | Tests for Arcee AI provider support — standard direct API provider. |
| `tests/chiper_cli/test_argparse_flag_propagation.py` | test | 184 | 7K | Tests for parent→subparser flag propagation. When flags like --yolo, -w, -s exist on both the parent parser and the 'chat' subparser, placing the flag |
| `tests/chiper_cli/test_at_context_completion_filter.py` | test | 90 | 3K | Regression test: `@folder:` completion must only surface directories and `@file:` must only surface regular files. Reported during TUI v2 blitz testin |
| `tests/chiper_cli/test_atomic_json_write.py` | test | 191 | 7K | Tests for utils.atomic_json_write — crash-safe JSON file writes. |
| `tests/chiper_cli/test_atomic_yaml_write.py` | test | 43 | 1K | Tests for utils.atomic_yaml_write — crash-safe YAML file writes. |
| `tests/chiper_cli/test_auth_codex_provider.py` | test | 1095 | 42K | Tests for Codex auth — tokens stored in Chiper auth store (~/.chiper/auth.json). |
| `tests/chiper_cli/test_auth_codex_self_heal.py` | test | 208 | 7K | Regression tests for Codex refresh_token self-heal (cross-store rotation). Chiper keeps its OWN copy of the Codex OAuth token (per profile + top-level |
| `tests/chiper_cli/test_auth_commands.py` | test | 1983 | 71K | Tests for auth subcommands backed by the credential pool. |
| `tests/chiper_cli/test_auth_loopback_ssh_hint.py` | test | 148 | 6K | Unit tests for _print_loopback_ssh_hint() in chiper_cli/auth.py. The helper exists to warn users that loopback OAuth flows (xAI Grok OAuth, Spotify) d |
| `tests/chiper_cli/test_auth_manual_paste.py` | test | 684 | 22K | Tests for the OAuth manual-paste fallback for browser-only remotes. Regression coverage for [#26923](https://github.com/iamtubasya/chiper-agent.git/is |
| `tests/chiper_cli/test_auth_nous_provider.py` | test | 1929 | 71K | Regression tests for Chiper OAuth refresh and inference JWT interactions. |
| `tests/chiper_cli/test_auth_profile_fallback.py` | test | 452 | 16K | Tests for cross-profile auth fallback. When ``CHIPER_HOME`` points to a named profile, ``read_credential_pool()`` and ``get_provider_auth_state()`` fa |
| `tests/chiper_cli/test_auth_provider_gate.py` | test | 84 | 3K | Tests for is_provider_explicitly_configured(). |
| `tests/chiper_cli/test_auth_qwen_provider.py` | test | 474 | 16K | Tests for Qwen OAuth provider authentication (chiper_cli/auth.py). Covers: _qwen_cli_auth_path, _read_qwen_cli_tokens, _save_qwen_cli_tokens, _qwen_ac |
| `tests/chiper_cli/test_auth_ssl_macos.py` | test | 115 | 4K | Tests for chiper_cli.auth._default_verify platform-aware fallback. On macOS with Homebrew Python, the system OpenSSL cannot locate the system trust st |
| `tests/chiper_cli/test_auth_toctou_file_modes.py` | test | 202 | 8K | Regression tests for TOCTOU-safe credential file writers in ``chiper_cli.auth``. Background ========== The three writers below used to create a temp f |
| `tests/chiper_cli/test_auth_usable_secret.py` | test | 13 | 541B | Tests for placeholder API key detection in chiper_cli.auth. |
| `tests/chiper_cli/test_auth_xai_oauth_provider.py` | test | 2025 | 78K | Tests for xAI Grok OAuth — tokens stored in Chiper auth store (~/.chiper/auth.json). |
| `tests/chiper_cli/test_aux_config.py` | test | 301 | 11K | Tests for the auxiliary-model configuration UI in ``chiper model``. Covers the helper functions: - ``_save_aux_choice`` writes to config.yaml without  |
| `tests/chiper_cli/test_azure_detect.py` | test | 237 | 9K | Tests for chiper_cli.azure_detect — transport & model auto-detection. |
| `tests/chiper_cli/test_azure_foundry_entra.py` | test | 403 | 17K | Tests for Azure Foundry Entra ID runtime resolution. Covers the contract introduced in PR for Microsoft Entra ID auth on ``azure-foundry``: * ``_resol |
| `tests/chiper_cli/test_backup.py` | test | 2015 | 82K | Tests for chiper backup and import commands. |
| `tests/chiper_cli/test_banner.py` | test | 202 | 8K | Tests for banner toolset name normalization and skin color usage. |
| `tests/chiper_cli/test_banner_git_state.py` | test | 116 | 4K | symbols: def test_format_banner_version_label_without_git_state, def test_format_banner_version_label_on_upstream_main, def test_format_banner_version |
| `tests/chiper_cli/test_banner_pip_update.py` | test | 35 | 1K | symbols: def testcheck_via_pypi_detects_update, def testcheck_via_pypi_up_to_date, def testcheck_via_pypi_network_failure, def test_version_tuple_comp |
| `tests/chiper_cli/test_banner_skills.py` | test | 67 | 3K | Tests for banner get_available_skills() — disabled and platform filtering. |
| `tests/chiper_cli/test_bedrock_model_picker.py` | test | 361 | 18K | Tests for AWS Bedrock integration in the model picker and provider catalog. Covers the three paths changed by fix/bedrock-provider-model-ids-live-disc |
| `tests/chiper_cli/test_build_info.py` | test | 78 | 3K | Tests for chiper_cli.build_info — baked-in build SHA resolution. The build SHA is written by the Dockerfile's ``CHIPER_GIT_SHA`` build-arg into ``<pro |
| `tests/chiper_cli/test_bundles.py` | test | 92 | 3K | Tests for chiper_cli/bundles.py — the `chiper bundles` CLI subcommand. |
| `tests/chiper_cli/test_chat_skills_flag.py` | test | 101 | 2K | symbols: def test_top_level_skills_flag_defaults_to_chat, def test_chat_subcommand_accepts_skills_flag, def test_chat_subcommand_accepts_image_flag, d |
| `tests/chiper_cli/test_claw.py` | test | 799 | 32K | Tests for chiper claw commands. |
| `tests/chiper_cli/test_clear_stale_base_url.py` | test | 74 | 3K | Tests for _clear_stale_openai_base_url() cleanup after provider switch (#5161). |
| `tests/chiper_cli/test_cli_active_session_limit.py` | test | 41 | 1K | symbols: def test_cli_claim_active_session_respects_global_limit |
| `tests/chiper_cli/test_cli_output.py` | test | 20 | 661B | symbols: def test_password_prompt_uses_masked_secret_prompt, def test_empty_password_prompt_returns_default |
| `tests/chiper_cli/test_cmd_update.py` | test | 903 | 37K | Tests for cmd_update — branch fallback when remote branch doesn't exist. |
| `tests/chiper_cli/test_cmd_update_docker.py` | test | 185 | 7K | Tests for ``chiper update`` / ``--check`` inside the Docker container. Background: ``.dockerignore`` excludes ``.git``, so the existing git-pull updat |
| `tests/chiper_cli/test_coalesce_session_args.py` | test | 112 | 5K | Tests for _coalesce_session_name_args — multi-word session name merging. |
| `tests/chiper_cli/test_codex_cli_model_picker.py` | test | 192 | 6K | Regression tests for the /model picker's credential-discovery paths. Covers: - Normal path (tokens already in Chiper auth store) - Claude Code fallbac |
| `tests/chiper_cli/test_codex_models.py` | test | 394 | 15K | symbols: def test_get_codex_model_ids_prioritizes_default_and_cache, def test_setup_wizard_codex_import_resolves, def test_get_codex_model_ids_falls_b |
| `tests/chiper_cli/test_codex_runtime_plugin_migration.py` | test | 863 | 35K | Tests for the codex MCP plugin migration helper. |
| `tests/chiper_cli/test_codex_runtime_switch.py` | test | 238 | 10K | Tests for the /codex-runtime slash-command shared logic. These cover the pure-Python state machine; CLI and gateway handlers are tested separately bec |
| `tests/chiper_cli/test_commands.py` | test | 1985 | 80K | Tests for the central command registry and autocomplete. |
| `tests/chiper_cli/test_completion.py` | test | 319 | 13K | Tests for chiper_cli/completion.py — shell completion script generation. |
| `tests/chiper_cli/test_config.py` | test | 1146 | 47K | Tests for chiper_cli configuration management. |
| `tests/chiper_cli/test_config_drift.py` | test | 36 | 2K | Regression tests for removed dead config keys. This file guards against accidental re-introduction of config keys that were documented or declared at  |
| `tests/chiper_cli/test_config_env_expansion.py` | test | 133 | 5K | Tests for ${ENV_VAR} substitution in config.yaml values. |
| `tests/chiper_cli/test_config_env_refs.py` | test | 169 | 5K | symbols: def _write_config, def _read_config, def test_save_config_preserves_env_refs_on_unrelated_change, def test_save_config_preserves_unresolved_e |
| `tests/chiper_cli/test_config_validation.py` | test | 207 | 8K | Tests for config.yaml structure validation (validate_config_structure). |
| `tests/chiper_cli/test_container_aware_cli.py` | test | 303 | 10K | Tests for container-aware CLI routing (NixOS container mode). When container.enable = true in the NixOS module, the activation script writes a .contai |
| `tests/chiper_cli/test_container_boot.py` | test | 851 | 30K | Tests for chiper_cli.container_boot — the cont-init.d-time reconciliation that recreates per-profile gateway s6 service slots from the persistent prof |
| `tests/chiper_cli/test_copilot_auth.py` | test | 201 | 9K | Tests for chiper_cli.copilot_auth — Copilot token validation and resolution. |
| `tests/chiper_cli/test_copilot_catalog_oauth_fallback.py` | test | 157 | 7K | Catalog-API-key fallback for the Copilot ``/model`` picker. Regression for #16708: when the user's only Copilot credential is a ``gho_*`` token (typic |
| `tests/chiper_cli/test_copilot_context.py` | test | 134 | 5K | Tests for Copilot live /models context-window resolution. |
| `tests/chiper_cli/test_copilot_in_model_list.py` | test | 22 | 934B | Tests for GitHub Copilot entries shown in the /model picker. |
| `tests/chiper_cli/test_copilot_token_exchange.py` | test | 159 | 6K | Tests for Copilot token exchange (raw GitHub token → Copilot API token). |
| `tests/chiper_cli/test_cron.py` | test | 123 | 4K | Tests for chiper_cli.cron command handling. |
| `tests/chiper_cli/test_cron_parser_builder.py` | test | 85 | 3K | Unit tests for the extracted ``chiper cron`` parser builder. Confirms ``build_cron_parser`` wires up the same subactions, aliases, options, and ``func |
| `tests/chiper_cli/test_curator_archive_prune.py` | test | 265 | 9K | Tests for `chiper curator archive` and `chiper curator prune`. Covers: - archive refuses pinned skills with an `unpin` hint - archive returns 0/1 base |
| `tests/chiper_cli/test_curator_recent_run_notice.py` | test | 162 | 6K | Tests for `_print_curator_recent_run_notice`. The notice prints the most recent curator run summary on `chiper update`, exactly once per run. Show-onc |
| `tests/chiper_cli/test_curator_run.py` | test | 87 | 2K | Tests for `chiper curator run` CLI behavior. |
| `tests/chiper_cli/test_curator_status.py` | test | 202 | 7K | Tests for `chiper curator status` output. Covers: - y0shualee's "least recently active" semantic (view/patch/use all count as activity). - The most-us |
| `tests/chiper_cli/test_curses_arrow_keys.py` | test | 109 | 4K | Regression tests for arrow-key decoding in the curses menus. Root cause these guard against: on many terminals/terminfo entries, cursor keys are deliv |
| `tests/chiper_cli/test_curses_color_compat.py` | test | 137 | 5K | Tests for curses color compatibility on low-color terminals (Docker). Regression test for #13688: ``chiper plugins`` crashes with ``curses.error: init |
| `tests/chiper_cli/test_curses_ui_fuzzy_rank.py` | test | 127 | 5K | Tests for the ranked fuzzy scorer used by the searchable curses pickers. |
| `tests/chiper_cli/test_curses_ui_search.py` | test | 68 | 2K | symbols: class _FakeCurses, def test_filter_indices_keeps_all_items_for_blank_query, def test_filter_indices_matches_subsequences, def test_filter_ind |
| `tests/chiper_cli/test_custom_provider_context_length.py` | test | 240 | 8K | Regression tests for custom_providers per-model context_length resolution. Covers the fix for #15779 — mid-session /model switch to a named custom pro |
| `tests/chiper_cli/test_custom_provider_identity.py` | test | 99 | 3K | Unit tests for find_custom_provider_identity (base_url → custom:<name>). Reverse lookup used by tui_gateway session persistence to recover a named ``p |
| `tests/chiper_cli/test_custom_provider_model_switch.py` | test | 695 | 29K | Tests that `chiper model` always shows the model selection menu for custom providers, even when a model is already saved. Regression test for the bug  |
| `tests/chiper_cli/test_dashboard_admin_endpoints.py` | test | 1085 | 39K | Tests for the dashboard admin API endpoints (MCP, pairing, webhooks, credential pool, memory, gateway lifecycle, ops, skills hub). These endpoints tur |
| `tests/chiper_cli/test_dashboard_auth_401_reauth.py` | test | 723 | 31K | Phase 6 — 401 re-auth + ``next=`` propagation tests. Verifies the contract documented in Phase 6 v2 of the plan: - API 401 responses carry ``{"error", |
| `tests/chiper_cli/test_dashboard_auth_audit.py` | test | 81 | 3K | Audit log for dashboard-auth events. Profile-aware location: ``$CHIPER_HOME/logs/dashboard-auth.log``. Format: one JSON object per line. Token-like kw |
| `tests/chiper_cli/test_dashboard_auth_cookies.py` | test | 233 | 8K | Tests for the dashboard-auth cookie helpers. |
| `tests/chiper_cli/test_dashboard_auth_gate.py` | test | 302 | 11K | Regression harness for the dashboard auth gate. Phase 0 — establish a baseline pin on the current (pre-OAuth) behavior so later phases can prove they  |
| `tests/chiper_cli/test_dashboard_auth_middleware.py` | test | 571 | 23K | End-to-end behavioural tests for the dashboard auth gate. Uses ``StubAuthProvider`` so the OAuth round trip can complete in-process without any extern |
| `tests/chiper_cli/test_dashboard_auth_password_login.py` | test | 448 | 17K | Tests for the password (non-redirect) dashboard-auth login flow. Covers the protocol extension (``supports_password`` + ``complete_password_login``),  |
| `tests/chiper_cli/test_dashboard_auth_plugin_hook.py` | test | 90 | 3K | The plugin context exposes register_dashboard_auth_provider. Mirrors the image-gen / memory-provider hooks (see plugins.py:531 for prior art). |
| `tests/chiper_cli/test_dashboard_auth_prefix.py` | test | 643 | 26K | Path-prefix (X-Forwarded-Prefix) awareness for the dashboard-auth gate. Mission-control style deployments reverse-proxy the dashboard at a path prefix |
| `tests/chiper_cli/test_dashboard_auth_provider_base.py` | test | 182 | 5K | Contract test for DashboardAuthProvider implementations. Every provider plugin should call ``assert_protocol_compliance`` on its provider class in its |
| `tests/chiper_cli/test_dashboard_auth_status_endpoint.py` | test | 135 | 6K | Phase 7 — /api/status exposes auth-gate state + AuthWidget integration. The dashboard's status endpoint now reports ``auth_required`` and ``auth_provi |
| `tests/chiper_cli/test_dashboard_auth_stub_provider.py` | test | 150 | 5K | Contract test for the StubAuthProvider used in dashboard-auth E2E tests. Phase 2 of the dashboard-OAuth plan. Validates the stub against the provider  |
| `tests/chiper_cli/test_dashboard_auth_ws_auth.py` | test | 569 | 25K | Tests for the WS-upgrade auth helper (Phase 5 task 5.2). The dashboard's four WS endpoints (``/api/pty``, ``/api/ws``, ``/api/pub``, ``/api/events``)  |
| `tests/chiper_cli/test_dashboard_auth_ws_tickets.py` | test | 231 | 8K | Tests for the WS-upgrade ticket store (Phase 5 task 5.1). The store is process-local and threading-safe. Tests run with xdist so each worker has its o |
| `tests/chiper_cli/test_dashboard_browser_safe_imports.py` | test | 16 | 564B | Static dashboard tests for browser-safe @chiper-research/ui imports. |
| `tests/chiper_cli/test_dashboard_lifecycle_flags.py` | test | 181 | 8K | Tests for ``chiper dashboard --stop`` / ``--status`` flags. These flags share the detection + kill path with the post-``chiper update`` cleanup, so th |
| `tests/chiper_cli/test_dashboard_profiles_nav_label.py` | test | 12 | 446B | Static dashboard tests for the Profiles navigation copy. |
| `tests/chiper_cli/test_dashboard_register.py` | test | 614 | 24K | Tests for ``chiper dashboard register``. Covers the CLI half of self-hosted dashboard registration: - Docker-style auto-name generation - not-logged-i |
| `tests/chiper_cli/test_dashboard_tui_backcompat.py` | test | 80 | 3K | Regression test: `chiper dashboard --tui` must not hard-crash. Older Chiper desktop app shells (<= 0.15.x) spawn the backend as:: chiper dashboard --n |
| `tests/chiper_cli/test_dashboard_unified_launch.py` | test | 234 | 10K | Tests for the unified profile→machine dashboard launch routing. `<profile> dashboard` routes to ONE machine-level dashboard instead of spawning a per- |
| `tests/chiper_cli/test_debug.py` | test | 1382 | 51K | Tests for ``chiper debug`` CLI command and debug utilities. |
| `tests/chiper_cli/test_default_interface_resolution.py` | test | 191 | 7K | Tests for the configurable default interface (cli vs tui). `chiper` launches the classic prompt_toolkit REPL by default, but users can flip ``display. |
| `tests/chiper_cli/test_dep_ensure.py` | test | 162 | 8K | symbols: def test_ensure_dependency_skips_when_present, def test_ensure_dependency_returns_false_when_missing_noninteractive, def test_find_install_sc |
| `tests/chiper_cli/test_deprecated_cwd_warning.py` | test | 62 | 2K | Tests for warn_deprecated_cwd_env_vars() migration warning. |
| `tests/chiper_cli/test_destructive_slash_confirm_gate.py` | test | 86 | 3K | Tests for the approvals.destructive_slash_confirm config gate. Destructive session slash commands (/clear, /new, /reset, /undo) discard conversation s |
| `tests/chiper_cli/test_detect_api_mode_for_url.py` | test | 82 | 3K | Tests for chiper_cli.runtime_provider._detect_api_mode_for_url. The helper maps base URLs to api_modes for three cases: * api.openai.com → codex_respo |
| `tests/chiper_cli/test_determine_api_mode_hostname.py` | test | 43 | 2K | Regression tests for ``determine_api_mode`` hostname handling. Companion to tests/chiper_cli/test_detect_api_mode_for_url.py — the same false-positive |
| `tests/chiper_cli/test_dingtalk_auth.py` | test | 217 | 8K | Unit tests for chiper_cli/dingtalk_auth.py (QR device-flow registration). |
| `tests/chiper_cli/test_discord_skill_clamp_warning.py` | test | 246 | 9K | Tests for Discord /skill 32-char clamp collision warnings. Discord's per-command name limit is 32 chars, so ``discord_skill_commands_by_category`` cla |
| `tests/chiper_cli/test_doctor.py` | test | 1478 | 59K | Tests for chiper_cli.doctor. |
| `tests/chiper_cli/test_doctor_command_install.py` | test | 337 | 14K | Tests for the Command Installation check in chiper doctor. |
| `tests/chiper_cli/test_doctor_dedicated_provider_skip.py` | test | 50 | 2K | Regression: chiper doctor must not run a generic Bearer-auth health check for providers that already have a dedicated check (Anthropic, OpenRouter, Be |
| `tests/chiper_cli/test_dump_git_commit.py` | test | 159 | 6K | Tests for chiper_cli.dump._get_git_commit — git SHA resolution for ``chiper dump``. ``chiper dump`` prints the running commit so support bug reports i |
| `tests/chiper_cli/test_dump_terminal_backend.py` | test | 80 | 3K | `chiper debug` must report the EFFECTIVE terminal backend. ``terminal.backend`` in config.yaml is bridged to the ``TERMINAL_ENV`` env var, but a ``TER |
| `tests/chiper_cli/test_ensure_chiper_home_uid_34107.py` | test | 195 | 7K | Regression tests for #34107 — Docker UID/GID handling in ensure_chiper_home. When Chiper runs in Docker with ``CHIPER_UID=1000`` / ``CHIPER_GID=911``, |
| `tests/chiper_cli/test_ensure_utf8_locale.py` | test | 179 | 6K | Regression tests for chiper_cli._ensure_utf8(). Covers the crash class where the setup wizard (and other banner-printing commands) emit box-drawing ch |
| `tests/chiper_cli/test_env_load_cache.py` | test | 193 | 7K | Tests for the load_env() process-level cache. The cache exists to keep `chiper tools` → "All Platforms" fast: every `get_env_value()` lookup used to r |
| `tests/chiper_cli/test_env_loader.py` | test | 105 | 4K | symbols: def test_user_env_overrides_stale_shell_values, def test_project_env_overrides_stale_shell_values_when_user_env_missing, def test_project_env |
| `tests/chiper_cli/test_env_sanitize_on_load.py` | test | 91 | 3K | Tests for .env sanitization during load to prevent token duplication (#8908). |
| `tests/chiper_cli/test_fallback_cmd.py` | test | 510 | 21K | Tests for `chiper fallback` — chain reading, add/remove/clear, legacy migration. |
| `tests/chiper_cli/test_gateway.py` | test | 968 | 37K | Tests for chiper_cli.gateway. |
| `tests/chiper_cli/test_gateway_linger.py` | test | 134 | 6K | Tests for gateway linger auto-enable behavior on headless Linux installs. |
| `tests/chiper_cli/test_gateway_platform_gating.py` | test | 60 | 2K | Host-specific gating in ``chiper_cli.gateway._all_platforms()``. Some messaging platforms can't function on every host. The gate lives in one place —  |
| `tests/chiper_cli/test_gateway_proc_fallback.py` | test | 138 | 5K | Tests for /proc-based gateway PID detection in Docker environments. Verifies that _scan_gateway_pids() uses /proc/*/cmdline when available (Docker wit |
| `tests/chiper_cli/test_gateway_restart_loop.py` | test | 252 | 9K | Tests for gateway restart-loop defenses (#30719). Covers: - Defense 1: gateway stop/restart refuse when _CHIPER_GATEWAY=1 - Defense 2: cron create rej |
| `tests/chiper_cli/test_gateway_runtime_health.py` | test | 53 | 2K | symbols: def test_runtime_health_lines_include_fatal_platform_and_startup_reason, def test_runtime_status_running_pid_validates_live_gateway_record, d |
| `tests/chiper_cli/test_gateway_s6_dispatch.py` | test | 614 | 22K | Tests for the Phase 4 s6 dispatch helper in chiper_cli.gateway. `_dispatch_via_service_manager_if_s6` decides whether a `chiper gateway start/stop/res |
| `tests/chiper_cli/test_gateway_service.py` | test | 3153 | 134K | Tests for gateway service management helpers. |
| `tests/chiper_cli/test_gateway_service_paths.py` | test | 30 | 1K | symbols: def test_service_path_skips_nonexistent_node_modules, def test_service_path_includes_node_modules_when_present, def test_service_path_include |
| `tests/chiper_cli/test_gateway_windows.py` | test | 784 | 35K | Tests for chiper_cli.gateway_windows. |
| `tests/chiper_cli/test_gateway_wsl.py` | test | 267 | 11K | Tests for WSL detection and WSL-aware gateway behavior. |
| `tests/chiper_cli/test_gemini_free_tier_setup_block.py` | test | 141 | 5K | Tests for the Gemini free-tier block in the setup wizard. |
| `tests/chiper_cli/test_gemini_provider.py` | test | 356 | 15K | Tests for Google AI Studio (Gemini) provider integration. |
| `tests/chiper_cli/test_gmi_provider.py` | test | 365 | 13K | Focused tests for GMI Cloud first-class provider wiring. |
| `tests/chiper_cli/test_goals.py` | test | 739 | 29K | Tests for chiper_cli/goals.py — persistent cross-turn goals. |
| `tests/chiper_cli/test_graphical_browser_detection.py` | test | 96 | 3K | Tests for `_can_open_graphical_browser()` in chiper_cli.auth. Guards the fix for the May 2026 report where `chiper auth add xai-oauth` launched a text |
| `tests/chiper_cli/test_gui_command.py` | test | 880 | 40K | Tests for ``chiper gui`` desktop launcher wiring. |
| `tests/chiper_cli/test_gui_uninstall.py` | test | 348 | 14K | Tests for chiper_cli.gui_uninstall — GUI-only uninstall + install discovery. Covers the cross-platform artifact discovery, the agent/GUI detection the |
| `tests/chiper_cli/test_hooks_cli.py` | test | 267 | 11K | Tests for the ``chiper hooks`` CLI subcommand. |
| `tests/chiper_cli/test_ignore_user_config_flags.py` | test | 244 | 10K | Tests for --ignore-user-config and --ignore-rules flags on `chiper chat`. Ported from openai/codex#18646 (`feat: add --ignore-user-config and --ignore |
| `tests/chiper_cli/test_image_gen_picker.py` | test | 279 | 10K | Tests for plugin image_gen providers injecting themselves into the picker. Covers `_plugin_image_gen_providers`, `_visible_providers`, and `_toolset_n |
| `tests/chiper_cli/test_install_cua_driver.py` | test | 212 | 10K | Tests for ``install_cua_driver`` upgrade semantics and architecture pre-check. The cua-driver upstream installer always pulls the latest release tag,  |
| `tests/chiper_cli/test_inventory.py` | test | 662 | 25K | Behavior tests for chiper_cli.inventory. Locks the invariants the three migrated consumers (web_server.py /api/model/options, tui_gateway model.option |
| `tests/chiper_cli/test_inventory_pricing.py` | test | 98 | 3K | Tests for inventory._apply_pricing — the pricing/tier enrichment that feeds the desktop GUI model picker (and onboarding) so it can show $/Mtok column |
| `tests/chiper_cli/test_kanban_blocked_sticky.py` | test | 279 | 12K | Regression tests for #28712 — kanban dispatcher must not auto-promote worker-initiated ``kanban_block`` (sticky blocks), but must keep auto-recovering |
| `tests/chiper_cli/test_kanban_boards.py` | test | 559 | 22K | Tests for the multi-board kanban layer (``chiper kanban boards …``). Covers the pieces added when boards became a first-class concept: * Slug validati |
| `tests/chiper_cli/test_kanban_cli.py` | test | 568 | 19K | Tests for the kanban CLI surface (chiper_cli.kanban). |
| `tests/chiper_cli/test_kanban_cli_dispatch_passthrough.py` | test | 150 | 6K | Regression tests for #33488 (CLI max_in_progress / max_spawn / per-profile config passthrough) and #29415 (kanban_swarm humanizer skill ref). These tw |
| `tests/chiper_cli/test_kanban_core_functionality.py` | test | 4537 | 163K | Core-functionality tests for the kanban kernel + CLI additions. Complements tests/chiper_cli/test_kanban_db.py (schema + CAS atomicity) and tests/chip |
| `tests/chiper_cli/test_kanban_db.py` | test | 4374 | 170K | Tests for the Kanban DB layer (chiper_cli.kanban_db). |
| `tests/chiper_cli/test_kanban_db_init.py` | test | 177 | 8K | symbols: def _make_legacy_db, def _setup_home, def _table_struct, def test_connect_initialization_is_thread_safe |
| `tests/chiper_cli/test_kanban_decompose.py` | test | 347 | 11K | Tests for the decomposer module + `chiper kanban decompose` CLI surface. The auxiliary LLM client is mocked — no network calls. Tests exercise the pro |
| `tests/chiper_cli/test_kanban_decompose_db.py` | test | 230 | 7K | Tests for kb.decompose_triage_task — the DB-layer atomic fan-out from the triage column. LLM-free by design. |
| `tests/chiper_cli/test_kanban_default_assignee.py` | test | 154 | 6K | Regression tests for #27145 — kanban.default_assignee for unassigned ready tasks. When the dispatcher hits an unassigned ready task and ``kanban.defau |
| `tests/chiper_cli/test_kanban_diagnostics.py` | test | 750 | 28K | Tests for chiper_cli.kanban_diagnostics — rule-engine that produces structured distress signals (diagnostics) for kanban tasks. These tests exercise e |
| `tests/chiper_cli/test_kanban_goal_mode.py` | test | 300 | 9K | Tests for kanban goal_mode — per-card Ralph-style goal loop. Covers three layers: 1. DB: goal_mode / goal_max_turns persist through create_task + from |
| `tests/chiper_cli/test_kanban_notify.py` | test | 655 | 22K | symbols: def kanban_home, async def test_notifier_unsubs_after_completed_event, async def test_notifier_unsubs_after_abnormal_events, async def test_n |
| `tests/chiper_cli/test_kanban_per_profile_cap.py` | test | 167 | 7K | Regression tests for #21582 — per-profile concurrency cap in dispatcher. When ``kanban.max_in_progress_per_profile`` is set, no single profile gets mo |
| `tests/chiper_cli/test_kanban_promote.py` | test | 254 | 9K | Tests for the kanban `promote` verb (issue #28822). The realistic bug scenario from #28822 is: a child task ends up in ``todo`` with all its parents a |
| `tests/chiper_cli/test_kanban_specify.py` | test | 337 | 11K | Tests for the specifier module + `chiper kanban specify` CLI surface. The auxiliary LLM client is mocked — these tests don't hit any network or real p |
| `tests/chiper_cli/test_kanban_specify_db.py` | test | 184 | 6K | Tests for kb.specify_triage_task — the DB-layer atomic promotion from the triage column to todo. LLM-free by design. |
| `tests/chiper_cli/test_kanban_swarm.py` | test | 117 | 4K | symbols: def test_create_swarm_builds_parallel_workers_verifier_and_synthesizer, def test_swarm_blackboard_merges_structured_updates, def test_swarm_v |
| `tests/chiper_cli/test_kanban_worker_image_extraction.py` | test | 238 | 8K | Worker-side image enrichment for kanban tasks. When a kanban task body contains a local image path or an ``http(s)://`` image URL, the worker must sur |
| `tests/chiper_cli/test_kanban_worker_spawn_toolsets.py` | test | 118 | 3K | symbols: def _make_task, def test_default_spawn_pins_assignee_profile_cli_toolsets, def test_resolve_worker_cli_toolsets_uses_profile_home_not_parent_ |
| `tests/chiper_cli/test_launcher.py` | test | 42 | 1K | Tests for the top-level `./chiper` launcher script. |
| `tests/chiper_cli/test_list_picker_providers.py` | test | 261 | 10K | Tests for ``list_picker_providers`` — the /model picker filter. ``list_picker_providers`` wraps ``list_authenticated_providers`` and post-processes th |
| `tests/chiper_cli/test_logs.py` | test | 253 | 9K | Tests for chiper_cli.logs — log viewing and filtering. |
| `tests/chiper_cli/test_managed_installs.py` | test | 61 | 2K | symbols: def test_get_managed_system_homebrew, def test_format_managed_message_homebrew, def test_recommended_update_command_defaults_to_chiper_update |
| `tests/chiper_cli/test_managed_uv.py` | test | 255 | 12K | Tests for chiper_cli.managed_uv — one path, no guessing. |
| `tests/chiper_cli/test_mcp_add_command_dest.py` | test | 111 | 4K | Regression test: ``chiper mcp add --command`` must not clobber the top-level ``args.command`` subparser dest. The top-level argparse parser uses ``des |
| `tests/chiper_cli/test_mcp_catalog.py` | test | 814 | 29K | Tests for chiper_cli.mcp_catalog and chiper_cli.mcp_picker. Manifest parsing, install/uninstall config writes, and picker plumbing are exercised here. |
| `tests/chiper_cli/test_mcp_config.py` | test | 756 | 27K | Tests for chiper_cli.mcp_config — ``chiper mcp`` subcommands. These tests mock the MCP server connection layer so they run without any actual MCP serv |
| `tests/chiper_cli/test_mcp_reload_confirm_gate.py` | test | 90 | 3K | Tests for the approvals.mcp_reload_confirm config gate. When the user runs /reload-mcp, the MCP tool set is rebuilt which invalidates the provider pro |
| `tests/chiper_cli/test_mcp_security.py` | test | 224 | 7K | Tests for MCP server exfiltration hardening. |
| `tests/chiper_cli/test_mcp_startup.py` | test | 166 | 5K | Regression tests for bounded/lazy CLI MCP startup. |
| `tests/chiper_cli/test_mcp_tools_config.py` | test | 295 | 10K | Tests for MCP tools interactive configuration in chiper_cli.tools_config. |
| `tests/chiper_cli/test_memory_reset.py` | test | 154 | 6K | Tests for the `chiper memory reset` CLI command. Covers: - Reset both stores (MEMORY.md + USER.md) - Reset individual stores (--target memory / --targ |
| `tests/chiper_cli/test_memory_setup.py` | test | 198 | 7K | symbols: def test_curses_select_cancel_defaults_to_selected, def test_curses_select_accepts_explicit_cancel_value, def test_curses_select_clears_after |
| `tests/chiper_cli/test_memory_setup_provider_arg.py` | test | 97 | 4K | Tests for `chiper memory setup [provider]` routing. The `memory setup` subcommand accepts an optional positional ``provider`` so a fresh install can c |
| `tests/chiper_cli/test_migrate_xai.py` | test | 223 | 9K | Tests for ``chiper migrate xai`` — apply path with ruamel round-trip. |
| `tests/chiper_cli/test_model_catalog.py` | test | 479 | 19K | Tests for chiper_cli.model_catalog — remote manifest fetch + cache + fallback. |
| `tests/chiper_cli/test_model_cost_guard.py` | test | 97 | 3K | symbols: def test_no_warning_when_known_prices_are_at_threshold, def test_warns_when_models_dev_input_price_exceeds_threshold, def test_warns_when_pri |
| `tests/chiper_cli/test_model_normalize.py` | test | 265 | 11K | Tests for chiper_cli.model_normalize — provider-aware model name normalization. Covers issue #5211: opencode-go model names with dots (e.g. minimax-m2 |
| `tests/chiper_cli/test_model_picker_expensive_confirm.py` | test | 64 | 2K | symbols: def _bound, def test_prompt_toolkit_model_picker_defers_confirmation_off_key_handler |
| `tests/chiper_cli/test_model_picker_viewport.py` | test | 62 | 3K | Tests for the prompt_toolkit /model picker scroll viewport. Regression for: when a provider exposes many models (e.g. Ollama Cloud's 36+), the picker  |
| `tests/chiper_cli/test_model_provider_persistence.py` | test | 392 | 17K | Tests that provider selection via `chiper model` always persists correctly. Regression tests for the bug where _save_model_choice could save config.mo |
| `tests/chiper_cli/test_model_switch_context_display.py` | test | 148 | 6K | Regression test for /model context-length display on provider-capped models. Bug (April 2026): `/model gpt-5.5` on openai-codex (ChatGPT OAuth) showed |
| `tests/chiper_cli/test_model_switch_copilot_api_mode.py` | test | 101 | 4K | Regression tests for Copilot api_mode recomputation during /model switch. When switching models within the Copilot provider (e.g. GPT-5 → Claude), the |
| `tests/chiper_cli/test_model_switch_custom_providers.py` | test | 776 | 30K | Regression tests for /model support of config.yaml custom_providers. The terminal `chiper model` flow already exposes `custom_providers`, but the shar |
| `tests/chiper_cli/test_model_switch_opencode_anthropic.py` | test | 375 | 15K | Regression tests for OpenCode /v1 stripping during /model switch. When switching to an Anthropic-routed OpenCode model mid-session (e.g. ``/model mini |
| `tests/chiper_cli/test_model_switch_variant_tags.py` | test | 70 | 4K | Tests for OpenRouter variant tag preservation in model switching. Regression test for GitHub PR #6088 / Discord report: OpenRouter model IDs with vari |
| `tests/chiper_cli/test_model_validation.py` | test | 854 | 37K | Tests for provider-aware `/model` validation in chiper_cli.models. |
| `tests/chiper_cli/test_models.py` | test | 909 | 40K | Tests for the chiper_cli models module. |
| `tests/chiper_cli/test_models_dev_preferred_merge.py` | test | 164 | 7K | Tests for the models.dev-preferred merge behavior in provider_model_ids and list_authenticated_providers. These guard the contract: * For providers in |
| `tests/chiper_cli/test_non_ascii_credential.py` | test | 130 | 5K | Tests for non-ASCII credential detection and sanitization. Covers the fix for issue #6843 — API keys containing Unicode lookalike characters (e.g. ʋ U |
| `tests/chiper_cli/test_nous_account.py` | test | 634 | 20K | Tests for normalized Chiper Portal account entitlement helpers. |
| `tests/chiper_cli/test_nous_auth_status_cache.py` | test | 181 | 6K | Tests for the get_nous_auth_status() process-level cache. The cache avoids re-validating Chiper credentials on every menu paint — `chiper tools` → "Al |
| `tests/chiper_cli/test_nous_chiper_non_agentic.py` | test | 84 | 3K | Tests for the Chiper-Chiper-3/4 non-agentic warning detector. Prior to this check, the warning fired on any model whose name contained ``"chiper"`` an |
| `tests/chiper_cli/test_nous_inference_url_validation.py` | test | 213 | 9K | Regression tests for Chiper Portal inference_base_url host-allowlist validation. A poisoned ``inference_base_url`` from a Portal refresh response (net |
| `tests/chiper_cli/test_nous_subscription.py` | test | 856 | 34K | Tests for Chiper subscription feature detection. |
| `tests/chiper_cli/test_ollama_cloud_auth.py` | test | 589 | 22K | Tests for Ollama Cloud authentication and /model switch fixes. Covers: - OLLAMA_API_KEY resolution for custom endpoints pointing to ollama.com - Fallb |
| `tests/chiper_cli/test_ollama_cloud_provider.py` | test | 497 | 20K | Tests for Ollama Cloud provider integration. |
| `tests/chiper_cli/test_openai_codex_model_validation_fallback.py` | test | 64 | 3K | Regression tests for OpenAI Codex model validation when the listing lags behind actually usable backend model IDs. The bug originally reported in #161 |
| `tests/chiper_cli/test_openai_picker_curated.py` | test | 96 | 4K | Regression tests for two OpenAI/OpenRouter model-picker bugs. Bug 1 — OpenAI picker dumped the raw ``/v1/models`` catalog ``provider_model_ids("openai |
| `tests/chiper_cli/test_opencode_go_flat_namespace.py` | test | 159 | 6K | Tests for opencode-go / opencode-zen flat-namespace model handling. OpenCode Go is NOT a vendor/model aggregator like OpenRouter — its ``/v1/models``  |
| `tests/chiper_cli/test_opencode_go_in_model_list.py` | test | 60 | 3K | Test that opencode-go appears in /model list when credentials are set. |
| `tests/chiper_cli/test_opencode_go_validation_fallback.py` | test | 133 | 5K | Tests for the static-catalog fallback in validate_requested_model. OpenCode Go and OpenCode Zen publish an OpenAI-compatible API at paths that do NOT  |
| `tests/chiper_cli/test_overlay_slug_resolution.py` | test | 100 | 4K | Test that overlay providers with mismatched models.dev keys resolve correctly. CHIPER_OVERLAYS keys may be models.dev IDs (e.g. "github-copilot") whil |
| `tests/chiper_cli/test_path_completion.py` | test | 227 | 8K | Tests for file path autocomplete in the CLI completer. |
| `tests/chiper_cli/test_picker_prewarm.py` | test | 60 | 2K | Tests for the /model picker background cache prewarm. ``prewarm_picker_cache_async()`` warms the provider-models disk cache off the user's critical pa |
| `tests/chiper_cli/test_pin_kanban_board_env.py` | test | 75 | 2K | Tests for `_pin_kanban_board_env` helper invoked by `cmd_chat`. Regression coverage for #20074: a chat session must export the active kanban board int |
| `tests/chiper_cli/test_pip_install_detection.py` | test | 222 | 10K | symbols: def test_pip_install_detected_when_no_git_dir, def test_git_install_detected_when_git_dir_exists, def test_managed_install_takes_precedence,  |
| `tests/chiper_cli/test_placeholder_usage.py` | test | 48 | 1K | Tests for CLI placeholder text in config/setup output. |
| `tests/chiper_cli/test_plugin_auxiliary_tasks.py` | test | 353 | 12K | Tests for the plugin auxiliary-task registration API. Covers: - PluginContext.register_auxiliary_task() validation - PluginManager._aux_tasks storage  |
| `tests/chiper_cli/test_plugin_cli_registration.py` | test | 185 | 7K | Tests for plugin CLI registration system. Covers: - PluginContext.register_cli_command() - PluginManager._cli_commands storage - get_plugin_cli_comman |
| `tests/chiper_cli/test_plugin_scanner_recursion.py` | test | 357 | 13K | Tests for PR1 pluggable image gen: scanner recursion, kinds, path keys. Covers ``_scan_directory`` recursion into category namespaces (``plugins/image |
| `tests/chiper_cli/test_plugins.py` | test | 1869 | 76K | Tests for the Chiper plugin system (chiper_cli.plugins). |
| `tests/chiper_cli/test_plugins_cmd.py` | test | 930 | 37K | Tests for chiper_cli.plugins_cmd — the ``chiper plugins`` CLI subcommand. |
| `tests/chiper_cli/test_plugins_cmd_category_discovery.py` | test | 355 | 13K | Tests for the nested category plugin discovery fix (issue #41066). Verifies that _discover_all_plugins() recurses into category directories (up to 2 l |
| `tests/chiper_cli/test_plugins_cmd_enable_disable_nested.py` | test | 193 | 9K | Tests for nested/alias-normalized enable & disable flows. Companion to test_plugins_cmd_category_discovery.py. That file covers the *listing* side of  |
| `tests/chiper_cli/test_plugins_cmd_list.py` | test | 88 | 3K | symbols: def _args, def test_filter_plugin_entries_enabled_only, def test_filter_plugin_entries_no_bundled, def test_cmd_list_plain_compact_output |
| `tests/chiper_cli/test_plugins_transcription_registration.py` | test | 148 | 5K | Tests for PluginContext.register_transcription_provider(). Exercises the plugin context hook end-to-end: drops a fake plugin into ``$CHIPER_HOME/plugi |
| `tests/chiper_cli/test_plugins_tts_registration.py` | test | 156 | 5K | Tests for PluginContext.register_tts_provider() (issue #30398). Exercises the plugin context hook end-to-end: drops a fake plugin into ``$CHIPER_HOME/ |
| `tests/chiper_cli/test_post_setup_gating.py` | test | 71 | 3K | Tests for the post_setup install-state gate in `_toolset_needs_configuration_prompt`. Regression coverage for the cua-driver silent-no-op bug (issue # |
| `tests/chiper_cli/test_profile_describer.py` | test | 168 | 6K | Tests for the profile.yaml metadata layer (description + description_auto) and the profile_describer LLM module. |
| `tests/chiper_cli/test_profile_distribution.py` | test | 677 | 28K | Tests for chiper_cli.profile_distribution — git-based profile installs. Covers manifest parsing, version requirement checks, install / update / descri |
| `tests/chiper_cli/test_profile_export_credentials.py` | test | 51 | 2K | Tests for credential exclusion during profile export. Profile exports should NEVER include auth.json or .env — these contain API keys, OAuth tokens, a |
| `tests/chiper_cli/test_profiles.py` | test | 1489 | 63K | Comprehensive tests for chiper_cli.profiles module. Tests cover: validation, directory resolution, CRUD operations, active profile management, export/ |
| `tests/chiper_cli/test_profiles_s6_hooks.py` | test | 227 | 8K | Tests for the Phase 4 s6 hooks in chiper_cli.profiles. Specifically: _maybe_register_gateway_service, _maybe_unregister_gateway_service. The integrati |
| `tests/chiper_cli/test_project_plugin_rce_bypass.py` | test | 360 | 15K | Regression coverage for GHSA-5qr3-c538-wm9j (#29156) — Remote Code Execution via the ``CHIPER_ENABLE_PROJECT_PLUGINS`` bypass in the web server's dash |
| `tests/chiper_cli/test_prompt_api_key.py` | test | 157 | 6K | Tests for ``_prompt_api_key`` — the shared Keep/Replace/Clear menu used by ``chiper setup`` / ``chiper model`` when an API key already exists in ``.en |
| `tests/chiper_cli/test_prompt_size.py` | test | 118 | 4K | Tests for the ``chiper prompt-size`` diagnostic (issue #34667). |
| `tests/chiper_cli/test_provider_config_validation.py` | test | 193 | 8K | Tests for providers config entry validation and normalization. Covers Issue #9332: camelCase keys silently ignored, non-URL strings accepted as base_u |
| `tests/chiper_cli/test_provider_groups.py` | test | 122 | 4K | Tests for provider-group folding (display-only picker grouping). These are invariant tests, not catalog snapshots: they assert how ``group_providers`` |
| `tests/chiper_cli/test_provider_live_curated_merge.py` | test | 199 | 8K | Tests for live+curated merge in the generic profile-based provider path. Guards the fix for #46850: when a provider's live /v1/models endpoint returns |
| `tests/chiper_cli/test_proxy.py` | test | 901 | 31K | Tests for the `chiper proxy` subcommand and its upstream adapters. |
| `tests/chiper_cli/test_psutil_android_extract.py` | test | 126 | 4K | Regression tests for the Android psutil compatibility installer. |
| `tests/chiper_cli/test_pty_bridge.py` | test | 316 | 10K | Unit tests for chiper_cli.pty_bridge — PTY spawning + byte forwarding. These tests drive the bridge with minimal POSIX processes (echo, env, sleep, pr |
| `tests/chiper_cli/test_reasoning_effort_menu.py` | test | 25 | 767B | symbols: def test_reasoning_menu_orders_minimal_before_low |
| `tests/chiper_cli/test_redact_config_bridge.py` | test | 203 | 7K | Regression test for config.yaml `security.redact_secrets: false` toggle. Bug: `agent/redact.py` snapshots `_REDACT_ENABLED` from the env var `CHIPER_R |
| `tests/chiper_cli/test_regression_16767.py` | test | 55 | 2K | symbols: def test_ensure_direct_aliases_mutates_in_place, def test_chat_provider_argparse_acceptance, def test_resolve_named_custom_runtime_honors_exp |
| `tests/chiper_cli/test_relaunch.py` | test | 286 | 12K | Tests for chiper_cli.relaunch — unified self-relaunch utility. |
| `tests/chiper_cli/test_resolve_last_session.py` | test | 157 | 5K | Verify `chiper -c` picks the session the user most recently used. |
| `tests/chiper_cli/test_resolve_provider_openrouter_pool.py` | test | 76 | 2K | Regression tests for issue #42130. A credential added via `chiper auth add openrouter` lives in the credential pool, NOT as an OPENROUTER_API_KEY env  |
| `tests/chiper_cli/test_run_with_idle_timeout.py` | test | 67 | 2K | Coverage for _run_with_idle_timeout — the streaming subprocess helper. Kept in a dedicated test file because the tests spawn real ``subprocess.Popen`` |
| `tests/chiper_cli/test_runtime_provider_resolution.py` | test | 2777 | 112K | symbols: def test_resolve_runtime_provider_uses_credential_pool, def test_resolve_runtime_provider_anthropic_pool_respects_config_base_url, def test_r |
| `tests/chiper_cli/test_safe_mode.py` | test | 130 | 4K | Tests for `chiper chat --safe-mode` — pristine troubleshooting runs. Inspired by Claude Code v2.1.169's ``--safe-mode`` flag (June 2026), which disabl |
| `tests/chiper_cli/test_secret_prompt.py` | test | 62 | 2K | symbols: def _run_collect, def test_collect_masked_input_shows_feedback_without_echoing_secret, def test_collect_masked_input_handles_backspace, def t |
| `tests/chiper_cli/test_secrets_bitwarden_non_tty.py` | test | 159 | 6K | Regression tests for chiper secrets bitwarden setup non-TTY guard. Issue #40274: cmd_setup() crashes with EOFError when stdin is not a TTY because get |
| `tests/chiper_cli/test_security_advisories.py` | test | 330 | 12K | Tests for chiper_cli.security_advisories. The advisory module is the user-facing detection / remediation surface for supply-chain attacks (e.g. the Mi |
| `tests/chiper_cli/test_security_audit.py` | test | 298 | 11K | Unit tests for chiper_cli.security_audit — parsers + OSV plumbing. These never hit the live OSV API; HTTP is monkeypatched. The live-call path is exer |
| `tests/chiper_cli/test_send_cmd.py` | test | 401 | 13K | Tests for the ``chiper send`` CLI subcommand. Covers the argument parsing / stdin / file / list behavior of ``chiper_cli.send_cmd``. The underlying `` |
| `tests/chiper_cli/test_service_manager.py` | test | 1068 | 38K | Tests for chiper_cli.service_manager — the abstract ServiceManager protocol, the detect_service_manager() entry point, and the host-side adapter wrapp |
| `tests/chiper_cli/test_session_browse.py` | test | 541 | 21K | Tests for the interactive session browser (`chiper sessions browse`). Covers: - _session_browse_picker logic (curses mocked, fallback tested) - cmd_se |
| `tests/chiper_cli/test_session_handoff.py` | test | 202 | 7K | Tests for session handoff (CLI to gateway platform). The handoff state machine lives on the ``sessions`` table: None → "pending" → "running" → ("compl |
| `tests/chiper_cli/test_session_recap.py` | test | 179 | 5K | Unit tests for chiper_cli.session_recap. |
| `tests/chiper_cli/test_sessions_delete.py` | test | 117 | 3K | symbols: def test_sessions_delete_accepts_unique_id_prefix, def test_sessions_delete_reports_not_found_when_prefix_is_unknown, def test_sessions_delet |
| `tests/chiper_cli/test_set_config_value.py` | test | 249 | 10K | Tests for set_config_value — verifying secrets route to .env and config to config.yaml. |
| `tests/chiper_cli/test_setup.py` | test | 511 | 18K | Tests for setup.py configuration flows. |
| `tests/chiper_cli/test_setup_agent_settings.py` | test | 78 | 3K | Tests for agent-settings copy in the interactive setup wizard. |
| `tests/chiper_cli/test_setup_chiper_script.py` | test | 20 | 590B | symbols: def test_setup_chiper_script_is_valid_shell, def test_setup_chiper_script_has_termux_path |
| `tests/chiper_cli/test_setup_irc.py` | test | 244 | 10K | Tests for IRC gateway configuration via `chiper setup gateway` UI. Covers the full plugin-platform discovery → status → configure flow so that a fresh |
| `tests/chiper_cli/test_setup_matrix_e2ee.py` | test | 30 | 1K | Test that setup.py has shutil available for Matrix E2EE auto-install. |
| `tests/chiper_cli/test_setup_menu_curses_migration.py` | test | 84 | 3K | Regression tests confirming the setup model/provider/reasoning pickers route through the shared curses radiolist (ESC + arrow-key handling that works  |
| `tests/chiper_cli/test_setup_model_provider.py` | test | 386 | 14K | Regression tests for interactive setup provider/model persistence. Since setup_model_provider delegates to select_provider_and_model() from chiper_cli |
| `tests/chiper_cli/test_setup_noninteractive.py` | test | 161 | 6K | Tests for non-interactive setup and first-run headless behavior. |
| `tests/chiper_cli/test_setup_ollama_cloud_force_refresh.py` | test | 32 | 1K | Regression: ``chiper setup`` for the ollama-cloud provider must force-refresh the model cache after the user supplies a key, otherwise the picker keep |
| `tests/chiper_cli/test_setup_openclaw_migration.py` | test | 680 | 30K | Tests for OpenClaw migration integration in the setup wizard. |
| `tests/chiper_cli/test_setup_prompt_menus.py` | test | 52 | 2K | symbols: def test_prompt_strips_bracketed_paste_markers, def test_password_prompt_strips_bracketed_paste_markers, def test_prompt_choice_uses_curses_h |
| `tests/chiper_cli/test_setup_reconfigure.py` | test | 287 | 11K | Tests for the setup wizard's returning-user behavior. On an existing install: - Bare `chiper setup` drops straight into the full reconfigure wizard (e |
| `tests/chiper_cli/test_signal_handler_kanban_worker.py` | test | 230 | 8K | Regression test for #28181 — kanban worker SIGTERM must terminate the process. The single-query signal handler in cli.py (``_signal_handler_q``) raise |
| `tests/chiper_cli/test_skills_config.py` | test | 343 | 15K | Tests for chiper_cli/skills_config.py and skills_tool disabled filtering. |
| `tests/chiper_cli/test_skills_hub.py` | test | 783 | 29K | symbols: class _DummyLockFile, def hub_env, def three_source_env, def _capture |
| `tests/chiper_cli/test_skills_install_flags.py` | test | 127 | 3K | Tests for --yes / --force flag separation in `chiper skills install`. --yes / -y → skip_confirm (bypass interactive prompt, needed in TUI mode) --forc |
| `tests/chiper_cli/test_skills_skip_confirm.py` | test | 173 | 8K | Tests for skip_confirm and invalidate_cache behavior in /skills install and /skills uninstall slash commands. Slash commands always skip confirmation  |
| `tests/chiper_cli/test_skills_subparser.py` | test | 34 | 1K | Test that skills subparser doesn't conflict (regression test for #898). |
| `tests/chiper_cli/test_skin_engine.py` | test | 390 | 15K | Tests for chiper_cli.skin_engine — the data-driven skin/theme system. |
| `tests/chiper_cli/test_slack_cli.py` | test | 30 | 1K | Tests for Slack CLI helpers. |
| `tests/chiper_cli/test_spotify_auth.py` | test | 183 | 6K | symbols: def test_store_provider_state_can_skip_active_provider, def test_resolve_spotify_runtime_credentials_refreshes_without_changing_active_provid |
| `tests/chiper_cli/test_startup_plugin_gating.py` | test | 180 | 7K | Guards for CLI startup performance regression. ``chiper_cli.main`` skips eager plugin discovery at argparse-setup time when the invocation is clearly  |
| `tests/chiper_cli/test_status.py` | test | 353 | 17K | symbols: def test_show_status_includes_tavily_key, def test_show_status_termux_gateway_section_skips_systemctl, def test_show_status_reports_nous_auth |
| `tests/chiper_cli/test_status_model_provider.py` | test | 211 | 9K | Tests for chiper_cli.status model/provider display. |
| `tests/chiper_cli/test_subcommands_batch.py` | test | 146 | 7K | Smoke tests for the batch-extracted subcommand parser builders. Each ``build_<group>_parser`` should attach its subcommand to a subparsers group and w |
| `tests/chiper_cli/test_subcommands_followup.py` | test | 66 | 3K | Smoke tests for the Phase 2 follow-up subcommand builders (promoted handlers). These 9 subcommands had their handler defined as a closure inside main( |
| `tests/chiper_cli/test_subcommands_profile_gateway.py` | test | 123 | 3K | Unit tests for extracted subcommand parser builders (profile, gateway). Confirms the builders attach the same subactions and ``func=`` dispatch that l |
| `tests/chiper_cli/test_subparser_routing_fallback.py` | test | 65 | 2K | Tests for the defensive subparser routing workaround (bpo-9338). The main() function in chiper_cli/main.py sets subparsers.required=True when argv con |
| `tests/chiper_cli/test_subprocess_timeouts.py` | test | 44 | 1K | Tests for subprocess.run() timeout coverage in CLI utilities. |
| `tests/chiper_cli/test_suppress_eio_on_interrupt.py` | test | 234 | 10K | Tests for OSError EIO suppression during interrupt shutdown (#13710). When the user interrupts a running task, prompt_toolkit tries to flush stdout du |
| `tests/chiper_cli/test_system_stats_platform.py` | test | 44 | 1K | symbols: def test_windows_11_build_displays_as_windows_11, def test_windows_10_build_keeps_windows_10_label, def test_non_windows_platform_unchanged |
| `tests/chiper_cli/test_systemd_optional_directives.py` | test | 247 | 8K | Tests for systemd optional-directive normalization (issue #41119). On older systemd versions that don't support RestartMaxDelaySec / RestartSteps, the |
| `tests/chiper_cli/test_teams_pipeline_plugin_cli.py` | test | 214 | 7K | Tests for the teams_pipeline plugin CLI. |
| `tests/chiper_cli/test_telegram_managed_bot.py` | test | 355 | 12K | Tests for chiper_cli.telegram_managed_bot — QR codes, deep links, pairing. |
| `tests/chiper_cli/test_tencent_tokenhub_provider.py` | test | 508 | 20K | Tests for Tencent TokenHub provider support (Hy3 Preview). |
| `tests/chiper_cli/test_terminal_menu_fallbacks.py` | test | 131 | 5K | Regression tests for numbered fallbacks when the interactive curses menu cannot initialize (e.g. non-TTY, curses unavailable, terminal error). |
| `tests/chiper_cli/test_timeouts.py` | test | 308 | 9K | symbols: def _write_config, def test_model_timeout_override_wins, def test_provider_timeout_used_when_no_model_override, def test_model_stale_timeout_ |
| `tests/chiper_cli/test_tips.py` | test | 71 | 2K | Tests for chiper_cli/tips.py — random tip display at session start. |
| `tests/chiper_cli/test_tool_token_estimation.py` | test | 282 | 9K | Tests for tool token estimation and curses_ui status_fn support. |
| `tests/chiper_cli/test_tools_config.py` | test | 1543 | 57K | Tests for chiper_cli.tools_config platform tool persistence. |
| `tests/chiper_cli/test_tools_disable_enable.py` | test | 224 | 11K | Tests for chiper tools disable/enable/list command (backend). |
| `tests/chiper_cli/test_tts_picker.py` | test | 187 | 7K | Tests for the TTS plugin picker surface in chiper_cli/tools_config.py (issue #30398). Covers ``_plugin_tts_providers()`` and the ``_visible_providers( |
| `tests/chiper_cli/test_tui_bundled.py` | test | 20 | 746B | symbols: def test_tui_finds_bundled_entry_js, def test_tui_returns_none_when_no_bundle |
| `tests/chiper_cli/test_tui_heap_sizing.py` | test | 123 | 4K | Tests for cgroup-aware TUI V8 heap sizing. V8 is not cgroup-aware: a flat ``--max-old-space-size=8192`` lets the heap grow toward 8GB in a memory-limi |
| `tests/chiper_cli/test_tui_mouse_residue_suppression.py` | test | 92 | 4K | Tests for the TUI-hot-path mouse-residue suppression. The Python launcher (`chiper --tui …`) has a ~100–300ms cold-start window where stdin is still i |
| `tests/chiper_cli/test_tui_npm_install.py` | test | 506 | 19K | _tui_need_npm_install: auto npm when node_modules is behind the lockfile. |
| `tests/chiper_cli/test_tui_resume_flow.py` | test | 1097 | 34K | symbols: def _args, def main_mod, def test_cmd_chat_tui_continue_uses_latest_tui_session, def test_cmd_chat_tui_continue_falls_back_to_latest_cli_sess |
| `tests/chiper_cli/test_uninstall_node_symlinks.py` | test | 166 | 6K | Tests for chiper_cli.uninstall.remove_node_symlinks. Regression for #34536: the POSIX installer drops node/npm/npx symlinks in ~/.local/bin pointing i |
| `tests/chiper_cli/test_update_autostash.py` | test | 903 | 37K | symbols: def _patch_managed_uv, def test_stash_local_changes_if_needed_returns_none_when_tree_clean, def test_stash_local_changes_if_needed_returns_sp |
| `tests/chiper_cli/test_update_check.py` | test | 280 | 11K | Tests for the update check mechanism in chiper_cli.banner. |
| `tests/chiper_cli/test_update_concurrent_quarantine.py` | test | 624 | 22K | Tests for issue #26670 — concurrent chiper.exe detection and improved quarantine retry / reboot-deferred fallback during `chiper update` on Windows. T |
| `tests/chiper_cli/test_update_config_clears_custom_fields.py` | test | 84 | 3K | Tests for chiper_cli.auth._update_config_for_provider clearing stale fields. When the user switches from a custom provider (e.g. MiniMax with ``api_mo |
| `tests/chiper_cli/test_update_hangup_protection.py` | test | 322 | 11K | Tests for SIGHUP protection and stdout mirroring in ``chiper update``. Covers ``_UpdateOutputStream``, ``_install_hangup_protection``, and ``_finalize |
| `tests/chiper_cli/test_update_interrupted_recovery.py` | test | 218 | 8K | Tests for interrupted-install self-heal (the ``.update-incomplete`` marker). Covers the breadcrumb lifecycle and the launch-time recovery guard added  |
| `tests/chiper_cli/test_update_modified_notice.py` | test | 53 | 2K | Guard: every `chiper update` path that reports user-modified skills must also tell the user how to find them. `chiper update` keeps (does not overwrit |
| `tests/chiper_cli/test_update_post_pull_syntax_guard.py` | test | 153 | 6K | Tests for the post-pull syntax guard in ``chiper update``. When a bad commit lands on ``main`` with a syntax error in a critical file (e.g. orphan mer |
| `tests/chiper_cli/test_update_stale_dashboard.py` | test | 436 | 18K | Tests for the stale-dashboard handling run at the end of ``chiper update``. ``chiper update`` detects ``chiper dashboard`` processes left over from th |
| `tests/chiper_cli/test_update_yes_flag.py` | test | 137 | 6K | Tests for `chiper update --yes / -y` — assume yes for interactive prompts. Covers: 1. argparse parses the flag 2. Config-migration prompt is auto-answ |
| `tests/chiper_cli/test_update_zip_symlink_reject.py` | test | 131 | 5K | Regression: _update_via_zip must reject ZIP members with symlink mode. A symlink member in a downloaded update ZIP would let an attacker who can serve |
| `tests/chiper_cli/test_user_providers_model_switch.py` | test | 1124 | 39K | Tests for user-defined providers (providers: dict) in /model. These tests ensure that providers defined in the config.yaml ``providers:`` section are  |
| `tests/chiper_cli/test_uv_tool_update.py` | test | 342 | 15K | Tests for uv-tool install detection in the update path (issue #29700). ``uv tool install chiper-agent`` lives outside any venv, so the previous ``uv p |
| `tests/chiper_cli/test_verify_core_dependencies.py` | test | 266 | 12K | Tests for _verify_core_dependencies_installed. Regression coverage for the partial-install bug where uv's incremental resolver silently failed to land |
| `tests/chiper_cli/test_video_gen_picker.py` | test | 237 | 8K | Tests for plugin video_gen providers in the tools picker. Covers the reconfigure path that previously failed to write ``video_gen.provider`` when a us |
| `tests/chiper_cli/test_voice_wrapper.py` | test | 709 | 28K | Tests for ``chiper_cli.voice`` — the TUI gateway's voice wrapper. The module is imported *lazily* by ``tui_gateway/server.py`` so that a box with miss |
| `tests/chiper_cli/test_web_oauth_dispatch.py` | test | 806 | 28K | Regression tests for the OAuth dispatcher in chiper_cli.web_server. Bug history (2026-05-09): the `_OAUTH_PROVIDER_CATALOG` had two entries flagged `` |
| `tests/chiper_cli/test_web_server.py` | test | 5481 | 220K | Tests for chiper_cli.web_server and related config utilities. |
| `tests/chiper_cli/test_web_server_cron_profiles.py` | test | 199 | 7K | Regression tests for dashboard cron job profile routing. |
| `tests/chiper_cli/test_web_server_files.py` | test | 438 | 15K | Tests for the dashboard-managed file browser API. |
| `tests/chiper_cli/test_web_server_fs.py` | test | 188 | 6K | symbols: def client, def test_fs_list_sorts_and_hides_noise, def test_fs_list_accepts_relative_paths, def test_fs_list_missing_path_returns_structured |
| `tests/chiper_cli/test_web_server_host_header.py` | test | 217 | 8K | Tests for GHSA-ppp5-vxwm-4cf7 — Host-header validation. DNS rebinding defence: a victim browser that has the dashboard open could be tricked into fetc |
| `tests/chiper_cli/test_web_server_messaging_profiles.py` | test | 223 | 8K | Regression tests for profile-scoped dashboard Channels endpoints. Before the ``profile`` parameter existed, ``/api/messaging/platforms`` always read/w |
| `tests/chiper_cli/test_web_server_oauth_write.py` | test | 53 | 1K | symbols: class _DummyPool, def oauth_file, def test_dashboard_oauth_write_uses_owner_only_permissions, def test_dashboard_oauth_write_uses_atomic_repl |
| `tests/chiper_cli/test_web_server_profile_unification.py` | test | 556 | 23K | Regression tests for the machine-dashboard multi-profile unification. The dashboard is ONE machine-level management surface: config, env, MCP, model,  |
| `tests/chiper_cli/test_web_server_pty_import.py` | test | 83 | 4K | Test the platform-branched PTY bridge import in chiper_cli.web_server. The /api/pty WebSocket handler in web_server.py picks its bridge at import time |
| `tests/chiper_cli/test_web_server_session_search.py` | test | 90 | 3K | symbols: class _FakeSessionDB, def test_desktop_session_search_merges_id_matches_before_content_matches |
| `tests/chiper_cli/test_web_server_skill_editor.py` | test | 259 | 9K | Tests for the dashboard skill editor endpoints and cron skill attachment. The Skills page can now create/edit custom skills (SKILL.md) and the Cron pa |
| `tests/chiper_cli/test_web_server_skills_profiles.py` | test | 213 | 8K | Regression tests for dashboard profile-scoped skills/toolsets management. "Set as active" on the Profiles page only flips the sticky ``active_profile` |
| `tests/chiper_cli/test_web_ui_build.py` | test | 337 | 16K | Tests for _web_ui_build_needed — staleness check for the web UI dist. Critical invariant: the dashboard Vite build outputs to chiper_cli/web_dist/ (vi |
| `tests/chiper_cli/test_web_ui_build_gate.py` | test | 168 | 7K | Tests for the web UI build gate. Kebijakan yang dikunci di sini: * ``chiper dashboard`` -> SELALU membangun UI (itu permintaan user) dan menulis penan |
| `tests/chiper_cli/test_webhook_cli.py` | test | 213 | 8K | Tests for chiper_cli/webhook.py — webhook subscription CLI. |
| `tests/chiper_cli/test_whatsapp_cloud_setup.py` | test | 406 | 17K | Tests for the WhatsApp Cloud API setup wizard. Covers: - Field-shape validators (catch the #1 setup mistake — phone number in the Phone Number ID fiel |
| `tests/chiper_cli/test_whatsapp_setup_ordering.py` | test | 140 | 5K | Regression tests for ``cmd_whatsapp`` env-var write ordering. Before the fix, ``chiper whatsapp`` wrote ``WHATSAPP_ENABLED=true`` at step 2 — before n |
| `tests/chiper_cli/test_win_pty_bridge.py` | test | 315 | 12K | Unit tests for chiper_cli.win_pty_bridge — ConPTY spawning + byte forwarding. Windows-only counterpart to tests/chiper_cli/test_pty_bridge.py. Drives  |
| `tests/chiper_cli/test_windows_native_docs.py` | test | 10 | 504B | symbols: def test_windows_native_install_path_docs_match_installer |
| `tests/chiper_cli/test_xai_curated_models.py` | test | 14 | 465B | Regression tests for xAI curated model list (OAuth picker). |
| `tests/chiper_cli/test_xai_model_flow.py` | test | 78 | 3K | symbols: def test_xai_model_flow_reauth_uses_standard_radio_prompt, def test_xai_model_flow_cancel_skips_reauth, def test_auth_credentials_choice_fall |
| `tests/chiper_cli/test_xai_oauth_pkce_token_exchange.py` | test | 359 | 14K | Regression coverage for xAI OAuth PKCE token exchange (issue #26990). Issue [#26990] reported that ``chiper auth add xai-oauth`` succeeds at the brows |
| `tests/chiper_cli/test_xai_oauth_profile_auth.py` | test | 79 | 3K | Regression tests for xAI OAuth auth resolution in profile/cron contexts. |
| `tests/chiper_cli/test_xai_oauth_refresh.py` | test | 43 | 1K | symbols: def _jwt_with_exp, def test_xai_oauth_refresh_skew_is_one_hour, def test_xai_oauth_token_expiring_uses_one_hour_skew, def test_xai_oauth_toke |
| `tests/chiper_cli/test_xai_oauth_writethrough.py` | test | 169 | 6K | Regression tests for xAI OAuth refresh write-through to the global root. Companion to ``test_xai_oauth_profile_auth.py``. That file covers the READ fa |
| `tests/chiper_cli/test_xai_provider_labels.py` | test | 16 | 695B | Regression tests for xAI provider label disambiguation. |
| `tests/chiper_cli/test_xai_retirement.py` | test | 274 | 10K | Unit tests for chiper_cli.xai_retirement (May 15, 2026 model retirement). |
| `tests/chiper_cli/test_xiaomi_provider.py` | test | 374 | 15K | Tests for Xiaomi MiMo provider support. |
| `tests/chiper_state/test_get_anchored_view.py` | test | 161 | 7K | Tests for SessionDB.get_anchored_view — anchored window + session bookends. Used by the discovery shape of session_search: an FTS5 match becomes the a |
| `tests/chiper_state/test_get_messages_around.py` | test | 148 | 6K | Tests for SessionDB.get_messages_around (anchored-window primitive). Used by session_search both for the discovery shape (FTS5 match as anchor) and th |
| `tests/chiper_state/test_resolve_resume_session_id.py` | test | 96 | 3K | Regression guard for #15000: --resume <id> after compression loses messages. Context compression ends the current session and forks a new child sessio |
| `tests/chiper_state/test_session_archiving.py` | test | 51 | 2K | symbols: def db, def _compression_pair, def test_archiving_compression_tip_archives_projected_root, def test_unarchiving_compression_tip_unarchives_pr |
| `tests/cli/__init__.py` | test | 0 | 0B |  |
| `tests/cli/test_bracketed_paste_timeout.py` | test | 157 | 6K | Tests for bracketed-paste timeout safety valve (#16263). Verifies the production helper in cli.py monkey-patches prompt_toolkit's Vt100Parser.feed() s |
| `tests/cli/test_branch_command.py` | test | 242 | 9K | Tests for the /branch (/fork) command — session branching. Verifies that: - Branching creates a new session with copied conversation history - The ori |
| `tests/cli/test_busy_input_mode_command.py` | test | 123 | 4K | Tests for the /busy CLI command and busy-input-mode config handling. |
| `tests/cli/test_cli_approval_ui.py` | test | 644 | 25K | symbols: class _FakeBuffer, def _make_cli_stub, def _make_background_cli_stub, class TestCliApprovalUi |
| `tests/cli/test_cli_background_status_indicator.py` | test | 191 | 7K | Tests for the /background indicator in the CLI status bar. The classic prompt_toolkit status bar shows `▶ N` when N tasks launched via `/background` a |
| `tests/cli/test_cli_background_tui_refresh.py` | test | 102 | 3K | Tests for CLI background command TUI refresh behavior. Ensures the TUI is properly refreshed before printing background task output to prevent spinner |
| `tests/cli/test_cli_bracketed_paste_sanitizer.py` | test | 49 | 2K | Tests for defensive bracketed-paste wrapper stripping in the CLI. |
| `tests/cli/test_cli_browser_connect.py` | test | 253 | 11K | Tests for CLI browser CDP auto-launch helpers. |
| `tests/cli/test_cli_context_warning.py` | test | 165 | 7K | Tests for the low context length warning in the CLI banner. |
| `tests/cli/test_cli_copy_command.py` | test | 71 | 2K | Tests for CLI /copy command. |
| `tests/cli/test_cli_extension_hooks.py` | test | 138 | 5K | Tests for protected ChiperCLI TUI extension hooks. Verifies that wrapper CLIs can extend the TUI via: - _get_extra_tui_widgets() - _register_extra_tui |
| `tests/cli/test_cli_external_editor.py` | test | 105 | 3K | Tests for CLI external-editor support. |
| `tests/cli/test_cli_file_drop.py` | test | 249 | 10K | Tests for _detect_file_drop — file path detection that prevents dragged/pasted absolute paths from being mistaken for slash commands. |
| `tests/cli/test_cli_force_redraw.py` | test | 187 | 7K | Tests for CLI redraw helpers used to recover from terminal buffer drift. Covers: - _force_full_redraw (#8688 cmux tab switch, /redraw, Ctrl+L) - the r |
| `tests/cli/test_cli_goal_interrupt.py` | test | 220 | 9K | Tests for CLI goal-continuation interrupt handling. Covers: - Ctrl+C during a /goal turn auto-pauses the goal (no more continuations). - Empty/whitesp |
| `tests/cli/test_cli_image_command.py` | test | 109 | 4K | symbols: def _make_cli, def _make_image, class TestImageCommand, class TestCollectQueryImages |
| `tests/cli/test_cli_init.py` | test | 649 | 25K | Tests for ChiperCLI initialization -- catches configuration bugs that only manifest at runtime (not in mocked unit tests). |
| `tests/cli/test_cli_insights_command.py` | test | 43 | 1K | symbols: class _InsightsEngineStub, def _run_show_insights, def test_cli_insights_accepts_positional_days, def test_cli_insights_keeps_days_flag_and_s |
| `tests/cli/test_cli_interrupt_subagent.py` | test | 170 | 7K | End-to-end test simulating CLI interrupt during subagent execution. Reproduces the exact scenario: 1. Parent agent calls delegate_task 2. Child agent  |
| `tests/cli/test_cli_light_mode.py` | test | 176 | 8K | Tests for the light-mode terminal detection + color remap in cli.py. Covers the env-override path and the SkinConfig.get_color() wrapper that the resi |
| `tests/cli/test_cli_loading_indicator.py` | test | 72 | 3K | Regression tests for loading feedback on slow slash commands. |
| `tests/cli/test_cli_markdown_rendering.py` | test | 193 | 6K | symbols: def _render_to_text, def test_final_assistant_content_uses_markdown_renderable, def test_final_assistant_content_preserves_windows_hidden_dir |
| `tests/cli/test_cli_mcp_config_watch.py` | test | 103 | 4K | Tests for automatic MCP reload when config.yaml mcp_servers section changes. |
| `tests/cli/test_cli_new_session.py` | test | 308 | 11K | Regression tests for CLI fresh-session commands. |
| `tests/cli/test_cli_prefix_matching.py` | test | 160 | 7K | Tests for slash command prefix matching in ChiperCLI.process_command. |
| `tests/cli/test_cli_preloaded_skills.py` | test | 127 | 4K | symbols: def _make_real_cli, class _DummyCLI, def test_main_applies_preloaded_skills_to_system_prompt, def test_main_raises_for_unknown_preloaded_skil |
| `tests/cli/test_cli_provider_resolution.py` | test | 721 | 28K | symbols: def _reset_modules, def _restore_cli_and_tool_modules, def _install_prompt_toolkit_stubs, def _import_cli |
| `tests/cli/test_cli_reload_skills.py` | test | 99 | 4K | Tests for the ``/reload-skills`` CLI slash command (``ChiperCLI._reload_skills``). The CLI handler prints the diff (name + description) for the user a |
| `tests/cli/test_cli_resume_command.py` | test | 289 | 12K | symbols: def _make_cli, class TestCliResumeCommand, class TestPendingResumeNumberedSelection, class TestRestoreSessionCwdMarkup |
| `tests/cli/test_cli_retry.py` | test | 49 | 1K | Regression tests for CLI /retry history replacement semantics. |
| `tests/cli/test_cli_save_config_value.py` | test | 134 | 5K | Tests for save_config_value() in cli.py — atomic write behavior. |
| `tests/cli/test_cli_secret_capture.py` | test | 147 | 4K | symbols: class _FakeBuffer, class _FakeApp, def _make_cli_stub, def test_secret_capture_callback_can_be_completed_from_cli_state_machine |
| `tests/cli/test_cli_shift_enter_newline.py` | test | 88 | 3K | Verify Shift+Enter byte sequences parse to the same key tuple Alt+Enter produces, so the existing Alt+Enter newline handler in `cli.py` fires for term |
| `tests/cli/test_cli_shutdown_memory_messages.py` | test | 111 | 4K | Regression tests for #15165 (CLI sibling site) — CLI exit cleanup must forward the agent's conversation transcript to ``shutdown_memory_provider`` so  |
| `tests/cli/test_cli_skin_integration.py` | test | 117 | 4K | symbols: def _make_cli_stub, class TestCliSkinPromptIntegration, class TestAnsiRichTextHelper |
| `tests/cli/test_cli_status_bar.py` | test | 663 | 24K | symbols: def _make_cli, def _attach_agent, class TestCLIStatusBar, class TestCLIUsageReport |
| `tests/cli/test_cli_status_command.py` | test | 101 | 3K | Tests for CLI /status command behavior. |
| `tests/cli/test_cli_steer_busy_path.py` | test | 146 | 6K | Regression tests for classic-CLI mid-run /steer dispatch. Background ---------- /steer sent while the agent is running used to be queued through ``sel |
| `tests/cli/test_cli_terminal_response_sanitizer.py` | test | 81 | 3K | Tests for defensive terminal control-response stripping in the CLI. Covers Cursor Position Report (CPR / DSR) responses that occasionally leak into th |
| `tests/cli/test_cli_terminal_shortcuts.py` | test | 49 | 2K | Regression tests for terminal navigation/focus escape sequences. Ghostty/macOS window and tab navigation can deliver terminal focus reports (CSI I / C |
| `tests/cli/test_cli_tools_command.py` | test | 130 | 6K | Tests for /tools slash command handler in the interactive CLI. |
| `tests/cli/test_cli_user_message_preview.py` | test | 92 | 3K | symbols: def _make_cli, class TestSubmittedUserMessagePreview |
| `tests/cli/test_cli_yolo_toggle.py` | test | 244 | 10K | Regression tests for the CLI ``/yolo`` in-chat toggle. Pre-fix bug (issue #33925): ``cli.ChiperCLI._toggle_yolo`` mutated only ``os.environ["CHIPER_YO |
| `tests/cli/test_compress_focus.py` | test | 118 | 4K | Tests for /compress <focus> — guided compression with focus topic. Inspired by Claude Code's /compact <focus> feature. |
| `tests/cli/test_compress_here.py` | test | 119 | 5K | Tests for /compress here [N] — boundary-aware partial compression. Verifies the CLI handler (_manual_compress) splits the history, compresses only the |
| `tests/cli/test_cprint_bg_thread.py` | test | 308 | 10K | Tests for cli._cprint's bg-thread cooperation with prompt_toolkit. Background: when a prompt_toolkit Application is running, a bg thread that calls `` |
| `tests/cli/test_ctrl_enter_newline.py` | test | 117 | 5K | Regression tests for issue #22379 — Ctrl+Enter newline over SSH/WSL. prompt_toolkit treats c-j (LF) as Enter on POSIX so thin PTYs (docker exec, some  |
| `tests/cli/test_cwd_env_respect.py` | test | 99 | 3K | Tests for CLI/TUI CWD resolution in load_cli_config(). Rules: - Local backend CLI/TUI: always os.getcwd(), ignoring config and inherited env. - Non-lo |
| `tests/cli/test_destructive_slash_confirm.py` | test | 331 | 11K | Tests for cli.ChiperCLI._confirm_destructive_slash. Drives the helper directly via __get__ on a SimpleNamespace stand-in so we don't have to construct |
| `tests/cli/test_destructive_slash_inline_skip_e2e.py` | test | 129 | 4K | End-to-end integration test for the destructive-slash inline-skip path. Drives ``ChiperCLI.process_command("/reset now")`` against a minimal stand-in  |
| `tests/cli/test_exit_delete_session.py` | test | 119 | 4K | Tests for `/exit --delete` and `/quit --delete` session deletion. Ports the behavior from google-gemini/gemini-cli#19332: running `/exit` or `/quit` w |
| `tests/cli/test_exit_summary_resume_hint.py` | test | 83 | 4K | Tests for the CLI exit summary's resume hint, including profile-flag support. |
| `tests/cli/test_fast_command.py` | test | 485 | 20K | Tests for the /fast CLI command and service-tier config handling. |
| `tests/cli/test_gquota_command.py` | test | 21 | 777B | symbols: def test_gquota_uses_chat_console_when_tui_is_live |
| `tests/cli/test_manual_compress.py` | test | 184 | 7K | Tests for CLI manual compression messaging. |
| `tests/cli/test_partial_compress.py` | test | 198 | 7K | Tests for chiper_cli.partial_compress — the pure split/parse helpers behind ``/compress here [N]`` (boundary-aware "summarize up to here"). Inspired b |
| `tests/cli/test_personality_none.py` | test | 224 | 9K | Tests for /personality none — clearing personality overlay. |
| `tests/cli/test_prefill_config.py` | test | 35 | 1K | Regression tests for CLI prefill config key compatibility. |
| `tests/cli/test_prepend_note_to_message.py` | test | 80 | 3K | Tests for cli._prepend_note_to_message. Regression coverage for the TypeError raised when a queued /model or /reload-skills note was prepended to a mu |
| `tests/cli/test_prompt_text_input_thread_safety.py` | test | 101 | 4K | Tests for ``ChiperCLI._prompt_text_input`` thread-safe input dispatch. Raw ``input()`` prompts can race with prompt_toolkit when called from the TUI.  |
| `tests/cli/test_quick_commands.py` | test | 248 | 11K | Tests for user-defined quick commands that bypass the agent loop. |
| `tests/cli/test_reasoning_command.py` | test | 770 | 29K | Tests for the combined /reasoning command. Covers both reasoning effort level management and reasoning display toggle, plus the reasoning extraction a |
| `tests/cli/test_resume_display.py` | test | 730 | 27K | Tests for session resume history display — _display_resumed_history() and _preload_resumed_session(). Verifies that resuming a session shows a compact |
| `tests/cli/test_resume_quiet_stderr.py` | test | 120 | 5K | Tests for /resume status lines going to stderr in quiet mode (#11793). The fix in cli._init_agent routes three messages to stderr when ``tool_progress |
| `tests/cli/test_save_conversation_location.py` | test | 101 | 3K | Tests for /save — the conversation snapshot slash command. Regression: the old implementation wrote ``chiper_conversation_<ts>.json`` to the current w |
| `tests/cli/test_session_boundary_hooks.py` | test | 103 | 4K | symbols: def test_session_hooks_in_valid_hooks, def test_session_finalize_on_reset, def test_session_finalize_on_cleanup, def test_interrupted_session |
| `tests/cli/test_single_query_session_finalize.py` | test | 270 | 8K | symbols: def reset_single_query_finalize_state, def test_finalize_single_query_runs_cleanup_without_reemitting_finalize_before_release, def test_final |
| `tests/cli/test_slash_command_interrupt.py` | test | 113 | 4K | Tests for the KeyboardInterrupt guard around slash command dispatch. A Ctrl+C during a slow slash command (e.g. /skills browse on a large skill tree,  |
| `tests/cli/test_slash_confirm_windows.py` | test | 404 | 16K | Regression tests for #30768, #32383, and #33961. ``_prompt_text_input_modal`` answers destructive-slash confirmations through a queue-based modal driv |
| `tests/cli/test_steer_inline_repaint_34569.py` | test | 116 | 4K | Regression guard for issue #34569 — inline /steer (and /model) submit must repaint the input area after clearing the buffer. Mechanism of the bug ---- |
| `tests/cli/test_stream_delta_think_tag.py` | test | 137 | 5K | Tests for _stream_delta's handling of <think> tags in prose vs real reasoning blocks. |
| `tests/cli/test_surrogate_sanitization.py` | test | 335 | 13K | Tests for surrogate character sanitization in user input. Surrogates (U+D800..U+DFFF) are invalid in UTF-8 and crash json.dumps() inside the OpenAI SD |
| `tests/cli/test_tool_progress_scrollback.py` | test | 228 | 11K | Tests for stacked tool progress scrollback lines in the CLI TUI. When tool_progress_mode is "all" or "new", _on_tool_progress should print persistent  |
| `tests/cli/test_tui_terminal_reset_on_exit.py` | test | 212 | 8K | Regression tests for GitHub #36823 — the TUI must reset terminal input modes on exit so focus-reporting / mouse-tracking escape sequences don't leak i |
| `tests/cli/test_update_command.py` | test | 150 | 6K | Tests for the /update slash command in the classic CLI and TUI launcher. Verifies that ``ChiperCLI._handle_update_command`` correctly: - Refuses to ru |
| `tests/cli/test_version_command.py` | test | 28 | 807B | Tests for the /version slash command. |
| `tests/cli/test_worktree.py` | test | 1013 | 36K | Tests for git worktree isolation (CLI --worktree / -w flag). Verifies worktree creation, cleanup, .worktreeinclude handling, .gitignore management, an |
| `tests/cli/test_worktree_security.py` | test | 130 | 4K | Security-focused integration tests for CLI worktree setup. |
| `tests/conftest.py` | test | 921 | 35K | Shared fixtures for the chiper-agent test suite. Hermetic-test invariants enforced here (see AGENTS.md for rationale): 1. **No credential env vars.**  |
| `tests/cron/__init__.py` | test | 0 | 0B |  |
| `tests/cron/test_blueprint_catalog.py` | test | 245 | 9K | Tests for Automation Blueprints — the parameterized automation blueprint system. Covers the core catalog/slot schema/renderers/fill (cron/blueprint_ca |
| `tests/cron/test_codex_execution_paths.py` | test | 192 | 6K | symbols: def _patch_agent_bootstrap, def _codex_message_response, class _UnauthorizedError, class _FakeOpenAI |
| `tests/cron/test_compute_next_run_last_run_at.py` | test | 87 | 4K | Test that compute_next_run uses last_run_at for cron jobs. Regression test for: cron jobs computing next_run_at from _chiper_now() instead of from las |
| `tests/cron/test_cron_context_from.py` | test | 420 | 15K | Tests for cron job context_from feature (issue #5439 Option C). |
| `tests/cron/test_cron_inactivity_timeout.py` | test | 313 | 12K | Tests for cron job inactivity-based timeout. Tests cover: - Active agent runs indefinitely (no inactivity timeout) - Idle agent triggers inactivity ti |
| `tests/cron/test_cron_no_agent.py` | test | 331 | 11K | Tests for cronjob no_agent mode — script-driven jobs that skip the LLM. Covers: * ``create_job(no_agent=True)`` shape, validation, and serialization.  |
| `tests/cron/test_cron_prompt_injection_skill.py` | test | 452 | 19K | Regression guard: skill content loaded at cron runtime must be scanned. #3968 attack chain: `_scan_cron_prompt` runs on the user-supplied prompt at cr |
| `tests/cron/test_cron_script.py` | test | 542 | 19K | Tests for cron job script injection feature. Tests cover: - Script field in job creation / storage / update - Script execution and output injection in |
| `tests/cron/test_cron_workdir.py` | test | 392 | 15K | Tests for per-job workdir support in cron jobs. Covers: - jobs.create_job: param plumbing, validation, default-None preserved - jobs._normalize_workdi |
| `tests/cron/test_cronjob_schema.py` | test | 41 | 2K | Tests for the cronjob tool schema shape. Guards the description text that flags ``schedule`` (and ``prompt``) as REQUIRED for ``action=create`` — the  |
| `tests/cron/test_file_permissions.py` | test | 134 | 5K | Tests for file permissions hardening on sensitive files. |
| `tests/cron/test_jobs.py` | test | 993 | 41K | Tests for cron/jobs.py — schedule parsing, job CRUD, and due-job detection. |
| `tests/cron/test_jobs_crossprocess_lock.py` | test | 127 | 5K | Regression test for the jobs.json cross-process lock. Background: ``chiper cron pause`` runs in its own process (CLI → cronjob tool → ``pause_job`` →  |
| `tests/cron/test_parallel_pool.py` | test | 274 | 10K | Tests for the persistent parallel pool and running-job guard in cron/scheduler.py. These verify the fix for the tick-blocking issue where as_completed |
| `tests/cron/test_rewrite_skill_refs.py` | test | 289 | 10K | Tests for cron.jobs.rewrite_skill_refs — the curator integration that keeps scheduled cron jobs pointing at the right skill names after a consolidatio |
| `tests/cron/test_scheduler.py` | test | 2761 | 114K | Tests for cron/scheduler.py — origin resolution, delivery routing, and error logging. |
| `tests/cron/test_scheduler_mcp_init.py` | test | 53 | 2K | Regression tests for MCP server availability in cron jobs. Background ========== ``cron/scheduler.py:run_job()`` constructs ``AIAgent(...)`` directly  |
| `tests/cron/test_suggestions.py` | test | 198 | 8K | Tests for the Suggested Cron Jobs feature. Covers the store (add/dedup/cap/accept/dismiss/latch), catalog seeding, the blueprint->suggestion bridge, a |
| `tests/docker/__init__.py` | test | 0 | 0B |  |
| `tests/docker/conftest.py` | test | 139 | 5K | Shared fixtures for docker-image integration tests. Tests in this directory build the image with the current ``Dockerfile`` and exercise it via ``dock |
| `tests/docker/test_container_restart.py` | test | 329 | 13K | Container-restart survives per-profile gateway registrations. The s6 dynamic scandir at /run/service/ lives on tmpfs and is wiped on every container r |
| `tests/docker/test_dashboard.py` | test | 415 | 17K | Harness: dashboard opt-in via CHIPER_DASHBOARD. Today (tini): dashboard starts once when CHIPER_DASHBOARD=1; if it crashes it stays dead. After Phase  |
| `tests/docker/test_docker_exec_privilege_drop.py` | test | 290 | 12K | Regression tests for the docker-exec privilege-drop shim. The shim (docker/chiper-exec-shim.sh, installed at /opt/chiper/bin/chiper) exists to prevent |
| `tests/docker/test_dump_build_sha.py` | test | 104 | 4K | Regression test: ``chiper dump`` reports a real git SHA inside the container. Background: ``.dockerignore`` excludes ``.git``, so ``git rev-parse HEAD |
| `tests/docker/test_gateway_run_supervised.py` | test | 395 | 17K | Harness: `docker run <image> gateway run` redirects to supervised mode. Before the s6 migration, ``docker run Chiper/chiper-agent gateway run`` was th |
| `tests/docker/test_immutable_install_permissions.py` | test | 67 | 2K | Docker smoke tests for immutable install permissions. |
| `tests/docker/test_main_invocation.py` | test | 79 | 3K | Harness: docker run <image> [cmd...] invocation patterns. These tests MUST pass on the current tini-based image AND continue to pass after the Phase 2 |
| `tests/docker/test_profile_gateway.py` | test | 138 | 5K | Harness: per-profile gateway start/stop inside the container. Phase 4 wires `chiper -p <profile> gateway start/stop` through the s6 ServiceManager dis |
| `tests/docker/test_s6_profile_gateway_integration.py` | test | 129 | 5K | Harness: in-container integration tests for S6ServiceManager. The unit tests in tests/chiper_cli/test_service_manager.py exercise the class against a  |
| `tests/docker/test_tui_passthrough.py` | test | 65 | 2K | Harness: interactive TUI TTY passthrough. Uses ``script -qc`` on the host to allocate a PTY for the docker client, which then allocates a container-si |
| `tests/docker/test_tui_prebuilt_bundle.py` | test | 79 | 4K | Harness: the image ships a prebuilt TUI bundle, not a runtime npm install. Regression guard for the hosted-chat failure where the embedded dashboard C |
| `tests/docker/test_zombie_reaping.py` | test | 45 | 2K | Harness: PID 1 must reap orphaned zombie processes. tini (current PID 1) reaps zombies via its built-in subreaper behavior. s6-overlay's ``/init`` (Ph |
| `tests/e2e/__init__.py` | test | 0 | 0B |  |
| `tests/e2e/conftest.py` | test | 436 | 14K | Shared fixtures for gateway e2e tests (Telegram, Discord). These tests exercise the full async message flow: adapter.handle_message(event) → backgroun |
| `tests/e2e/matrix_xsign_bootstrap/README.md` | docs | 49 | 2K | Matrix cross-signing bootstrap — E2E test |
| `tests/e2e/matrix_xsign_bootstrap/docker-compose.yml` | yaml | 21 | 859B |  |
| `tests/e2e/matrix_xsign_bootstrap/test_bootstrap.py` | test | 331 | 14K | End-to-end test for Matrix cross-signing auto-bootstrap. Spins a real Continuwuity homeserver in docker, registers a fresh bot, runs the patched ``Mat |
| `tests/e2e/test_discord_adapter.py` | test | 155 | 6K | Minimal e2e tests for Discord mention stripping + /command detection. Covers the fix for slash commands not being recognized when sent via @mention in |
| `tests/e2e/test_platform_commands.py` | test | 237 | 10K | E2E tests for gateway slash commands (Telegram, Discord). Each test drives a message through the full async pipeline: adapter.handle_message(event) →  |
| `tests/fakes/__init__.py` | test | 0 | 0B |  |
| `tests/fakes/fake_ha_server.py` | test | 301 | 10K | Fake Home Assistant server for integration testing. Provides a real HTTP + WebSocket server (via aiohttp.web) that mimics the Home Assistant API surfa |
| `tests/fixtures/plugins/example-dashboard/dashboard/manifest.json` | json | 14 | 387B |  |
| `tests/fixtures/plugins/example-dashboard/dashboard/plugin_api.py` | test | 24 | 1K | Example dashboard plugin — backend API routes (test fixture). This plugin lives under ``tests/fixtures/plugins/`` so it is NOT shipped as part of the  |
| `tests/gateway/__init__.py` | test | 0 | 0B |  |
| `tests/gateway/_plugin_adapter_loader.py` | test | 72 | 3K | Shared helper for loading platform-plugin ``adapter.py`` modules in tests. Every platform plugin under ``plugins/platforms/<name>/`` ships its own ``a |
| `tests/gateway/conftest.py` | test | 479 | 18K | Shared fixtures for gateway tests. The ``_ensure_telegram_mock`` helper guarantees that a minimal mock of the ``telegram`` package is registered in :d |
| `tests/gateway/feishu_helpers.py` | test | 65 | 2K | Shared fixtures for Feishu adapter tests (admission, group policy, dispatch). |
| `tests/gateway/platforms/__init__.py` | test | 0 | 0B |  |
| `tests/gateway/platforms/test_yuanbao_recall_db_only.py` | test | 88 | 3K | Yuanbao recall: branch A1 (exact id) and A2 (content-match) against DB-only transcripts. state.db persists the platform-side ``message_id`` via the `` |
| `tests/gateway/relay/__init__.py` | test | 0 | 0B |  |
| `tests/gateway/relay/stub_connector.py` | test | 75 | 3K | Test-only in-memory stub connector implementing RelayTransport. MUST stay under tests/ — never under plugins/ or gateway/ (a CI guard in test_no_stub_ |
| `tests/gateway/relay/test_auth.py` | test | 167 | 7K | Unit tests for gateway/relay/auth.py — the gateway-side relay auth primitives. Two layers: 1. **Self-consistency** — make_token/verify_token round-tri |
| `tests/gateway/relay/test_contract_doc_conformance.py` | test | 184 | 8K | Cross-repo contract conformance: docs/relay-connector-contract.md ⟷ Python. The contract doc is the formal interface the connector repo (Chiper/gatewa |
| `tests/gateway/relay/test_descriptor.py` | test | 66 | 2K | Tests for the experimental CapabilityDescriptor (relay Phase 0, Task 0.2). |
| `tests/gateway/relay/test_descriptor_from_entry.py` | test | 64 | 2K | Descriptor <- PlatformEntry projection (relay Phase 0, Task 0.3). Proves the CapabilityDescriptor is a projection of the existing PlatformEntry, not a |
| `tests/gateway/relay/test_inbound_receiver.py` | test | 150 | 5K | Unit tests for gateway/relay/inbound_receiver.py. Covers the verify-then-dispatch core (handle_raw): a correctly-signed message delivery is verified + |
| `tests/gateway/relay/test_no_stub_leak.py` | test | 44 | 2K | CI guard: the test-only StubConnector must never leak into production paths. The relay stub connector lives under tests/ and exists only to prove the  |
| `tests/gateway/relay/test_relay_adapter.py` | test | 77 | 2K | RelayAdapter capability-advertisement tests (relay Phase 1, Task 1.1). |
| `tests/gateway/relay/test_relay_follow_up.py` | test | 117 | 4K | A2 outbound capability action: the token-less ``follow_up`` op. Proves the gateway can act on a shared-identity capability (e.g. a Discord interaction |
| `tests/gateway/relay/test_relay_interrupt.py` | test | 69 | 2K | Relay /stop interrupt routing (relay Phase 1, Task 1.4). Proves a connector-delivered mid-turn interrupt reaches the existing per-session interrupt me |
| `tests/gateway/relay/test_relay_registration.py` | test | 66 | 3K | RelayAdapter registration via the platform registry. The relay platform is registered when a connector relay URL is configured (``GATEWAY_RELAY_URL``  |
| `tests/gateway/relay/test_relay_roundtrip.py` | test | 122 | 4K | End-to-end relay round-trip against the in-memory stub connector. Proves the gateway side of the relay works with no real connector: - connect() regis |
| `tests/gateway/relay/test_relay_roundtrip_telegram.py` | test | 167 | 7K | End-to-end relay round-trip for Telegram against the in-memory stub. Companion to ``test_relay_roundtrip.py`` (Discord). Proves the relay generalizes  |
| `tests/gateway/relay/test_relay_sheds_crypto.py` | test | 141 | 7K | Invariant: the relay path sheds platform crypto — it re-validates nothing. Under the A2 trust model (see docs/relay-connector-contract.md §6), the *co |
| `tests/gateway/relay/test_self_provision.py` | test | 166 | 6K | Unit tests for managed-boot relay self-provisioning. Covers gateway.relay.self_provision_if_managed() + the relay_endpoint() / relay_route_keys() conf |
| `tests/gateway/relay/test_ws_transport.py` | test | 179 | 6K | WebSocketRelayTransport against a real in-process WebSocket server. Exercises the production transport over an actual ``websockets`` server (no mock s |
| `tests/gateway/restart_test_helpers.py` | test | 145 | 5K | symbols: class RestartTestAdapter, def make_restart_source, def make_restart_runner |
| `tests/gateway/test_35809_auto_reset_clean_context.py` | test | 196 | 8K | Regression tests for #35809 — compression-exhaustion auto-reset loop. After compression is exhausted the gateway auto-resets the session so the next m |
| `tests/gateway/test_42039_duplicate_user_message.py` | test | 241 | 8K | Tests for #42039 — user messages stored twice in state.db. When the agent has its own SessionDB reference (``_session_db is not None``), ``_flush_mess |
| `tests/gateway/test_7100_transient_failure_transcript.py` | test | 136 | 5K | Tests for #7100 — transient failures (429/timeout) must not drop the user message from the transcript. The #1630 fix introduced a blanket skip of tran |
| `tests/gateway/test_active_session_text_merge.py` | test | 378 | 13K | Regression tests for active-session TEXT follow-up queueing. When the agent is actively running, rapid text follow-ups should survive as one next-turn |
| `tests/gateway/test_agent_cache.py` | test | 1708 | 69K | Integration tests for gateway AIAgent caching. Verifies that the agent cache correctly: - Reuses agents across messages (same config → same instance)  |
| `tests/gateway/test_allowed_channels_widening.py` | test | 367 | 14K | Tests for the allowed_{channels,chats,rooms} whitelist extension added alongside PR #7401 (Slack). Covers: Telegram, Matrix, Mattermost, DingTalk. For |
| `tests/gateway/test_allowlist_startup_check.py` | test | 46 | 2K | Tests for the startup allowlist warning check in gateway/run.py. |
| `tests/gateway/test_api_server.py` | test | 3512 | 150K | Tests for the OpenAI-compatible API server gateway adapter. Tests cover: - Chat Completions endpoint (request parsing, response format) - Responses AP |
| `tests/gateway/test_api_server_bind_guard.py` | test | 133 | 5K | Tests for the API server bind-address startup guard. Validates that is_network_accessible() correctly classifies addresses and that connect() refuses  |
| `tests/gateway/test_api_server_jobs.py` | test | 787 | 32K | Tests for the Cron Jobs API endpoints on the API server adapter. Covers: - CRUD operations for cron jobs (list, create, get, update, delete) - Pause / |
| `tests/gateway/test_api_server_multimodal.py` | test | 308 | 12K | End-to-end tests for inline image inputs on /v1/chat/completions and /v1/responses. Covers the multimodal normalization path added to the API server.  |
| `tests/gateway/test_api_server_normalize.py` | test | 104 | 4K | Tests for _normalize_chat_content in the API server adapter. |
| `tests/gateway/test_api_server_runs.py` | test | 529 | 21K | Tests for /v1/runs endpoints: start, status, events, and stop. Covers: - POST /v1/runs — start a run (202) - GET /v1/runs/{run_id} — poll run status - |
| `tests/gateway/test_api_server_toolset.py` | test | 126 | 5K | Tests for chiper-api-server toolset and API server tool availability. |
| `tests/gateway/test_approve_deny_commands.py` | test | 649 | 23K | Tests for /approve and /deny gateway commands. Verifies that dangerous command approvals use the blocking gateway approval mechanism — the agent threa |
| `tests/gateway/test_auth_fallback.py` | test | 115 | 4K | Test that AuthError triggers fallback provider resolution (#7230). |
| `tests/gateway/test_auto_continue.py` | test | 197 | 8K | Tests for the auto-continue feature (#4493 / #45232). When the gateway restarts mid-agent-work, the session transcript can end on a tool result that t |
| `tests/gateway/test_auto_voice_reply_format.py` | test | 100 | 3K | Tests for gateway auto-TTS voice reply audio format selection. |
| `tests/gateway/test_background_command.py` | test | 522 | 20K | Tests for /background gateway slash command. Tests the _handle_background_command handler (run a prompt in a separate background session) across gatew |
| `tests/gateway/test_background_process_notifications.py` | test | 558 | 19K | Tests for configurable background process notification modes. The gateway process watcher pushes status updates to users' chats when background termin |
| `tests/gateway/test_base_topic_sessions.py` | test | 355 | 12K | Tests for BasePlatformAdapter topic-aware session handling. |
| `tests/gateway/test_bluebubbles.py` | test | 832 | 30K | Tests for the BlueBubbles iMessage gateway adapter. |
| `tests/gateway/test_bundles_command.py` | test | 115 | 4K | Tests for the ``/bundles`` gateway slash command handler. Verifies that: - ``_handle_bundles_command`` returns useful text when no bundles are install |
| `tests/gateway/test_busy_session_ack.py` | test | 671 | 25K | Tests for busy-session acknowledgment when user sends messages during active agent runs. Verifies that users get an immediate status response instead  |
| `tests/gateway/test_busy_session_auth_bypass.py` | test | 220 | 8K | Tests for #17775: unauthorized users must be blocked in the busy-session path. When an active session exists for a shared thread (thread_sessions_per_ |
| `tests/gateway/test_cancel_background_drain.py` | test | 148 | 5K | Regression test: cancel_background_tasks must drain late-arrival tasks. During gateway shutdown, a message arriving while cancel_background_tasks is m |
| `tests/gateway/test_channel_directory.py` | test | 578 | 24K | Tests for gateway/channel_directory.py — channel resolution and display. |
| `tests/gateway/test_clean_shutdown_marker.py` | test | 225 | 9K | Tests for the clean shutdown marker that prevents unwanted session auto-resets. When the gateway shuts down gracefully (chiper update, gateway restart |
| `tests/gateway/test_command_bypass_active_session.py` | test | 495 | 18K | Regression tests: slash commands must bypass the base adapter's active-session guard. When an agent is running, the base adapter's Level 1 guard in ha |
| `tests/gateway/test_complete_path_at_filter.py` | test | 279 | 10K | Regression tests for the TUI gateway's `complete.path` handler. Reported during the TUI v2 blitz retest: - typing `@folder:` (and `@folder` with no co |
| `tests/gateway/test_compress_command.py` | test | 249 | 10K | Tests for gateway /compress user-facing messaging. |
| `tests/gateway/test_compress_focus.py` | test | 114 | 4K | Tests for gateway /compress <focus> — focus topic on the gateway side. |
| `tests/gateway/test_compress_plugin_engine.py` | test | 173 | 6K | Regression test: /compress works with context engine plugins. Reported by @selfhostedsoul (Discord, Apr 2026) with the LCM plugin installed: Compressi |
| `tests/gateway/test_compression_concurrent_sessions.py` | test | 229 | 9K | Behavioral tests for concurrent compression across distinct and shared sessions. Complements ``test_compression_concurrent_fork.py`` (which tests the  |
| `tests/gateway/test_compression_failure_session_sync.py` | test | 160 | 5K | symbols: class _SessionStore, class _CompressionThenFailureAgent, class _StreamConsumer, class _Adapter |
| `tests/gateway/test_compression_session_id_persistence.py` | test | 244 | 11K | Regression tests for #29335 — gateway must persist ``session_entry.session_id`` after the agent's compression path mutates it. When ``_compress_contex |
| `tests/gateway/test_config.py` | test | 998 | 36K | Tests for gateway configuration management. |
| `tests/gateway/test_config_cwd_bridge.py` | test | 251 | 11K | Tests for the config.yaml → env var bridge logic in gateway/run.py. Specifically tests that top-level `cwd:` and `backend:` in config.yaml are correct |
| `tests/gateway/test_config_driven_access_policy.py` | test | 408 | 17K | Tests for config-driven platform access policies at the gateway layer. Background (#34515): WeCom, Weixin, Yuanbao, QQBot, and WhatsApp expose a docum |
| `tests/gateway/test_config_env_bridge_authority.py` | test | 176 | 6K | Regression tests for the config.yaml → env var bridge in gateway/run.py. Guards against the 60-vs-500 bug where a stale `.env CHIPER_MAX_ITERATIONS=60 |
| `tests/gateway/test_debug_command.py` | test | 60 | 2K | Tests for the gateway /debug command. |
| `tests/gateway/test_delivery.py` | test | 283 | 11K | Tests for the delivery routing module. |
| `tests/gateway/test_delivery_silence_filter.py` | test | 202 | 7K | Tests for the outbound silence-narration filter (anti-loop control). See the gateway delivery path: hallucinated "silence" tokens like ``*(silent)*``  |
| `tests/gateway/test_destructive_slash_confirm.py` | test | 261 | 9K | Tests for the gateway's destructive-slash-confirm wrapper. When ``approvals.destructive_slash_confirm`` is True (default), /new, /reset, and /undo rou |
| `tests/gateway/test_dingtalk.py` | test | 1171 | 46K | Tests for DingTalk platform adapter. |
| `tests/gateway/test_discord_allowed_channels.py` | test | 104 | 4K | Regression guard for #14920: wildcard "*" in Discord channel config lists. Setting ``allowed_channels: "*"``, ``free_response_channels: "*"``, or ``ig |
| `tests/gateway/test_discord_allowed_mentions.py` | test | 155 | 6K | Tests for the Discord ``allowed_mentions`` safe-default helper. Ensures the bot defaults to blocking ``@everyone`` / ``@here`` / role pings so an LLM  |
| `tests/gateway/test_discord_attachment_download.py` | test | 449 | 17K | Tests for Discord attachment downloads via the authenticated bot session. Covers the three download paths (image / audio / document) in ``DiscordAdapt |
| `tests/gateway/test_discord_bot_auth_bypass.py` | test | 231 | 8K | Regression guard for #4466: DISCORD_ALLOW_BOTS works without DISCORD_ALLOWED_USERS. The bug had two sequential gates both rejecting bot messages: Gate |
| `tests/gateway/test_discord_bot_filter.py` | test | 116 | 4K | Tests for Discord bot message filtering (DISCORD_ALLOW_BOTS). |
| `tests/gateway/test_discord_channel_controls.py` | test | 344 | 13K | Tests for Discord ignored_channels and no_thread_channels config. |
| `tests/gateway/test_discord_channel_prompts.py` | test | 258 | 9K | Tests for Discord channel_prompts resolution and injection. |
| `tests/gateway/test_discord_channel_skills.py` | test | 63 | 2K | Tests for Discord channel_skill_bindings auto-skill resolution. |
| `tests/gateway/test_discord_clarify_buttons.py` | test | 406 | 14K | Tests for Discord clarify button rendering and resolution. Mirrors test_telegram_clarify_buttons.py for the Discord ``send_clarify`` override and the  |
| `tests/gateway/test_discord_component_auth.py` | test | 306 | 12K | Security regression tests: Discord component views honor allowlists. The interactive component views (ExecApprovalView, SlashConfirmView, UpdatePrompt |
| `tests/gateway/test_discord_connect.py` | test | 991 | 34K | symbols: class _FakeAllowedMentions, def _ensure_discord_mock, def _speed_up_command_sync_mutation_pacing, class FakeTree |
| `tests/gateway/test_discord_document_handling.py` | test | 531 | 20K | Tests for Discord incoming document/file attachment handling. Covers the document branch in DiscordAdapter._handle_message() — the `else` clause of th |
| `tests/gateway/test_discord_free_response.py` | test | 929 | 36K | Tests for Discord free-response defaults and mention gating. |
| `tests/gateway/test_discord_imports.py` | test | 26 | 1K | Import-safety tests for the Discord gateway adapter. |
| `tests/gateway/test_discord_lazy_install_views.py` | test | 79 | 3K | Regression: Discord UI view classes must be defined after lazy-install. When discord.py is NOT installed at module load time, the ``if DISCORD_AVAILAB |
| `tests/gateway/test_discord_media_metadata.py` | test | 9 | 346B | symbols: def test_discord_media_methods_accept_metadata_kwarg |
| `tests/gateway/test_discord_model_picker.py` | test | 170 | 5K | Regression tests for the Discord /model picker. Uses the shared discord mock from tests/gateway/conftest.py (installed at collection time via _ensure_ |
| `tests/gateway/test_discord_opus.py` | test | 67 | 3K | Tests for Discord Opus codec loading — must use ctypes.util.find_library. |
| `tests/gateway/test_discord_race_polish.py` | test | 79 | 3K | Discord adapter race polish: concurrent join_voice_channel must not double-invoke channel.connect() on the same guild. |
| `tests/gateway/test_discord_reactions.py` | test | 248 | 8K | Tests for Discord message reactions tied to processing lifecycle hooks. |
| `tests/gateway/test_discord_reply_mode.py` | test | 462 | 18K | Tests for Discord reply_to_mode functionality. Covers the threading behavior control for multi-chunk replies: - "off": Never reply-reference to origin |
| `tests/gateway/test_discord_roles_dm_scope.py` | test | 354 | 11K | Regression guard: DISCORD_ALLOWED_ROLES must be guild-scoped, not global. Prior to this fix, ``_is_allowed_user`` iterated ``self._client.guilds`` and |
| `tests/gateway/test_discord_send.py` | test | 447 | 16K | symbols: def _ensure_discord_mock, async def test_send_retries_without_reference_when_reply_target_is_system_message, async def test_send_retries_with |
| `tests/gateway/test_discord_slash_auth.py` | test | 741 | 28K | Security regression tests: slash commands honor on_message authorization gates. Slash invocations (``_run_simple_slash``, ``_handle_thread_create_slas |
| `tests/gateway/test_discord_slash_commands.py` | test | 1049 | 37K | Tests for native Discord slash command fast-paths (thread creation & auto-thread). |
| `tests/gateway/test_discord_system_messages.py` | test | 99 | 4K | Tests for Discord system message filtering (thread renames, pins, etc.). |
| `tests/gateway/test_discord_thread_persistence.py` | test | 98 | 4K | Tests for Discord thread participation persistence. Verifies that _threads (ThreadParticipationTracker) survives adapter restarts by being persisted t |
| `tests/gateway/test_discord_voice_mixer.py` | test | 264 | 10K | Tests for the Discord continuous voice mixer (ambient + ducked speech) and the verbal-ack-before-tool-calls hook. The mixer (plugins/platforms/discord |
| `tests/gateway/test_display_config.py` | test | 512 | 21K | Tests for gateway.display_config — per-platform display/verbosity resolver. |
| `tests/gateway/test_dm_topics.py` | test | 904 | 28K | Tests for Telegram DM Private Chat Topics (Bot API 9.4). Covers: - _setup_dm_topics: loading persisted thread_ids from config - _setup_dm_topics: crea |
| `tests/gateway/test_document_cache.py` | test | 229 | 8K | Tests for document cache utilities in gateway/platforms/base.py. Covers: get_document_cache_dir, cache_document_from_bytes, cleanup_document_cache, SU |
| `tests/gateway/test_document_context_note.py` | test | 57 | 2K | Tests for the document context note prepended to user turns with attachments. A user who attaches a PDF / DOCX in chat used to see the agent treat it  |
| `tests/gateway/test_duplicate_reply_suppression.py` | test | 522 | 21K | Tests for duplicate reply suppression across the gateway stack. Covers four fix paths: 1. base.py: stale response suppressed when interrupt_event is s |
| `tests/gateway/test_email.py` | test | 1387 | 50K | Tests for the Email gateway platform adapter. Covers: 1. Platform enum exists with correct value 2. Config loading from env vars via _apply_env_overri |
| `tests/gateway/test_empty_model_recovery.py` | test | 147 | 6K | Regression tests for #35314 — empty model on the post-interrupt recovery turn. After a ``stream_interrupt_abort`` during an active gateway session, th |
| `tests/gateway/test_ephemeral_reply.py` | test | 367 | 12K | Tests for EphemeralReply — system-notice auto-delete in gateway adapters. Slash-command handlers in ``gateway/run.py`` can return an ``EphemeralReply` |
| `tests/gateway/test_extract_local_files.py` | test | 401 | 15K | Tests for extract_local_files() — auto-detection of bare local file paths in model response text for native media delivery. Covers: path matching, cod |
| `tests/gateway/test_fallback_eviction.py` | test | 42 | 2K | Tests for fallback-eviction gating on failed runs (#7130). When a run fails, the gateway must NOT evict the cached agent — doing so forces MCP reinit  |
| `tests/gateway/test_fast_command.py` | test | 195 | 6K | Tests for gateway /fast support and Priority Processing routing. |
| `tests/gateway/test_feishu.py` | test | 4946 | 191K | Tests for the Feishu gateway integration. |
| `tests/gateway/test_feishu_approval_buttons.py` | test | 874 | 32K | Tests for Feishu interactive card approval buttons. |
| `tests/gateway/test_feishu_bot_admission.py` | test | 773 | 24K | Adapter-layer tests for Feishu bot-sender admission (``FeishuAdapter._admit``). |
| `tests/gateway/test_feishu_bot_auth_bypass.py` | test | 113 | 3K | Regression guard for Feishu bot-sender authorization bypass. Mirrors tests/gateway/test_discord_bot_auth_bypass.py for Platform.FEISHU. Without the by |
| `tests/gateway/test_feishu_comment.py` | test | 260 | 11K | Tests for feishu_comment — event filtering, access control integration, wiki reverse lookup. |
| `tests/gateway/test_feishu_comment_rules.py` | test | 320 | 11K | Tests for feishu_comment_rules — 3-tier access control rule engine. |
| `tests/gateway/test_feishu_meeting_invite.py` | test | 255 | 9K | Tests for Feishu vc.bot.meeting_invited_v1 event handling. |
| `tests/gateway/test_feishu_onboard.py` | test | 457 | 18K | Tests for gateway.platforms.feishu — Feishu scan-to-create registration. |
| `tests/gateway/test_fresh_reset_skill_injection.py` | test | 200 | 8K | Regression tests for topic/channel skill auto-injection after /new or /reset. Covers the fix for issue #6508. Before the fix: 1. User sends ``/new`` — |
| `tests/gateway/test_gateway_command_help.py` | test | 88 | 3K | Gateway command help rendering tests. |
| `tests/gateway/test_gateway_inactivity_timeout.py` | test | 313 | 11K | Tests for staged inactivity timeout in gateway agent runs. Tests cover: - Warning fires once when inactivity reaches gateway_timeout_warning threshold |
| `tests/gateway/test_gateway_shutdown.py` | test | 447 | 17K | symbols: async def test_cancel_background_tasks_cancels_inflight_message_processing, def test_cleanup_agent_resources_reaps_stale_aux_clients, async d |
| `tests/gateway/test_gateway_silence_tokens.py` | test | 165 | 5K | Gateway intentional-silence token behavior. |
| `tests/gateway/test_goal_max_turns_config.py` | test | 62 | 2K | symbols: class _FakeSessionEntry, class _FakeSessionStore, async def test_gateway_goal_uses_goals_max_turns_from_full_config |
| `tests/gateway/test_goal_status_notice.py` | test | 147 | 5K | symbols: class FakeAdapter, def _goal_continuation_event, async def test_goal_status_notice_uses_adapter_send_with_thread_metadata, async def test_goa |
| `tests/gateway/test_goal_verdict_send.py` | test | 221 | 7K | Tests for gateway /goal verdict-message delivery. The judge verdict message ("✓ Goal achieved", "⏸ budget exhausted", etc.) must reach the user after  |
| `tests/gateway/test_google_chat.py` | test | 2952 | 125K | Tests for Google Chat platform adapter. Covers: platform registration, env config loading, adapter init, connect validation, Pub/Sub callback routing  |
| `tests/gateway/test_home_target_env_var.py` | test | 42 | 2K | Regression tests for /sethome env-var resolution. The `/sethome` command writes to a platform's home-target env var. Two platforms don't follow the `{ |
| `tests/gateway/test_homeassistant.py` | test | 589 | 22K | Tests for the Home Assistant gateway adapter. Tests real logic: state change formatting, event filtering pipeline, cooldown behavior, config integrati |
| `tests/gateway/test_hooks.py` | test | 316 | 10K | Tests for gateway/hooks.py — event hook system. |
| `tests/gateway/test_insights_unicode_flags.py` | test | 54 | 2K | Tests for Unicode dash normalization in /insights command flag parsing. Telegram on iOS auto-converts -- to em/en dashes. The /insights handler normal |
| `tests/gateway/test_internal_event_bypass_pairing.py` | test | 401 | 13K | Tests that internal synthetic events (e.g. background process completion) bypass user authorization and do not trigger DM pairing. Regression test for |
| `tests/gateway/test_interrupt_key_match.py` | test | 151 | 6K | Tests verifying interrupt key consistency between adapter and gateway. Regression test for a bug where monitor_for_interrupt() in _run_agent used sour |
| `tests/gateway/test_irc_adapter.py` | test | 721 | 26K | Tests for the IRC platform adapter plugin. |
| `tests/gateway/test_kanban_notifier.py` | test | 235 | 8K | symbols: class RecordingAdapter, class DisconnectedAdapters, async def _run_one_notifier_tick, def _make_runner |
| `tests/gateway/test_kanban_notifier_watcher_dispatch_gate.py` | test | 74 | 3K | Tests for the dispatch_in_gateway gate on _kanban_notifier_watcher. - Non-dispatch gateways (dispatch_in_gateway=false) exit before opening any DB. -  |
| `tests/gateway/test_kanban_watchers_mixin.py` | test | 45 | 2K | Tests for the extracted GatewayKanbanWatchersMixin (god-file Phase 3). The kanban watcher loops were lifted out of gateway/run.py into a mixin that Ga |
| `tests/gateway/test_keep_typing_timeout.py` | test | 236 | 9K | Tests for BasePlatformAdapter._keep_typing timeout-per-tick behavior. When the gateway is waiting on a long upstream provider response (e.g. Anthropic |
| `tests/gateway/test_line_plugin.py` | test | 676 | 26K | Tests for the LINE platform adapter plugin. Covers the seven synthesis areas from the PR review: 1. webhook signature verification (HMAC-SHA256, base6 |
| `tests/gateway/test_load_transcript_db_only.py` | test | 30 | 1K | Verify load_transcript returns SQLite messages without any JSONL file. |
| `tests/gateway/test_loop_exception_handler.py` | test | 210 | 7K | Tests for the gateway loop-level transient-network-error safety net. Issues #31066 / #31110: unhandled ``telegram.error.TimedOut`` (or peer ``NetworkE |
| `tests/gateway/test_matrix.py` | test | 4361 | 167K | Tests for Matrix platform adapter (mautrix-python backend). |
| `tests/gateway/test_matrix_approval_reaction_fail_closed.py` | test | 155 | 6K | Tests for Matrix adapter fail-closed approval reaction auth. When MATRIX_ALLOWED_USERS is not configured, _on_reaction must deny approval reactions by |
| `tests/gateway/test_matrix_exec_approval.py` | test | 60 | 3K | symbols: class TestMatrixExecApprovalReactions |
| `tests/gateway/test_matrix_mention.py` | test | 812 | 29K | Tests for Matrix require-mention gating and auto-thread features. |
| `tests/gateway/test_matrix_project_context_isolation.py` | test | 510 | 19K | Matrix Project A / Project B context-isolation regressions. |
| `tests/gateway/test_matrix_voice.py` | test | 333 | 12K | Tests for Matrix voice message support (MSC3245). Updated for the mautrix-python SDK (no more matrix-nio / nio imports). |
| `tests/gateway/test_mattermost.py` | test | 1036 | 40K | Tests for Mattermost platform adapter. |
| `tests/gateway/test_max_concurrent_sessions.py` | test | 208 | 7K | Tests for the gateway max_concurrent_sessions active-session cap. |
| `tests/gateway/test_max_tokens_propagation.py` | test | 178 | 5K | Regression tests for max_tokens propagation from config.yaml to AIAgent. Covers #20741: `model.max_tokens` was silently dropped before reaching the ga |
| `tests/gateway/test_mcp_reload_refreshes_cached_agents.py` | test | 176 | 7K | Regression test for /reload-mcp refreshing cached agent tool lists. Before this fix, the gateway's _execute_mcp_reload reconnected MCP servers and upd |
| `tests/gateway/test_media_download_retry.py` | test | 981 | 39K | Tests for media download retry logic added in PR #2982. Covers: - gateway/platforms/base.py: cache_image_from_url - gateway/platforms/slack.py: SlackA |
| `tests/gateway/test_media_extraction.py` | test | 474 | 19K | Tests for MEDIA tag extraction from tool results. Verifies that MEDIA tags (e.g., from TTS tool) are only extracted from messages in the CURRENT turn, |
| `tests/gateway/test_media_metadata_contract.py` | test | 80 | 3K | Contract: media-send overrides must accept the ``metadata`` kwarg. ``BasePlatformAdapter.send_multiple_images`` passes ``metadata=metadata`` to ``send |
| `tests/gateway/test_memory_monitor.py` | test | 122 | 5K | Tests for gateway.memory_monitor — periodic process memory logging. Ported from cline/cline#10343. The module logs a structured ``[MEMORY] rss=...MB . |
| `tests/gateway/test_message_deduplicator.py` | test | 101 | 4K | Tests for MessageDeduplicator TTL enforcement (#10306). Previously, is_duplicate() returned True for any previously seen ID without checking its age — |
| `tests/gateway/test_message_timestamps.py` | test | 137 | 4K | symbols: def _epoch, def test_render_user_content_adds_single_context_timestamp, def test_render_user_content_deduplicates_existing_timestamp_and_pres |
| `tests/gateway/test_mirror.py` | test | 270 | 10K | Tests for gateway/mirror.py — session mirroring. |
| `tests/gateway/test_model_command_custom_providers.py` | test | 63 | 2K | Regression tests for gateway /model support of config.yaml custom_providers. |
| `tests/gateway/test_model_command_expensive_confirm.py` | test | 186 | 6K | Gateway typed ``/model <name>`` must route through the expensive-model confirmation gate. The pickers (Telegram/Discord inline keyboards, TUI, dashboa |
| `tests/gateway/test_model_command_flat_string_config.py` | test | 158 | 6K | Regression tests for gateway /model --global persistence when config.yaml has a flat-string ``model:`` value instead of a nested dict. Before fix: ``c |
| `tests/gateway/test_model_switch_persistence.py` | test | 244 | 8K | Tests that gateway /model switch persists across messages. The gateway /model command stores session overrides in ``_session_model_overrides``. These  |
| `tests/gateway/test_msgraph_webhook.py` | test | 502 | 18K | Tests for the Microsoft Graph webhook adapter. |
| `tests/gateway/test_native_image_buffer_isolation.py` | test | 79 | 2K | symbols: def _make_runner, def _source, def _image_event, async def test_native_image_buffer_isolated_per_session |
| `tests/gateway/test_notice_delivery.py` | test | 67 | 2K | symbols: def _make_source, def _make_runner, async def test_deliver_platform_notice_uses_private_delivery_when_configured, async def test_deliver_plat |
| `tests/gateway/test_notice_rendering.py` | test | 174 | 7K | Unit tests for messaging-gateway credit-notice rendering. Covers render_notice_line — the pure helper that turns an AgentNotice into the single plaint |
| `tests/gateway/test_ntfy_plugin.py` | test | 1021 | 38K | Tests for the ntfy platform-plugin adapter. Loaded via the ``_plugin_adapter_loader`` helper so this lives under ``plugin_adapter_ntfy`` in ``sys.modu |
| `tests/gateway/test_pairing.py` | test | 653 | 27K | Tests for gateway/pairing.py — DM pairing security system. |
| `tests/gateway/test_pending_drain_no_recursion.py` | test | 351 | 13K | Regression test for #17758 — chained pending-message drains must not grow the call stack. Before the fix, ``_process_message_background`` finished a t |
| `tests/gateway/test_pending_drain_race.py` | test | 212 | 7K | Regression tests: pending-drain + finally-cleanup races must not spawn duplicate agents OR silently drop messages that arrived during cleanup. Two rel |
| `tests/gateway/test_pending_event_none.py` | test | 72 | 3K | Tests for pending follow-up extraction in recursive _run_agent calls. When pending_event is None (Path B: pending comes from interrupt_message), acces |
| `tests/gateway/test_per_platform_streaming_defaults.py` | test | 65 | 3K | Per-platform streaming defaults + dashboard exposure. Streaming is smooth on Telegram (native sendMessageDraft) but flickers on edit-only platforms li |
| `tests/gateway/test_pii_redaction.py` | test | 147 | 5K | Tests for PII redaction in gateway session context prompts. |
| `tests/gateway/test_planned_stop_watcher.py` | test | 393 | 14K | Tests for the planned-stop marker watcher thread (gateway/run.py). The watcher is the Windows-fallback path for the v0.13.0 session-resume feature — o |
| `tests/gateway/test_platform_base.py` | test | 1487 | 63K | Tests for gateway/platforms/base.py — MessageEvent, media extraction, message truncation. |
| `tests/gateway/test_platform_connected_checkers.py` | test | 107 | 4K | Verify that every gateway platform — built-in and plugin — has a connection checker so ``GatewayConfig.get_connected_platforms()`` doesn't silently dr |
| `tests/gateway/test_platform_http_client_limits.py` | test | 113 | 5K | Tests for the shared httpx.Limits helper that all long-lived platform adapters use to tighten their keep-alive pool. Context: #18451 — on macOS behind |
| `tests/gateway/test_platform_reconnect.py` | test | 768 | 29K | Tests for the gateway platform reconnection watcher. |
| `tests/gateway/test_platform_reconnect_fd_leak.py` | test | 350 | 15K | Regression tests for the gateway platform fd-leak fix (#37011). Without an explicit ``disconnect()`` on adapters that fail to connect in the reconnect |
| `tests/gateway/test_platform_registry.py` | test | 985 | 35K | Tests for the platform adapter registry and dynamic Platform enum. |
| `tests/gateway/test_plugin_platform_interface.py` | test | 230 | 8K | Interface compliance tests for all plugin-based gateway platforms. Discovers platforms dynamically under ``plugins/platforms/`` — no manual enumeratio |
| `tests/gateway/test_post_delivery_callback_chaining.py` | test | 113 | 4K | Tests for ``BasePlatformAdapter.register_post_delivery_callback`` chaining. When two features want to run after the final response lands on the same s |
| `tests/gateway/test_pre_gateway_dispatch.py` | test | 179 | 6K | Tests for the pre_gateway_dispatch plugin hook. The hook allows plugins to intercept incoming messages before auth and agent dispatch. It runs in _han |
| `tests/gateway/test_proxy_mode.py` | test | 516 | 19K | Tests for gateway proxy mode — forwarding messages to a remote API server. |
| `tests/gateway/test_qqbot.py` | test | 2222 | 82K | Tests for the QQ Bot platform adapter. |
| `tests/gateway/test_queue_consumption.py` | test | 454 | 17K | Tests for /queue message consumption after normal agent completion. Verifies that messages queued via /queue (which store in adapter._pending_messages |
| `tests/gateway/test_reasoning_command.py` | test | 450 | 17K | Tests for gateway /reasoning command and hot reload behavior. |
| `tests/gateway/test_relay_capability_surface.py` | test | 99 | 4K | Phase 0 regression harness for the relay/connector work. Locks the *behavioral contract* that the future ``RelayAdapter`` must reproduce: the gateway' |
| `tests/gateway/test_reload_skills_command.py` | test | 200 | 7K | Tests for the ``/reload-skills`` gateway slash command handler. Verifies: * dispatcher routes ``/reload-skills`` to ``_handle_reload_skills_command``  |
| `tests/gateway/test_reload_skills_discord_resync.py` | test | 244 | 9K | Tests for `/reload-skills` resyncing the Discord ``/skill`` autocomplete. Before this change, ``_register_skill_group`` captured the skill catalog in  |
| `tests/gateway/test_replay_entry_fields.py` | test | 253 | 9K | Tests for ``gateway.run._build_replay_entry``. The gateway rebuilds ``agent_history`` from the persisted transcript on every turn (unlike the CLI, whi |
| `tests/gateway/test_reply_to_injection.py` | test | 159 | 5K | Tests for reply-to pointer injection in _prepare_inbound_message_text. The `[Replying to: "..."]` prefix is a *disambiguation pointer*, not deduplicat |
| `tests/gateway/test_response_filters.py` | test | 20 | 812B | symbols: def test_exact_silence_tokens_are_intentional_silence, def test_blank_and_prose_mentions_are_not_silence, def test_failed_agent_result_never_ |
| `tests/gateway/test_restart_drain.py` | test | 430 | 16K | symbols: async def test_restart_command_while_busy_requests_drain_without_interrupt, async def test_drain_queue_mode_queues_follow_up_without_interrup |
| `tests/gateway/test_restart_notification.py` | test | 690 | 23K | Tests for /restart notification — the gateway notifies the requester on comeback. |
| `tests/gateway/test_restart_redelivery_dedup.py` | test | 246 | 9K | Tests for /restart idempotency guard against Telegram update re-delivery. When PTB's graceful-shutdown ACK call (the final `get_updates` on exit) fail |
| `tests/gateway/test_restart_resume_pending.py` | test | 1701 | 64K | Tests for the resume_pending session continuity path. Covers the behaviour introduced to fix the ``Gateway shutting down ... task will be interrupted` |
| `tests/gateway/test_resume_command.py` | test | 424 | 17K | Tests for /resume gateway slash command. Tests the _handle_resume_command handler (switch to a previously-named session) across gateway messenger plat |
| `tests/gateway/test_retry_replacement.py` | test | 100 | 4K | Regression tests for /retry replacement semantics. |
| `tests/gateway/test_retry_response.py` | test | 60 | 2K | Regression test: /retry must return the agent response, not None. Before the fix in PR #441, _handle_retry_command() called _handle_message(retry_even |
| `tests/gateway/test_run_cleanup_progress.py` | test | 367 | 13K | Tests for opt-in cleanup of temporary progress bubbles. When ``display.platforms.<plat>.cleanup_progress: true`` is set for a platform whose adapter s |
| `tests/gateway/test_run_progress_interrupt.py` | test | 214 | 8K | Tests for interrupt-aware tool-progress suppression in gateway. When a user sends `stop` while the agent is executing a batch of parallel tool calls,  |
| `tests/gateway/test_run_progress_topics.py` | test | 1567 | 56K | Tests for topic-aware gateway progress updates. |
| `tests/gateway/test_run_tool_media_re.py` | test | 147 | 7K | Tests for _TOOL_MEDIA_RE regex patterns in gateway/run.py. Issue #34632: The _TOOL_MEDIA_RE patterns in GatewayRunner used (?://~\/) to anchor paths,  |
| `tests/gateway/test_runner_fatal_adapter.py` | test | 100 | 3K | symbols: class _FatalAdapter, class _RuntimeRetryableAdapter, async def test_runner_requests_clean_exit_for_nonretryable_startup_conflict, async def t |
| `tests/gateway/test_runner_startup_failures.py` | test | 478 | 18K | symbols: class _RetryableFailureAdapter, class _DisabledAdapter, class _SuccessfulAdapter, async def test_runner_stays_alive_for_retryable_startup_err |
| `tests/gateway/test_running_agent_session_toggles.py` | test | 190 | 7K | Regression tests: /yolo and /verbose dispatch mid-agent-run. When an agent is running, the gateway's running-agent guard rejects most slash commands w |
| `tests/gateway/test_runtime_config_env_expansion.py` | test | 120 | 4K | Regression tests for gateway runtime config env-var expansion. |
| `tests/gateway/test_runtime_env_reload_config_authority.py` | test | 53 | 2K | Regression tests for gateway per-turn env reload preserving config authority. Issue #19158: startup bridges config.yaml agent.max_turns into CHIPER_MA |
| `tests/gateway/test_runtime_footer.py` | test | 262 | 8K | Unit tests for gateway.runtime_footer — the opt-in runtime-metadata footer appended to final gateway replies. |
| `tests/gateway/test_safe_adapter_disconnect.py` | test | 79 | 3K | Regression tests: failed-connect path must call adapter.disconnect(). When adapter.connect() returns False or raises, the adapter may have allocated r |
| `tests/gateway/test_send_image_file.py` | test | 437 | 16K | Tests for send_image_file() on Telegram, Discord, and Slack platforms, and MEDIA: .png extraction/routing in the base platform adapter. Covers: local  |
| `tests/gateway/test_send_multiple_images.py` | test | 462 | 17K | Tests for ``send_multiple_images`` native batching across platforms. Covers: - Base default loop (per-image fallback for platforms without native batc |
| `tests/gateway/test_send_retry.py` | test | 284 | 12K | Tests for BasePlatformAdapter._send_with_retry and _is_retryable_error. Verifies that: - Transient network errors trigger retry with backoff - Permane |
| `tests/gateway/test_send_voice_reply_notify.py` | test | 116 | 4K | Regression test for issue #27970 Bug 2. The auto Telegram voice reply (``GatewayRunner._send_voice_reply``) is the final response of a turn. It must m |
| `tests/gateway/test_session.py` | test | 1311 | 49K | Tests for gateway session management. |
| `tests/gateway/test_session_api.py` | test | 440 | 18K | Focused tests for API server session-control endpoints. |
| `tests/gateway/test_session_boundary_hooks.py` | test | 255 | 9K | Tests that on_session_finalize and on_session_reset plugin hooks fire in the gateway. |
| `tests/gateway/test_session_boundary_security_state.py` | test | 313 | 12K | Regression tests for approval-state cleanup on session boundaries. |
| `tests/gateway/test_session_dm_thread_seeding.py` | test | 196 | 8K | Tests for DM thread session isolation. DM thread sessions must start empty — no parent transcript seeding. Thread context is handled by platform adapt |
| `tests/gateway/test_session_env.py` | test | 335 | 12K | symbols: def _reset_contextvars, def test_set_session_env_sets_contextvars, def test_clear_session_env_restores_previous_state, def test_get_session_e |
| `tests/gateway/test_session_hygiene.py` | test | 854 | 33K | Tests for gateway session hygiene — auto-compression of large sessions. Verifies that the gateway detects pathologically large transcripts and trigger |
| `tests/gateway/test_session_info.py` | test | 109 | 5K | Tests for GatewayRunner._format_session_info — session config surfacing. |
| `tests/gateway/test_session_list_allowed_sources.py` | test | 104 | 4K | Regression tests for the TUI gateway's ``session.list`` handler. History: - The original implementation hardcoded an allow-list of known gateway sourc |
| `tests/gateway/test_session_model_override_routing.py` | test | 263 | 9K | Regression tests for session-scoped model/provider overrides in gateway agents. These cover the bug where `/model ...` stored a session override, but  |
| `tests/gateway/test_session_model_reset.py` | test | 141 | 5K | Tests that /new (and its /reset alias) clears session-scoped overrides. |
| `tests/gateway/test_session_override_thread_recovery.py` | test | 110 | 4K | Regression tests for #30479 — session-scoped /model and /reasoning overrides silently lost on Telegram forum/DM topics and after compression session s |
| `tests/gateway/test_session_race_guard.py` | test | 545 | 20K | Tests for the session race guard that prevents concurrent agent runs. The sentinel-based guard ensures that when _handle_message passes the "is an age |
| `tests/gateway/test_session_reset_notify.py` | test | 279 | 10K | Tests for session auto-reset notifications. Verifies that: - _should_reset() returns a reason string ("idle" or "daily") instead of bool - SessionEntr |
| `tests/gateway/test_session_split_brain_11016.py` | test | 399 | 15K | Regression tests for issue #11016 — Telegram sessions trapped in repeated 'Interrupting current task...' while /stop reports no active task. Covers th |
| `tests/gateway/test_session_state_cleanup.py` | test | 281 | 11K | Regression tests for _release_running_agent_state and SessionDB shutdown. Before this change, running-agent state lived in three dicts that drifted ou |
| `tests/gateway/test_session_store_prune.py` | test | 298 | 11K | Tests for SessionStore.prune_old_entries and the gateway watcher that calls it. The SessionStore in-memory dict (and its backing sessions.json) grew u |
| `tests/gateway/test_setup_feishu.py` | test | 279 | 12K | Tests for _setup_feishu() in chiper_cli/gateway.py. Verifies that the interactive setup writes env vars that correctly drive the Feishu adapter: crede |
| `tests/gateway/test_shared_group_sender_prefix.py` | test | 70 | 2K | symbols: def _make_runner, async def test_preprocess_prefixes_sender_for_shared_non_thread_group_session, async def test_preprocess_keeps_plain_text_f |
| `tests/gateway/test_shutdown_cache_cleanup.py` | test | 216 | 7K | Regression tests for gateway shutdown cleaning up cached agent memory providers (issue #11205). When the gateway shuts down, ``stop()`` called ``_fina |
| `tests/gateway/test_shutdown_forensics.py` | test | 250 | 10K | Tests for gateway.shutdown_forensics — fast snapshot + async diag spawn. |
| `tests/gateway/test_shutdown_memory_provider_messages.py` | test | 148 | 6K | Regression tests for #15165 — gateway session shutdown must pass the agent's conversation transcript to ``shutdown_memory_provider`` so memory provide |
| `tests/gateway/test_signal.py` | test | 1942 | 75K | Tests for Signal messenger platform adapter. |
| `tests/gateway/test_signal_format.py` | test | 451 | 17K | Tests for Signal _markdown_to_signal() formatting. Covers the markdown-to-bodyRanges conversion pipeline: bold, italic, strikethrough, monospace, code |
| `tests/gateway/test_signal_rate_limit.py` | test | 231 | 8K | Tests for the SignalAttachmentScheduler token-bucket simulator. |
| `tests/gateway/test_simplex_plugin.py` | test | 469 | 17K | Tests for the SimpleX Chat platform-plugin adapter. Loaded via the ``_plugin_adapter_loader`` helper so this lives under ``plugin_adapter_simplex`` in |
| `tests/gateway/test_slack.py` | test | 3822 | 146K | Tests for Slack platform adapter. Covers: app_mention handler, send_document, send_video, incoming document handling, message routing. Note: slack-bol |
| `tests/gateway/test_slack_approval_buttons.py` | test | 717 | 27K | Tests for Slack Block Kit approval buttons and thread context fetching. |
| `tests/gateway/test_slack_channel_session_scope.py` | test | 259 | 10K | Regression guard for #15421 bug 1 — Slack channel session scoping. Before this fix, every top-level Slack channel message got a unique ``thread_id`` ( |
| `tests/gateway/test_slack_channel_skills.py` | test | 133 | 5K | Tests for Slack channel_skill_bindings auto-skill resolution. |
| `tests/gateway/test_slack_mention.py` | test | 689 | 24K | Tests for Slack mention gating (require_mention / free_response_channels). Follows the same pattern as test_whatsapp_group_gating.py. |
| `tests/gateway/test_slack_plugin_action_handlers.py` | test | 423 | 15K | Tests for plugin-registered Slack Block Kit action handlers. Covers: * ``PluginContext.register_slack_action_handler`` validation + queuing * ``Plugin |
| `tests/gateway/test_slash_access.py` | test | 288 | 12K | Unit tests for gateway.slash_access — per-platform slash command access control. Tests the pure policy resolver (no gateway plumbing). Integration tes |
| `tests/gateway/test_slash_access_dispatch.py` | test | 555 | 21K | Integration tests for slash command access control gating in gateway/run.py. Drives the real ``GatewayRunner._handle_message`` path with a stub sessio |
| `tests/gateway/test_sms.py` | test | 538 | 22K | Tests for SMS (Twilio) platform integration. Covers config loading, format/truncate, echo prevention, requirements check, toolset verification, and Tw |
| `tests/gateway/test_soul_picker_eviction.py` | test | 218 | 8K | Regression test: the soul-picker inline button must evict the cached agent. Root cause of "ganti jiwa tapi SOUL.md tidak berubah": the `soul:set:` cal |
| `tests/gateway/test_sse_agent_cancel.py` | test | 278 | 10K | Tests for SSE client disconnect → agent task cancellation. When a streaming /v1/chat/completions client disconnects mid-stream (network drop, browser  |
| `tests/gateway/test_ssl_cert_detection.py` | test | 45 | 1K | Regression tests for gateway SSL certificate environment repair. |
| `tests/gateway/test_ssl_certs.py` | test | 80 | 3K | Tests for SSL certificate auto-detection in gateway/run.py. |
| `tests/gateway/test_status.py` | test | 1093 | 45K | Tests for gateway runtime status tracking. |
| `tests/gateway/test_status_command.py` | test | 736 | 26K | Tests for gateway /status behavior and token persistence. |
| `tests/gateway/test_steer_command.py` | test | 191 | 7K | Tests for the gateway /steer command handler. /steer injects a user message into the agent's next tool result without interrupting. The gateway runner |
| `tests/gateway/test_step_callback_compat.py` | test | 131 | 4K | Tests for step_callback backward compatibility. Verifies that the gateway's step_callback normalization keeps ``tool_names`` as a list of strings for  |
| `tests/gateway/test_sticker_cache.py` | test | 124 | 5K | Tests for gateway/sticker_cache.py — sticker description cache. |
| `tests/gateway/test_stop_thread_sibling.py` | test | 158 | 6K | Regression tests: /stop can interrupt a sibling participant's run in a per-user thread. When ``thread_sessions_per_user=True``, each participant in a  |
| `tests/gateway/test_stream_consumer.py` | test | 1950 | 80K | Tests for GatewayStreamConsumer — media directive stripping in streaming. |
| `tests/gateway/test_stream_consumer_draft.py` | test | 509 | 21K | Tests for native draft streaming in GatewayStreamConsumer. Telegram Bot API 9.5 (March 2026) introduced sendMessageDraft for native animated streaming |
| `tests/gateway/test_stream_consumer_fresh_final.py` | test | 665 | 28K | Regression tests for the fresh-final-for-long-lived-previews path. Ported from openclaw/openclaw#72038. When a streamed preview has been visible long  |
| `tests/gateway/test_stream_consumer_thread_routing.py` | test | 264 | 10K | Regression tests for stream consumer thread/topic routing fix. Verifies that GatewayStreamConsumer correctly passes reply_to on the first message send |
| `tests/gateway/test_stream_events.py` | test | 182 | 6K | Structured stream-event protocol + dispatcher behavior. Covers the agent→gateway delivery contract introduced to decouple *what happened* (typed event |
| `tests/gateway/test_stt_config.py` | test | 184 | 6K | Gateway STT config tests — honor stt.enabled: false from config.yaml. |
| `tests/gateway/test_stuck_loop.py` | test | 115 | 4K | Tests for stuck-session loop detection (#7536). When a session is active across 3+ consecutive gateway restarts (the agent gets stuck, gateway restart |
| `tests/gateway/test_subagent_protection_30170.py` | test | 348 | 15K | Regression tests for #30170. #30170: Sending a message while ``delegate_task`` is running killed the subagent because the gateway always called ``runn |
| `tests/gateway/test_teams.py` | test | 1069 | 41K | Tests for the Microsoft Teams platform adapter plugin. |
| `tests/gateway/test_teams_pipeline_runtime_wiring.py` | test | 197 | 6K | Tests for Teams pipeline runtime wiring into the gateway. |
| `tests/gateway/test_telegram_approval_buttons.py` | test | 590 | 22K | Tests for Telegram inline keyboard approval buttons. |
| `tests/gateway/test_telegram_audio_vs_voice.py` | test | 188 | 7K | Tests for #24870 — Telegram: audio file attachments must NOT be routed to STT. Telegram distinguishes three kinds of audio payloads: - message.voice → |
| `tests/gateway/test_telegram_callback_auth_fail_closed.py` | test | 108 | 4K | Tests for Telegram adapter fail-closed auth fallback (#24457). The _is_callback_user_authorized fallback must deny users by default when TELEGRAM_ALLO |
| `tests/gateway/test_telegram_caption_merge.py` | test | 76 | 3K | Tests for TelegramPlatform._merge_caption caption deduplication logic. |
| `tests/gateway/test_telegram_channel_posts.py` | test | 181 | 6K | Regression tests for Telegram channel_post updates. Telegram channel broadcasts are delivered as ``Update.channel_post`` rather than ``Update.message` |
| `tests/gateway/test_telegram_clarify_buttons.py` | test | 458 | 16K | Tests for Telegram inline keyboard clarify buttons. Mirrors test_telegram_approval_buttons.py for the new ``send_clarify`` and ``cl:`` callback dispat |
| `tests/gateway/test_telegram_conflict.py` | test | 400 | 14K | symbols: def _ensure_telegram_mock, def _no_auto_discovery, async def test_connect_rejects_same_host_token_lock, async def test_polling_conflict_retri |
| `tests/gateway/test_telegram_documents.py` | test | 894 | 34K | Tests for Telegram document handling in gateway/platforms/telegram.py. Covers: document type detection, download/cache flow, size limits, text injecti |
| `tests/gateway/test_telegram_format.py` | test | 1014 | 39K | Tests for Telegram MarkdownV2 formatting in gateway/platforms/telegram.py. Covers: _escape_mdv2 (pure function), format_message (markdown-to-MarkdownV |
| `tests/gateway/test_telegram_forum_commands.py` | test | 118 | 4K | Tests for lazy forum command registration in TelegramAdapter. |
| `tests/gateway/test_telegram_group_gating.py` | test | 1211 | 46K | symbols: def _make_adapter, def _group_message, def _dm_message, def _mention_entity |
| `tests/gateway/test_telegram_max_doc_bytes.py` | test | 56 | 2K | Tests for Telegram document-size cap. The public Telegram Bot API caps `getFile` at 20MB. A locally-hosted `telegram-bot-api` server raises that ceili |
| `tests/gateway/test_telegram_mention_boundaries.py` | test | 185 | 8K | Tests for Telegram bot mention detection (bug #12545). The old implementation used a naive substring check (`f"@{bot_username}" in text.lower()`), whi |
| `tests/gateway/test_telegram_model_picker.py` | test | 376 | 14K | Tests for Telegram model picker thread fallback. |
| `tests/gateway/test_telegram_network.py` | test | 676 | 30K | Tests for gateway.platforms.telegram_network – fallback transport layer. Background ---------- api.telegram.org resolves to an IP (e.g. 149.154.166.11 |
| `tests/gateway/test_telegram_network_reconnect.py` | test | 475 | 16K | Tests for Telegram polling network error recovery. Specifically tests the fix for #3173 — when start_polling() fails after a network error, the adapte |
| `tests/gateway/test_telegram_noise_filter.py` | test | 83 | 3K | Telegram-specific gateway filtering for noisy status/error output. |
| `tests/gateway/test_telegram_overflow_partial.py` | test | 140 | 5K | Regression coverage for partial Telegram overflow delivery. |
| `tests/gateway/test_telegram_photo_interrupts.py` | test | 48 | 2K | symbols: class _PendingAdapter, def _make_runner, async def test_handle_message_does_not_priority_interrupt_photo_followup |
| `tests/gateway/test_telegram_progress_edit_transient.py` | test | 181 | 6K | Tests for transient-error handling in Telegram progress-message editing. Issue: #27828 When ``edit_message_text`` fails with a transient network error |
| `tests/gateway/test_telegram_reactions.py` | test | 317 | 11K | Tests for Telegram message reactions tied to processing lifecycle hooks. |
| `tests/gateway/test_telegram_reply_mode.py` | test | 413 | 17K | Tests for Telegram reply_to_mode functionality. Covers the threading behavior control for multi-chunk replies: - "off": Never thread replies to origin |
| `tests/gateway/test_telegram_reply_quote.py` | test | 144 | 4K | Tests for Telegram native partial-quote handling in _build_message_event. When a Telegram user replies using Telegram's native quote feature to select |
| `tests/gateway/test_telegram_rich_messages.py` | test | 865 | 31K | Tests for Bot API 10.1 Rich Messages (sendRichMessage) on Telegram. Final / new-message replies opportunistically use ``sendRichMessage`` with the RAW |
| `tests/gateway/test_telegram_send_draft_format.py` | test | 114 | 4K | TelegramAdapter.send_draft MarkdownV2 formatting parity. Bot API 9.5 ``sendMessageDraft`` powers the animated streaming preview in DMs. The regular `` |
| `tests/gateway/test_telegram_send_path_health.py` | test | 89 | 3K | TelegramAdapter send-path health gating after reconnect storms. After sustained Bad Gateway / TimedOut reconnect cycles, the PTB httpx client can ente |
| `tests/gateway/test_telegram_slash_confirm.py` | test | 109 | 3K | Regression guard: send_slash_confirm must use format_message + MARKDOWN_V2. |
| `tests/gateway/test_telegram_status_update.py` | test | 162 | 6K | Tests for TelegramAdapter.send_or_update_status (issue #30045). The status-update path must: 1. Send a fresh message on the first call for a (chat_id, |
| `tests/gateway/test_telegram_text_batch_perf.py` | test | 131 | 5K | Regression tests for the Telegram text-batch adaptive-delay fast-path and _env_float_clamped helper introduced by PR #10388 (Telegram latency tuning). |
| `tests/gateway/test_telegram_text_batching.py` | test | 166 | 6K | Tests for Telegram text message aggregation. When a user sends a long message, Telegram clients split it into multiple updates. The TelegramAdapter sh |
| `tests/gateway/test_telegram_thread_fallback.py` | test | 1414 | 44K | Tests for Telegram topic/thread routing fallbacks. Supergroup forum topics route with ``message_thread_id``. Chiper-created private DM topic lanes are |
| `tests/gateway/test_telegram_topic_mode.py` | test | 1436 | 53K | Tests for Telegram private-chat topic-mode routing. Topic mode makes the root Telegram DM a system lobby while user-created Telegram topics act as ind |
| `tests/gateway/test_telegram_voice_v0_regressions.py` | test | 71 | 2K | symbols: def _source, def _runner, def test_telegram_audio_size_gate_rejects_oversized_media_before_download, async def test_voice_tts_is_explicit_aud |
| `tests/gateway/test_telegram_webhook_secret.py` | test | 99 | 4K | Tests for GHSA-3vpc-7q5r-276h — Telegram webhook secret required. Previously, when TELEGRAM_WEBHOOK_URL was set but TELEGRAM_WEBHOOK_SECRET was not, p |
| `tests/gateway/test_text_batching.py` | test | 511 | 19K | Tests for text message batching across all gateway adapters. When a user sends a long message, the messaging client splits it at the platform's charac |
| `tests/gateway/test_title_command.py` | test | 357 | 14K | Tests for /title gateway slash command. Tests the _handle_title_command handler (set/show session titles) across all gateway messenger platforms. |
| `tests/gateway/test_tool_response_drop_recovery.py` | test | 258 | 10K | Regression tests for tool-using response silent drop (issue #29346). When the agent returns a non-empty response that the extract pipeline (extract_me |
| `tests/gateway/test_transcript_offset.py` | test | 325 | 13K | Tests for transcript history offset fix. Regression tests for a bug where the gateway transcript lost 1 message per turn from turn 2 onwards. The raw  |
| `tests/gateway/test_tts_media_routing.py` | test | 263 | 10K | Tests for cross-platform audio/voice media routing. These tests pin the expected delivery path for audio media files across Telegram (where Bot-API se |
| `tests/gateway/test_unauthorized_dm_behavior.py` | test | 878 | 29K | symbols: def _clear_auth_env, def _make_event, def _make_runner, def test_whatsapp_lid_user_matches_phone_allowlist_via_session_mapping |
| `tests/gateway/test_unavailable_skill_hint.py` | test | 185 | 7K | Tests for gateway.run._check_unavailable_skill. Regression coverage for the dir-name-vs-frontmatter-name drift bug. The hint function used to compare  |
| `tests/gateway/test_undo_rewind_session.py` | test | 82 | 3K | Tests for SessionStore.rewind_session — the gateway /undo [N] primitive. The gateway /undo backs up N user turns by soft-deleting the truncated rows i |
| `tests/gateway/test_unknown_command.py` | test | 373 | 13K | Tests for gateway warning when an unrecognized /command is dispatched. Without this warning, unknown slash commands get forwarded to the LLM as plain  |
| `tests/gateway/test_update_command.py` | test | 931 | 37K | Tests for /update gateway slash command. Tests both the _handle_update_command handler (spawns update process) and the _send_update_notification start |
| `tests/gateway/test_update_streaming.py` | test | 759 | 29K | Tests for /update live streaming, prompt forwarding, and gateway IPC. Tests the new --gateway mode for chiper update, including: - _gateway_prompt() f |
| `tests/gateway/test_usage_command.py` | test | 258 | 10K | Tests for gateway /usage command — agent cache lookup and output fields. |
| `tests/gateway/test_verbose_command.py` | test | 208 | 8K | Tests for gateway /verbose command (config-gated tool progress cycling). |
| `tests/gateway/test_version_command.py` | test | 12 | 372B | Tests for gateway /version command. |
| `tests/gateway/test_video_context_note.py` | test | 50 | 2K | Tests for video attachment context notes in gateway turns. |
| `tests/gateway/test_vision_memory_leak.py` | test | 80 | 3K | Tests for _enrich_message_with_vision — regression for #5719. The auxiliary vision LLM can echo system-prompt memory-context back into its analysis ou |
| `tests/gateway/test_voice_command.py` | test | 2950 | 118K | Tests for the /voice command and auto voice reply in the gateway. |
| `tests/gateway/test_voice_mode_platform_isolation.py` | test | 217 | 8K | Tests for voice mode platform isolation (bug #12542). Voice mode state stored as {chat_id: mode} without a platform namespace caused collisions: Teleg |
| `tests/gateway/test_weak_credential_guard.py` | test | 141 | 6K | Tests for gateway weak credential rejection at startup. Ported from openclaw/openclaw#64586: rejects known-weak placeholder tokens at gateway startup  |
| `tests/gateway/test_webhook_adapter.py` | test | 1087 | 41K | Unit tests for the generic webhook platform adapter. Covers: - HMAC signature validation (GitHub, GitLab, generic) - Prompt rendering with dot-notatio |
| `tests/gateway/test_webhook_deliver_only.py` | test | 471 | 16K | Tests for the webhook adapter's ``deliver_only`` route mode. ``deliver_only`` lets external services (Supabase webhooks, monitoring alerts, background |
| `tests/gateway/test_webhook_dynamic_routes.py` | test | 174 | 7K | Tests for webhook adapter dynamic route loading. |
| `tests/gateway/test_webhook_integration.py` | test | 338 | 12K | Integration tests for the generic webhook platform adapter. These tests exercise end-to-end flows through the webhook adapter: 1. GitHub PR webhook →  |
| `tests/gateway/test_webhook_signature_rate_limit.py` | test | 289 | 10K | Test that HMAC signature validation happens BEFORE rate limiting. This verifies the fix for bug #12544: invalid signature requests must NOT consume ra |
| `tests/gateway/test_wecom.py` | test | 955 | 36K | Tests for the WeCom platform adapter. |
| `tests/gateway/test_wecom_callback.py` | test | 309 | 11K | Tests for the WeCom callback-mode adapter. |
| `tests/gateway/test_weixin.py` | test | 1207 | 45K | Tests for the Weixin platform adapter. |
| `tests/gateway/test_weixin_typing.py` | test | 190 | 8K | Tests for WeChat iLink typing ticket refresh logic (issue #38085). |
| `tests/gateway/test_whatsapp_cloud.py` | test | 2321 | 88K | Tests for the WhatsApp Cloud API adapter (Phase 2). Covers the outbound Graph API send path and the inbound verify-token handshake. The webhook POST p |
| `tests/gateway/test_whatsapp_connect.py` | test | 703 | 26K | Tests for WhatsApp connect() error handling. Regression tests for two bugs in WhatsAppAdapter.connect(): 1. Uninitialized ``data`` variable: when ``re |
| `tests/gateway/test_whatsapp_formatting.py` | test | 350 | 13K | Tests for WhatsApp message formatting and chunking. Covers: - format_message(): markdown → WhatsApp syntax conversion - send(): message chunking for l |
| `tests/gateway/test_whatsapp_group_gating.py` | test | 372 | 13K | symbols: def _make_adapter, def _group_message, def _dm_message, def test_group_messages_can_be_opened_via_config |
| `tests/gateway/test_whatsapp_reply_prefix.py` | test | 119 | 5K | Tests for WhatsApp reply_prefix config.yaml support. Covers: - config.yaml whatsapp.reply_prefix bridging into PlatformConfig.extra - WhatsAppAdapter  |
| `tests/gateway/test_whatsapp_stale_bridge.py` | test | 341 | 14K | Tests for the WhatsApp stale-bridge staleness handshake. Regression tests for the stale-bridge trap: ``connect()`` reused any already-running bridge w |
| `tests/gateway/test_whatsapp_text_batching.py` | test | 107 | 3K | Text-debounce batching for the WhatsApp adapter (issue #35301). WhatsApp delivers rapid multi-message bursts (forwarded batches, paste-splits) individ |
| `tests/gateway/test_ws_auth_retry.py` | test | 227 | 7K | Tests for auth-aware retry in Mattermost WS and Matrix sync loops. Both Mattermost's _ws_loop and Matrix's _sync_loop previously caught all exceptions |
| `tests/gateway/test_yolo_command.py` | test | 62 | 2K | Tests for gateway /yolo session scoping. |
| `tests/honcho_plugin/__init__.py` | test | 0 | 0B |  |
| `tests/honcho_plugin/test_async_memory.py` | test | 460 | 17K | Tests for the async-memory Honcho improvements. Covers: - write_frequency parsing (async / turn / session / int) - resolve_session_name with session_t |
| `tests/honcho_plugin/test_cli.py` | test | 730 | 32K | Tests for plugins/memory/honcho/cli.py. |
| `tests/honcho_plugin/test_client.py` | test | 1091 | 45K | Tests for plugins/memory/honcho/client.py — Honcho client configuration. |
| `tests/honcho_plugin/test_empty_profile_hint.py` | test | 85 | 4K | Tests for honcho_profile's empty-card hint (#5137 follow-up). |
| `tests/honcho_plugin/test_pin_peer_name.py` | test | 883 | 34K | Tests for the ``pinPeerName`` / ``pinUserPeer`` config flag. Under a gateway (Telegram, Discord, Slack, ...) Chiper passes the platform-native user ID |
| `tests/honcho_plugin/test_session.py` | test | 1857 | 78K | Tests for plugins/memory/honcho/session.py — HonchoSession and helpers. |
| `tests/integration/__init__.py` | test | 0 | 0B |  |
| `tests/integration/test_batch_runner.py` | test | 132 | 4K | Test script for batch runner This script tests the batch runner with a small sample dataset to verify functionality before running large batches. |
| `tests/integration/test_checkpoint_resumption.py` | test | 439 | 14K | Test script to verify checkpoint behavior in batch_runner.py This script simulates batch processing with intentional failures to test: 1. Whether chec |
| `tests/integration/test_daytona_terminal.py` | test | 123 | 4K | Integration tests for the Daytona terminal backend. Requires DAYTONA_API_KEY to be set. Run with: TERMINAL_ENV=daytona pytest tests/integration/test_d |
| `tests/integration/test_ha_integration.py` | test | 341 | 12K | Integration tests for Home Assistant (tool + gateway). Spins up a real in-process fake HA server (HTTP + WebSocket) and exercises the full adapter and |
| `tests/integration/test_modal_terminal.py` | test | 294 | 10K | Test Modal Terminal Tool This script tests that the Modal terminal backend is correctly configured and can execute commands in Modal sandboxes. Usage: |
| `tests/integration/test_voice_channel_flow.py` | test | 761 | 27K | Integration tests for Discord voice channel audio flow. Uses real NaCl encryption and Opus codec (no mocks for crypto/codec). Does NOT require a Disco |
| `tests/integration/test_web_tools.py` | test | 509 | 19K | Comprehensive Test Suite for Web Tools Module This script tests all web tools functionality to ensure they work correctly. Run this after any updates  |
| `tests/openviking_plugin/test_openviking.py` | test | 522 | 21K | Tests for plugins/memory/openviking/__init__.py — URI normalization and payload handling. |
| `tests/plugins/__init__.py` | test | 0 | 0B |  |
| `tests/plugins/browser/__init__.py` | test | 0 | 0B |  |
| `tests/plugins/browser/check_parity_vs_main.py` | test | 273 | 9K | Behavior-parity check for the browser-provider plugin migration (#25214). Spawns one subprocess per (version, scenario) cell — pinned to either origin |
| `tests/plugins/browser/test_browser_provider_plugins.py` | test | 379 | 14K | Plugin-side tests for the browser provider migration (PR #25214). Covers: - All three bundled plugins (browserbase, browser-use, firecrawl) instantiat |
| `tests/plugins/dashboard_auth/test_basic_provider.py` | test | 246 | 10K | Tests for the BasicAuthProvider plugin (username/password, scrypt, signed tokens). Loads the plugin module directly (it's a bundled backend plugin, no |
| `tests/plugins/dashboard_auth/test_nous_provider.py` | test | 848 | 36K | Tests for the bundled Chiper dashboard-auth plugin. Covers four shapes from Phase 4 of ``.chiper/plans/2026-05-21-dashboard-oauth-auth.md``: 1. Plugin |
| `tests/plugins/dashboard_auth/test_self_hosted_provider.py` | test | 882 | 33K | Tests for the bundled self-hosted OIDC dashboard-auth plugin. Covers, by analogy with ``test_nous_provider.py``: 1. Plugin entry-point registration ga |
| `tests/plugins/image_gen/__init__.py` | test | 0 | 0B |  |
| `tests/plugins/image_gen/check_parity_vs_main.py` | test | 300 | 10K | Behavior-parity check for the image-gen FAL plugin migration (#26241). Spawns one subprocess per (version, scenario) cell — pinned to either ``origin/ |
| `tests/plugins/image_gen/test_fal_provider.py` | test | 225 | 9K | Tests for the FAL.ai image generation plugin. The plugin is a thin registration adapter — actual FAL pipeline logic lives in ``tools.image_generation_ |
| `tests/plugins/image_gen/test_krea_provider.py` | test | 625 | 24K | Tests for Krea image generation provider. |
| `tests/plugins/image_gen/test_openai_codex_provider.py` | test | 236 | 9K | Tests for the bundled ``openai-codex`` image_gen plugin. Mirrors ``test_openai_provider.py`` but targets the standalone Codex/ChatGPT-OAuth-backed pro |
| `tests/plugins/image_gen/test_openai_provider.py` | test | 271 | 10K | Tests for the bundled OpenAI image_gen plugin (gpt-image-2, three tiers). |
| `tests/plugins/image_gen/test_xai_provider.py` | test | 336 | 13K | Tests for xAI image generation provider. |
| `tests/plugins/memory/__init__.py` | test | 0 | 0B |  |
| `tests/plugins/memory/test_hindsight_provider.py` | test | 1753 | 72K | Tests for the Hindsight memory provider plugin. Tests cover config loading, tool handlers (tags, max_tokens, types), prefetch (auto_recall, preamble,  |
| `tests/plugins/memory/test_mem0_v2.py` | test | 241 | 9K | Tests for Mem0 API v2 compatibility — filters param and dict response unwrapping. Salvaged from PRs #5301 (qaqcvc) and #5117 (vvvanguards). |
| `tests/plugins/memory/test_openviking_provider.py` | test | 2631 | 91K | symbols: def _clear_openviking_tenant_env, def _isolate_openviking_home, def _clear_openviking_env, def _prompt_from_values |
| `tests/plugins/memory/test_supermemory_provider.py` | test | 459 | 18K | symbols: class FakeClient, def provider, def test_is_available_false_without_api_key, def test_is_available_false_when_import_missing |
| `tests/plugins/model_providers/test_deepseek_profile.py` | test | 207 | 8K | Unit tests for the DeepSeek provider profile's thinking-mode wiring. DeepSeek V4 (and the legacy ``deepseek-reasoner``) expects every request to carry |
| `tests/plugins/model_providers/test_kimi_profile.py` | test | 130 | 5K | Unit tests for the Kimi/Moonshot provider profile's reasoning wiring. Moonshot's OpenAI-compat endpoint (``api.moonshot.ai/v1``) treats ``extra_body.t |
| `tests/plugins/model_providers/test_minimax_profile.py` | test | 232 | 9K | Unit tests for the MiniMax provider profile. Three MiniMax provider profiles (`minimax` direct API, `minimax-cn` China direct API, `minimax-oauth` bro |
| `tests/plugins/model_providers/test_opencode_go_profile.py` | test | 180 | 7K | Unit tests for OpenCode Go reasoning-control wiring. |
| `tests/plugins/platforms/photon/test_auth.py` | test | 574 | 22K | Tests for the Photon auth module (device login + dashboard API). |
| `tests/plugins/platforms/photon/test_inbound.py` | test | 364 | 11K | Inbound dispatch + dedup tests for PhotonAdapter. These bypass the loopback HTTP stream — they call ``_dispatch_inbound`` / ``_on_inbound_line`` / ``_ |
| `tests/plugins/platforms/photon/test_markdown.py` | test | 129 | 4K | Markdown handling tests for PhotonAdapter. Markdown is on by default (the sidecar sends it via spectrum-ts' ``markdown()`` builder and iMessage render |
| `tests/plugins/platforms/photon/test_mention_gating.py` | test | 138 | 5K | Group-chat mention-gating tests for PhotonAdapter. Parity with the BlueBubbles iMessage channel: when ``require_mention`` is enabled, group messages a |
| `tests/plugins/platforms/photon/test_outbound_media.py` | test | 255 | 8K | Outbound-media tests for PhotonAdapter. Photon ships outbound attachments via spectrum-ts' ``attachment()`` / ``voice()`` content builders, reached th |
| `tests/plugins/platforms/photon/test_reactions.py` | test | 275 | 8K | Reaction (tapback) tests for PhotonAdapter. Outbound reactions go through the sidecar's ``/react`` / ``/unreact`` endpoints; these tests stub ``_sidec |
| `tests/plugins/platforms/photon/test_setup_access.py` | test | 110 | 4K | Tests for `chiper photon setup`'s access auto-configuration. `_autoconfigure_access` allowlists the operator and points the cron home channel at their |
| `tests/plugins/platforms/photon/test_sidecar_lifecycle.py` | test | 171 | 6K | Sidecar lifecycle tests: orphan reaping and parent-death wiring. A hard gateway exit used to leave the detached Node sidecar squatting the loopback po |
| `tests/plugins/platforms/photon/test_spectrum_patch.py` | test | 156 | 6K | Regression tests for Chiper' Spectrum mixed text+attachment workaround. |
| `tests/plugins/test_achievements_plugin.py` | test | 378 | 14K | Tests for the bundled chiper-achievements dashboard plugin. These target the two behaviors that matter for official integration: * The 200-session sca |
| `tests/plugins/test_discord_runtime_failure.py` | test | 59 | 2K | symbols: async def test_discord_bot_task_runtime_exit_notifies_gateway_for_reconnect, async def test_discord_bot_task_done_ignored_during_intentional_ |
| `tests/plugins/test_disk_cleanup_plugin.py` | test | 615 | 23K | Tests for the disk-cleanup plugin. Covers the bundled plugin at ``plugins/disk-cleanup/``: * ``disk_cleanup`` library: track / forget / dry_run / quic |
| `tests/plugins/test_google_meet_audio.py` | test | 265 | 9K | Tests for plugins.google_meet.audio_bridge (v2). Covers the platform gating and pactl / system_profiler plumbing without actually invoking those tools |
| `tests/plugins/test_google_meet_node.py` | test | 674 | 21K | Tests for the google_meet node primitive. Covers protocol helpers, the file-backed registry, the server's token-and-dispatch machinery, a mocked clien |
| `tests/plugins/test_google_meet_plugin.py` | test | 813 | 28K | Tests for the google_meet plugin. Covers the safety-gated pieces that don't require Playwright: * URL regex — only ``https://meet.google.com/`` URLs p |
| `tests/plugins/test_google_meet_realtime.py` | test | 290 | 9K | Tests for plugins.google_meet.realtime.openai_client (v2). Uses a scripted fake WebSocket — no network, no API key required. |
| `tests/plugins/test_kanban_attachments.py` | test | 291 | 10K | Tests for Kanban task file attachments (#35338). Covers three layers: * ``chiper_cli.kanban_db`` accessors (add/list/get/delete + path helpers) * the  |
| `tests/plugins/test_kanban_dashboard_plugin.py` | test | 2254 | 81K | Tests for the Kanban dashboard plugin backend (plugins/kanban/dashboard/plugin_api.py). The plugin mounts as /api/plugins/kanban/ inside the dashboard |
| `tests/plugins/test_kanban_worker_runs.py` | test | 440 | 15K | Tests for kanban worker/runs read endpoints. Covers: GET /workers/active GET /runs/{run_id} GET /runs/{run_id}/inspect POST /runs/{run_id}/terminate |
| `tests/plugins/test_langfuse_plugin.py` | test | 1023 | 43K | Tests for the bundled observability/langfuse plugin. |
| `tests/plugins/test_nemo_relay_plugin.py` | test | 1376 | 45K | Tests for the bundled observability/nemo_relay plugin. |
| `tests/plugins/test_plugin_dashboard_auth_contract.py` | test | 95 | 4K | Guardrail: dashboard plugins must NOT read the session token directly. The dashboard host exposes a sanctioned, gated-mode-aware auth surface on the p |
| `tests/plugins/test_retaindb_plugin.py` | test | 738 | 31K | Tests for the RetainDB memory plugin. Covers: _Client HTTP client, _WriteQueue SQLite queue, _build_overlay formatter, RetainDBMemoryProvider lifecycl |
| `tests/plugins/test_security_guidance_plugin.py` | test | 332 | 13K | Tests for the security-guidance plugin. Covers ``plugins/security-guidance/``: * ``patterns.py`` data integrity — every rule has a ``RuleId``, the fai |
| `tests/plugins/test_teams_pipeline_plugin.py` | test | 467 | 18K | Tests for the Teams pipeline plugin package. |
| `tests/plugins/transcription/__init__.py` | test | 0 | 0B |  |
| `tests/plugins/transcription/check_parity_vs_main.py` | test | 431 | 16K | Behavior-parity check for the STT plugin hook + command-provider registry. Spawns one subprocess per (version, scenario) cell — pinned to either ``ori |
| `tests/plugins/tts/__init__.py` | test | 0 | 0B |  |
| `tests/plugins/tts/check_parity_vs_main.py` | test | 328 | 11K | Behavior-parity check for the TTS plugin hook (issue #30398). Spawns one subprocess per (version, scenario) cell — pinned to either ``origin/main`` (n |
| `tests/plugins/video_gen/__init__.py` | test | 1 | 46B | Make tests/plugins/video_gen a package. |
| `tests/plugins/video_gen/test_fal_plugin.py` | test | 342 | 12K | Tests for the FAL video gen plugin — family routing, payload shape. |
| `tests/plugins/video_gen/test_xai_plugin.py` | test | 150 | 5K | Smoke tests for the xAI video gen plugin — load & register surface. |
| `tests/plugins/video_gen/test_xai_plugin_integration.py` | test | 215 | 7K | Integration tests for the xAI video gen plugin's simplified surface. xAI exposes only text-to-video and image-to-video through the unified ``video_gen |
| `tests/plugins/web/__init__.py` | test | 0 | 0B |  |
| `tests/plugins/web/test_web_search_provider_plugins.py` | test | 498 | 18K | Plugin-side tests for the web search provider migration (PR #25182). Covers: - All eight bundled plugins (brave-free, ddgs, searxng, exa, parallel, ta |
| `tests/providers/__init__.py` | test | 0 | 0B |  |
| `tests/providers/test_e2e_wiring.py` | test | 118 | 4K | E2E tests: verify _build_kwargs_from_profile produces correct output. These tests call _build_kwargs_from_profile on the transport directly, without i |
| `tests/providers/test_fetch_models_base_url.py` | test | 140 | 5K | Tests for ProviderProfile.fetch_models base_url override (issue #47009). |
| `tests/providers/test_plugin_discovery.py` | test | 155 | 6K | Tests for the model-providers plugin discovery system. Verifies that: 1. All bundled providers at plugins/model-providers/<name>/ are discovered 2. Us |
| `tests/providers/test_profile_wiring.py` | test | 296 | 13K | Profile-path parity tests: verify profile path produces identical output to legacy flags. Each test calls build_kwargs twice — once with legacy flags, |
| `tests/providers/test_provider_profiles.py` | test | 489 | 20K | Tests for the provider module registry and profiles. |
| `tests/providers/test_transport_parity.py` | test | 293 | 11K | Parity tests: pin the exact current transport behavior per provider. These tests document the flag-based contract between run_agent.py and ChatComplet |
| `tests/run_agent/__init__.py` | test | 0 | 0B |  |
| `tests/run_agent/conftest.py` | test | 46 | 2K | Fast-path fixtures shared across tests/run_agent/. Many tests in this directory exercise the retry/backoff paths in the agent loop. Production code us |
| `tests/run_agent/test_1630_context_overflow_loop.py` | test | 291 | 12K | Tests for #1630 — gateway infinite 400 failure loop prevention. Verifies that: 1. Generic 400 errors with large sessions are treated as context-length |
| `tests/run_agent/test_18028_content_policy_blocked.py` | test | 152 | 7K | Regression guard for #18028: provider content-policy / safety-filter blocks must classify as ``content_policy_blocked``, be non-retryable, and trigger |
| `tests/run_agent/test_31273_402_not_retried.py` | test | 147 | 6K | Regression guard for #31273: HTTP 402 (billing exhaustion) must abort after credential-pool rotation and provider fallback have failed. Before the fix |
| `tests/run_agent/test_413_compression.py` | test | 938 | 40K | Tests for payload/context-length → compression retry logic in AIAgent. Verifies that: - HTTP 413 errors trigger history compression and retry - HTTP 4 |
| `tests/run_agent/test_860_dedup.py` | test | 267 | 10K | Tests for issue #860 — SQLite session transcript deduplication. Verifies that: 1. _flush_messages_to_session_db uses _last_flushed_db_idx to avoid re- |
| `tests/run_agent/test_agent_guardrails.py` | test | 296 | 11K | Unit tests for AIAgent pre/post-LLM-call guardrails. Covers three static methods on AIAgent (inspired by PR #1321 — @alireza78a): - _sanitize_api_mess |
| `tests/run_agent/test_anthropic_prompt_cache_policy.py` | test | 332 | 13K | Tests for AIAgent._anthropic_prompt_cache_policy(). The policy returns ``(should_cache, use_native_layout)`` for five endpoint classes. The test matri |
| `tests/run_agent/test_anthropic_third_party_oauth_guard.py` | test | 182 | 7K | Tests for ``_is_anthropic_oauth`` guard against third-party Anthropic-compatible providers. The invariant: ``self._is_anthropic_oauth`` must only ever |
| `tests/run_agent/test_anthropic_truncation_continuation.py` | test | 114 | 5K | Regression test for anthropic_messages truncation continuation. When an Anthropic response hits ``stop_reason: max_tokens`` (mapped to ``finish_reason |
| `tests/run_agent/test_api_max_retries_config.py` | test | 65 | 2K | Tests for agent.api_max_retries config surface. Closes #11616 — make the hardcoded ``max_retries = 3`` in the agent's API retry loop user-configurable |
| `tests/run_agent/test_async_httpx_del_neuter.py` | test | 293 | 11K | Tests for the AsyncHttpxClientWrapper.__del__ neuter fix. The OpenAI SDK's ``AsyncHttpxClientWrapper.__del__`` schedules ``aclose()`` via ``asyncio.ge |
| `tests/run_agent/test_background_review.py` | test | 431 | 14K | Regression tests for background review agent cleanup. |
| `tests/run_agent/test_background_review_cache_parity.py` | test | 239 | 9K | Tests that the background review fork inherits the parent's cached system prompt. Regression coverage for issue #25322 (and PR #17276's first root cau |
| `tests/run_agent/test_background_review_summary.py` | test | 130 | 4K | Tests for AIAgent._summarize_background_review_actions. Regression coverage for issue #14944: the background memory/skill review used to re-surface to |
| `tests/run_agent/test_background_review_toolset_restriction.py` | test | 158 | 6K | Tests that the background review agent restricts tools at runtime, not at schema time. Regression coverage for issue #15204 (the background skill-revi |
| `tests/run_agent/test_callable_api_key.py` | test | 377 | 16K | Tests that callable api_key (Entra ID bearer provider) flows through the agent stack without coercion. The OpenAI Python SDK accepts ``api_key: str /  |
| `tests/run_agent/test_codex_app_server_integration.py` | test | 468 | 20K | Integration test for the codex_app_server runtime path through AIAgent. Verifies that: - api_mode='codex_app_server' is accepted on AIAgent constructi |
| `tests/run_agent/test_codex_multimodal_tool_result.py` | test | 173 | 7K | Tests for codex_responses_adapter multimodal tool-result handling. Tool messages can contain a list of OpenAI-style content parts (``[{type:"text"...} |
| `tests/run_agent/test_codex_no_tools_nonetype.py` | test | 178 | 7K | Regression coverage for #32892. The openai SDK's ``responses.stream()`` / ``responses.parse()`` eagerly call ``_make_tools(tools)``, which iterates `` |
| `tests/run_agent/test_codex_silent_hang_hint.py` | test | 124 | 4K | Tests for the ``_codex_silent_hang_hint`` heuristic. The helper substitutes an actionable hint into the stale-call timeout warning when the request ma |
| `tests/run_agent/test_codex_xai_oauth_recovery.py` | test | 1140 | 43K | Regression tests for the May 2026 xAI OAuth (SuperGrok / X Premium) bugs. Three distinct failure modes the user community hit during rollout: 1. ``Run |
| `tests/run_agent/test_commit_memory_session_context_engine.py` | test | 102 | 4K | Regression tests for AIAgent.commit_memory_session. Issue #22394: commit_memory_session was calling MemoryManager.on_session_end but never ContextEngi |
| `tests/run_agent/test_compress_focus_plugin_fallback.py` | test | 74 | 3K | Regression test: _compress_context tolerates plugin engines with strict signatures. Added to ``ContextEngine.compress`` ABC signature (Apr 2026) allow |
| `tests/run_agent/test_compression_boundary.py` | test | 198 | 9K | Tests for context compression boundary alignment. Verifies that _align_boundary_backward correctly handles tool result groups so that parallel tool ca |
| `tests/run_agent/test_compression_boundary_hook.py` | test | 249 | 10K | Test: the context engine is notified of a compression-boundary rollover. When _compress_context rotates session_id (compression split), the active con |
| `tests/run_agent/test_compression_feasibility.py` | test | 473 | 18K | Tests for _check_compression_model_feasibility() — warns when the auxiliary compression model's context is smaller than the main model's compression t |
| `tests/run_agent/test_compression_persistence.py` | test | 200 | 9K | Tests for context compression persistence in the gateway. Verifies that when context compression fires during run_conversation(), the compressed messa |
| `tests/run_agent/test_compression_trigger_excludes_reasoning.py` | test | 59 | 2K | Verify compression trigger excludes reasoning/completion tokens (#12026). Thinking models (GLM-5.1, QwQ, DeepSeek R1) inflate completion_tokens with r |
| `tests/run_agent/test_compressor_fallback_update.py` | test | 91 | 3K | Tests that _try_activate_fallback updates the context compressor. |
| `tests/run_agent/test_concurrent_interrupt.py` | test | 145 | 5K | Tests for interrupt handling in concurrent tool execution. |
| `tests/run_agent/test_context_token_tracking.py` | test | 128 | 5K | Tests for context token tracking in run_agent.py's usage extraction. The context counter (status bar) must show the TOTAL prompt tokens including Anth |
| `tests/run_agent/test_copilot_native_vision_headers.py` | test | 96 | 3K | symbols: def _make_copilot_agent, def test_request_client_adds_copilot_vision_header_for_native_image_payload, def test_request_client_leaves_copilot_ |
| `tests/run_agent/test_create_openai_client_kwargs_isolation.py` | test | 37 | 1K | Guardrail: _create_openai_client must not mutate its input kwargs. #10933 injected an httpx.Client directly into the caller's ``client_kwargs``. When  |
| `tests/run_agent/test_create_openai_client_proxy_env.py` | test | 220 | 9K | Regression guard: _create_openai_client must honor HTTP(S)_PROXY env vars. When #11277 re-landed TCP keepalives, ``_create_openai_client`` began passi |
| `tests/run_agent/test_create_openai_client_reuse.py` | test | 226 | 9K | Regression guardrail: sequential _create_openai_client calls must not share a closed transport across invocations. This is the behavioral twin of test |
| `tests/run_agent/test_credential_pool_interrupt.py` | test | 99 | 4K | Regression test for #26145: credential pool rotation after interrupt-resume. When has_retried_429 is lost (user cancels between 429s), the pool should |
| `tests/run_agent/test_credits_notices_toggle.py` | test | 79 | 3K | Tests for the display.credits_notices config gate on _emit_credits_notices. The toggle suppresses notice EMISSION only — credits state capture and /us |
| `tests/run_agent/test_deepseek_reasoning_content_echo.py` | test | 565 | 23K | Regression test: DeepSeek V4 thinking mode reasoning_content echo. DeepSeek V4-flash / V4-pro thinking mode requires ``reasoning_content`` on every as |
| `tests/run_agent/test_deepseek_v4_thinking_live.py` | test | 245 | 8K | Live DeepSeek V4 thinking-mode tool-call replay smoke test. Opt-in only: CHIPER_LIVE_TESTS=1 pytest tests/run_agent/test_deepseek_v4_thinking_live.py  |
| `tests/run_agent/test_dict_tool_call_args.py` | test | 78 | 2K | symbols: def _tool_call, def _response_with_tool_call, class _FakeChatCompletions, class _FakeClient |
| `tests/run_agent/test_empty_response_recovery_persistence.py` | test | 94 | 3K | Regression tests for empty-response recovery transcript persistence. |
| `tests/run_agent/test_exit_cleanup_interrupt.py` | test | 89 | 3K | Tests for KeyboardInterrupt handling in exit cleanup paths. ``except Exception`` does not catch ``KeyboardInterrupt`` (which inherits from ``BaseExcep |
| `tests/run_agent/test_fallback_credential_isolation.py` | test | 219 | 9K | Tests for fallback credential pool isolation. Verifies that fallback activation isolates the credential pool from the primary provider, preventing two |
| `tests/run_agent/test_file_mutation_verifier.py` | test | 409 | 16K | Tests for the per-turn file-mutation verifier footer. Covers the three moving pieces: 1. ``_extract_file_mutation_targets`` — pulls file paths from wr |
| `tests/run_agent/test_identity_flush.py` | test | 150 | 6K | Regression tests for identity-based SessionDB flushing (#46053). |
| `tests/run_agent/test_image_rejection_fallback.py` | test | 267 | 11K | Tests for the image-rejection fallback in run_agent. When a server rejects image content (e.g. text-only endpoints), the agent strips image parts from |
| `tests/run_agent/test_image_shrink_recovery.py` | test | 394 | 15K | Tests for reactive image-shrink recovery. Covers the full chain for Anthropic's 5 MB per-image ceiling (and any future provider that returns an image- |
| `tests/run_agent/test_infinite_compaction_loop.py` | test | 250 | 10K | Tests for the infinite compaction loop fix (issue #40803). When summary_target_ratio is large enough that the entire transcript fits within soft_ceili |
| `tests/run_agent/test_init_fallback_on_exhausted_pool.py` | test | 69 | 3K | Regression test for #17929: AIAgent.__init__ should try fallback_model when primary provider credentials are exhausted. |
| `tests/run_agent/test_interactive_interrupt.py` | test | 200 | 7K | Interactive interrupt test that mimics the exact CLI flow. Starts an agent in a thread with a mock delegate_task that takes a while, then simulates th |
| `tests/run_agent/test_interrupt_propagation.py` | test | 244 | 9K | Test interrupt propagation from parent to child agents. Reproduces the CLI scenario: user sends a message while delegate_task is running, main thread  |
| `tests/run_agent/test_invalid_context_length_warning.py` | test | 114 | 4K | Tests that invalid context_length values in config produce visible warnings. |
| `tests/run_agent/test_iteration_budget_race.py` | test | 106 | 3K | Tests for IterationBudget thread safety. The `used` property must acquire the lock before reading `_used` to prevent data races with concurrent `consu |
| `tests/run_agent/test_jsondecodeerror_retryable.py` | test | 156 | 7K | Regression guard for #14782: json.JSONDecodeError must not be classified as a local validation error by the main agent loop. `json.JSONDecodeError` in |
| `tests/run_agent/test_last_reasoning_per_turn.py` | test | 107 | 4K | Tests for per-turn reasoning extraction in AIAgent.run_conversation. Verifies the reasoning field returned to display layers (CLI reasoning box, gatew |
| `tests/run_agent/test_long_context_tier_429.py` | test | 207 | 7K | Tests for Anthropic Sonnet long-context tier 429 handling. When Claude Max users without "extra usage" hit the 1M context tier on Sonnet, Anthropic re |
| `tests/run_agent/test_materialize_data_url_cleanup.py` | test | 54 | 2K | Regression test: temp file cleanup when materializing data URLs for vision. `_materialize_data_url_for_vision` creates a `NamedTemporaryFile(delete=Fa |
| `tests/run_agent/test_memory_nudge_counter_hydration.py` | test | 145 | 6K | Regression test for issue #22357 — gateway memory-nudge counter hydration. The gateway creates a fresh AIAgent for each inbound message in several com |
| `tests/run_agent/test_memory_provider_init.py` | test | 167 | 6K | Regression tests for memory provider selection during AIAgent init. |
| `tests/run_agent/test_memory_sync_interrupted.py` | test | 318 | 13K | Regression guard for #15218 — external memory sync must skip interrupted turns. Before this fix, ``run_conversation`` called ``memory_manager.sync_all |
| `tests/run_agent/test_message_sequence_repair.py` | test | 300 | 10K | Tests for pre-API-call message-sequence repair. Covers ``_repair_message_sequence`` and the extended ``_drop_trailing_empty_response_scaffolding`` beh |
| `tests/run_agent/test_multimodal_tool_content_recovery.py` | test | 265 | 12K | Tests for reactive multimodal-tool-content recovery. Covers the full chain for providers that reject list-type content in ``role: "tool"`` messages (X |
| `tests/run_agent/test_notice_spine.py` | test | 205 | 7K | Regression tests for the notice-spine (AgentNotice + emitter callbacks). Covers: A. _emit_notice / _emit_notice_clear emitter behaviour (bare AIAgent  |
| `tests/run_agent/test_nous_429_fallback_reentry.py` | test | 75 | 3K | Regression guard: a genuine Chiper 429 must re-enter the retry loop so the top-of-loop Chiper rate-limit guard can activate the fallback chain. Bug (f |
| `tests/run_agent/test_openai_client_lifecycle.py` | test | 209 | 7K | symbols: class FakeRequestClient, class FakeSharedClient, class OpenAIFactory, def _build_agent |
| `tests/run_agent/test_partial_stream_finish_reason.py` | test | 364 | 16K | Regression tests for issue #30963 — partial-stream stub finish_reason. Pins the contract: - text-only partial stream → stub.finish_reason == "length"  |
| `tests/run_agent/test_percentage_clamp.py` | test | 104 | 4K | Tests for percentage clamping at 100% across display paths. PR #3480 capped context pressure percentage at 100% in agent/display.py but missed the sam |
| `tests/run_agent/test_plugin_context_engine_init.py` | test | 141 | 5K | Tests that plugin context engines get update_model() called during init. Regression test for #9071 — plugin engines were never initialized with contex |
| `tests/run_agent/test_primary_runtime_restore.py` | test | 528 | 20K | Tests for per-turn primary runtime restoration and transport recovery. Verifies that: 1. Fallback is turn-scoped: a new turn restores the primary mode |
| `tests/run_agent/test_provider_attribution_headers.py` | test | 297 | 10K | Attribution default_headers applied per provider via base-URL detection. |
| `tests/run_agent/test_provider_fallback.py` | test | 307 | 13K | Tests for ordered provider fallback chain (salvage of PR #1761). Extends the single-fallback tests in test_fallback_model.py to cover the new list-bas |
| `tests/run_agent/test_provider_parity.py` | test | 1247 | 56K | Provider parity tests: verify that AIAgent builds correct API kwargs and handles responses properly for all supported providers. Ensures changes to on |
| `tests/run_agent/test_real_interrupt_subagent.py` | test | 186 | 7K | Test real interrupt propagation through delegate_task with actual AIAgent. This uses a real AIAgent with mocked HTTP responses to test the complete in |
| `tests/run_agent/test_redirect_stdout_issue.py` | test | 54 | 2K | Verify that redirect_stdout in _run_single_child is process-wide. This demonstrates that contextlib.redirect_stdout changes sys.stdout for ALL threads |
| `tests/run_agent/test_repair_tool_call_arguments.py` | test | 142 | 5K | Tests for _repair_tool_call_arguments — malformed JSON repair pipeline. |
| `tests/run_agent/test_repair_tool_call_name.py` | test | 188 | 7K | Tests for AIAgent._repair_tool_call — tool-name normalization. Regression guard for #14784: Claude-style models sometimes emit class-like tool-call na |
| `tests/run_agent/test_retry_status_buffer.py` | test | 156 | 5K | Tests for the retry/fallback status buffer helpers on AIAgent. These helpers defer noisy retry chatter (rate-limit retries, fallback switches, compres |
| `tests/run_agent/test_review_prompt_class_first.py` | test | 235 | 10K | Behavior tests for the skill review / combined review prompts. The review prompts steer the background review agent toward actively updating the skill |
| `tests/run_agent/test_run_agent.py` | test | 6646 | 286K | Unit tests for run_agent.py (AIAgent). Tests cover pure functions, state/structure methods, and conversation loop pieces. The OpenAI client and tool l |
| `tests/run_agent/test_run_agent_codex_responses.py` | test | 2436 | 89K | symbols: def _no_codex_backoff, def _patch_agent_bootstrap, def _build_agent, def _build_copilot_agent |
| `tests/run_agent/test_run_agent_multimodal_prologue.py` | test | 104 | 5K | Regression tests for run_conversation's prologue handling of multimodal content. PR #5621 and earlier multimodal PRs hit an ``AttributeError`` in ``ru |
| `tests/run_agent/test_sequential_chats_live.py` | test | 137 | 5K | Live regression guardrail for the keepalive/transport bug class (#10933). AlexKucera reported on Discord (2026-04-16) that after ``chiper update`` pul |
| `tests/run_agent/test_session_id_env.py` | test | 61 | 2K | Test that CHIPER_SESSION_ID is exposed as an env var and ContextVar. |
| `tests/run_agent/test_session_meta_filtering.py` | test | 88 | 4K | Tests for session_meta filtering — issue #4715. Ensures that transcript-only session_meta messages never reach the chat-completions API, via both the  |
| `tests/run_agent/test_session_reset_fix.py` | test | 120 | 4K | Tests for session reset completeness (fixes #2635). /clear and /new must not carry stale state into the next session. Two fields were added after rese |
| `tests/run_agent/test_steer.py` | test | 324 | 13K | Tests for AIAgent.steer() — mid-run user message injection. /steer lets the user add a note to the agent's next tool result without interrupting the c |
| `tests/run_agent/test_stream_drop_logging.py` | test | 245 | 8K | Tests for richer stream-drop diagnostics in agent.log. When a subagent's stream drops mid-tool-call, the WARNING in agent.log must carry enough breadc |
| `tests/run_agent/test_stream_interrupt_retry.py` | test | 162 | 6K | Tests that /stop interrupts streaming retry loops immediately. When the agent is interrupted during a streaming API call, the outer poll loop closes t |
| `tests/run_agent/test_streaming.py` | test | 1659 | 61K | Tests for streaming token delivery infrastructure. Tests the unified streaming API call, delta callbacks, tool-call suppression, provider fallback, an |
| `tests/run_agent/test_streaming_tool_call_repair.py` | test | 115 | 5K | Tests for tool call argument repair in the streaming assembly path. The streaming path (run_agent._call_chat_completions) assembles tool call deltas i |
| `tests/run_agent/test_strict_api_validation.py` | test | 142 | 5K | Test validation error prevention for strict APIs (Fireworks, etc.) |
| `tests/run_agent/test_strip_reasoning_tags_cli.py` | test | 68 | 2K | Tests for cli.py::_strip_reasoning_tags — specifically the tool-call XML stripping added in openclaw/openclaw#67318 port. The CLI has its own copy of  |
| `tests/run_agent/test_switch_model_context.py` | test | 75 | 3K | Tests that switch_model does not inherit stale context_length overrides. |
| `tests/run_agent/test_switch_model_fallback_prune.py` | test | 104 | 3K | Regression test for TUI v2 blitz bug: explicit /model --provider switch silently fell back to the old primary provider on the next turn because the fa |
| `tests/run_agent/test_switch_model_rollback.py` | test | 204 | 8K | Regression test for #33175: switch_model() must roll back to the pre-swap state if the client rebuild raises. Before the fix, ``agent.model`` and ``ag |
| `tests/run_agent/test_thinking_only_sanitizer.py` | test | 281 | 12K | Tests for the thinking-only assistant message sanitizer. Covers _is_thinking_only_assistant() + _drop_thinking_only_and_merge_users() in run_agent.py. |
| `tests/run_agent/test_thinking_sig_recovery_persistence.py` | test | 93 | 3K | Regression tests for the thinking-block signature recovery. The recovery in ``agent/conversation_loop.py`` strips ``reasoning_details`` from ``api_mes |
| `tests/run_agent/test_tls_fd_recycle_corruption.py` | test | 452 | 16K | Regressions for issue #29507 — cross-thread close of the per-request OpenAI client could release a TLS socket FD whose integer was still cached in the |
| `tests/run_agent/test_token_persistence_non_cli.py` | test | 95 | 3K | symbols: def _mock_response, def _make_agent, def test_run_conversation_persists_tokens_for_telegram_sessions, def test_run_conversation_persists_toke |
| `tests/run_agent/test_tool_arg_coercion.py` | test | 410 | 16K | Tests for tool argument type coercion. When LLMs return tool call arguments, they frequently put numbers as strings ("42" instead of 42) and booleans  |
| `tests/run_agent/test_tool_call_args_sanitizer.py` | test | 165 | 5K | Tests for AIAgent._sanitize_tool_call_arguments. |
| `tests/run_agent/test_tool_call_guardrail_runtime.py` | test | 355 | 14K | Runtime tests for tool-call loop guardrails. |
| `tests/run_agent/test_tool_executor_contextvar_propagation.py` | test | 271 | 11K | Regression guard for PR #16660 (salvaged as PR #18027): ContextVar propagation into concurrent tool worker threads. Background ---------- Gateway adap |
| `tests/run_agent/test_tool_name_db_persistence.py` | test | 45 | 2K | Test that tool_name is correctly persisted to the session DB for tool-result messages. make_tool_result_message() sets tool_name on every tool-result  |
| `tests/run_agent/test_turn_completion_explainer.py` | test | 181 | 7K | Tests for the end-of-turn completion explainer (#34452). When a turn ends abnormally after tools (empty content after retries, a partial/truncated str |
| `tests/run_agent/test_unicode_ascii_codec.py` | test | 372 | 14K | Tests for UnicodeEncodeError recovery with ASCII codec. Covers the fix for issue #6843 — systems with ASCII locale (LANG=C) that can't encode non-ASCI |
| `tests/run_agent/test_vision_aware_preprocessing.py` | test | 209 | 9K | Tests for the vision-aware image preprocessing in run_agent.py. Covers: * ``_prepare_anthropic_messages_for_api`` — passes image parts through unchang |
| `tests/run_agent/test_vision_tool_messages.py` | test | 212 | 9K | Tests for proactive vision-tool-message downgrade (issue #41072). When a provider supports vision in user messages but rejects list-type tool message  |
| `tests/run_interrupt_test.py` | test | 147 | 5K | Run a real interrupt test with actual AIAgent + delegate child. Not a pytest test — runs directly as a script for live testing. |
| `tests/scripts/test_build_skills_index_health.py` | test | 99 | 4K | Invariants for scripts/build_skills_index.py's health-check guard. Regression context (June 2026): a GitHub API rate limit zeroed every api.github.com |
| `tests/scripts/test_release_acp_registry.py` | test | 113 | 4K | Tests for the ACP Registry version-lockstep bump in scripts/release.py. The official ACP Registry manifest must match ``pyproject.toml`` exactly — ``t |
| `tests/skills/test_chiper_dev_design_bundle.py` | test | 262 | 11K | Integration guard: the vendored chiper-dev design bundle must never ship half-way. The bundle is a vendored copy of `nextlevelbuilder/ui-ux-pro-max-sk |
| `tests/skills/test_darwinian_evolver_skill.py` | test | 102 | 3K | Smoke tests for the darwinian-evolver optional skill. We can't actually run the evolution loop in CI (it needs network + a paid LLM), so these tests v |
| `tests/skills/test_fetch_transcript.py` | test | 87 | 3K | Tests for skills/media/youtube-content/scripts/fetch_transcript.py (issue #22243). |
| `tests/skills/test_google_oauth_setup.py` | test | 447 | 18K | Regression tests for Google Workspace OAuth setup. These tests cover the headless/manual auth-code flow where the browser step and code exchange happe |
| `tests/skills/test_google_workspace_api.py` | test | 486 | 16K | Tests for Google Workspace gws bridge and CLI wrapper. |
| `tests/skills/test_google_workspace_credential_files.py` | test | 101 | 4K | Regression test: google-workspace SKILL.md must declare required_credential_files. PR #9931 accidentally removed the required_credential_files header, |
| `tests/skills/test_hyperliquid_skill.py` | test | 358 | 13K | symbols: def load_module, def test_normalize_perp_markets_extracts_change_and_volume, def test_normalize_dexs_includes_first_perp_dex_placeholder, def |
| `tests/skills/test_memento_cards.py` | test | 426 | 19K | Tests for optional-skills/productivity/memento-flashcards/scripts/memento_cards.py |
| `tests/skills/test_openclaw_migration.py` | test | 1109 | 38K | symbols: def load_module, def load_skills_guard, def test_extract_markdown_entries_promotes_heading_context, def test_merge_entries_respects_limit_and |
| `tests/skills/test_openclaw_migration_hardening.py` | test | 391 | 15K | Tests for the OpenClaw→Chiper migration hardening features. Covers the changes in the "claw migrate hardening" PR: - secret redaction (engine-level, a |
| `tests/skills/test_telephony_skill.py` | test | 228 | 7K | symbols: def load_module, def test_save_twilio_writes_env_and_state, def test_upsert_env_updates_existing_values, def test_messages_after_checkpoint_r |
| `tests/skills/test_xurl_article_ingestion_docs.py` | test | 29 | 882B | symbols: def test_xurl_article_ingestion_uses_raw_api_mode |
| `tests/skills/test_youtube_quiz.py` | test | 127 | 5K | Tests for optional-skills/productivity/memento-flashcards/scripts/youtube_quiz.py |
| `tests/stress/README.md` | docs | 41 | 2K | Stress / battle-test suite |
| `tests/stress/_fake_worker.py` | test | 49 | 1K | Fake worker process that exercises the real subprocess contract. Reads CHIPER_KANBAN_TASK from env, heartbeats periodically, does short work, complete |
| `tests/stress/conftest.py` | test | 37 | 1K | pytest config for the stress/ subdirectory. These tests are slow (30s+), spawn subprocesses, and are not run by default. Enable via `pytest --run-stre |
| `tests/stress/test_atypical_scenarios.py` | test | 1059 | 39K | Atypical user scenarios and configurations. Exercises the kernel against user inputs and environments that the normal tests assume away: - Data: unico |
| `tests/stress/test_benchmarks.py` | test | 221 | 7K | Scale benchmarks for the Kanban kernel. Measures: - dispatch_once latency at 100, 1000, 10000 tasks - recompute_ready latency at 100, 1000, 10000 todo |
| `tests/stress/test_concurrency.py` | test | 301 | 10K | Multi-process concurrency stress test for the Kanban kernel. 5 worker processes race for claims on a shared DB with 100 tasks. Each worker loops: clai |
| `tests/stress/test_concurrency_mixed.py` | test | 350 | 12K | Harder concurrency stress: mixed operations + larger scale. Scales to 500 tasks, 10 workers, 60s runtime. Each worker randomly: - claims + completes ( |
| `tests/stress/test_concurrency_parent_gate.py` | test | 183 | 6K | Stress test for parent-completion invariant at the claim gate. Simulates the create-then-link race described in RCA t_a6acd07d: Thread A: repeatedly i |
| `tests/stress/test_concurrency_reclaim_race.py` | test | 241 | 8K | Target the reclaim race specifically. Workers claim tasks with a 1s TTL but sleep 2s before completing. The reclaimer runs every 200ms. Scenario: work |
| `tests/stress/test_property_fuzzing.py` | test | 282 | 10K | Randomized property testing for the Kanban kernel. Generates 1000 random operation sequences, each 20-50 ops, on small task graphs. After each step, c |
| `tests/stress/test_subprocess_e2e.py` | test | 228 | 8K | E2E: dispatcher spawns real Python subprocess workers. This validates the IPC + lifecycle story that mocks can't: - spawn_fn returns a real PID - the  |
| `tests/test_account_usage.py` | test | 203 | 6K | symbols: class _Response, class _Client, class _RoutingClient, def test_fetch_account_usage_codex |
| `tests/test_assistant_ui_tap_compat.py` | test | 141 | 5K | Invariant: the @assistant-ui dependency cluster agrees on one tap version. The Chiper desktop app (``apps/desktop``) is built from source on every ins |
| `tests/test_atomic_replace_symlinks.py` | test | 271 | 9K | Regression tests for GitHub #16743 — atomic writes must preserve symlinks. ``os.replace(tmp, target)`` replaces whatever exists at ``target`` — includ |
| `tests/test_base_url_hostname.py` | test | 160 | 7K | Targeted tests for ``utils.base_url_hostname`` and ``base_url_host_matches``. These helpers are used across provider routing, auxiliary client, setup  |
| `tests/test_batch_runner_checkpoint.py` | test | 250 | 9K | Tests for batch_runner checkpoint behavior — incremental writes, resume, atomicity. |
| `tests/test_bitwarden_secrets.py` | test | 882 | 29K | Hermetic tests for the Bitwarden Secrets Manager integration. We never hit GitHub or Bitwarden in tests — subprocess + urllib are mocked so the suite  |
| `tests/test_chiper_bootstrap.py` | test | 313 | 12K | Tests for chiper_bootstrap — Windows UTF-8 stdio shim. The bootstrap module is imported at the top of every Chiper entry point (chiper, chiper-agent,  |
| `tests/test_chiper_constants.py` | test | 354 | 15K | Tests for chiper_constants module. |
| `tests/test_chiper_home_profile_warning.py` | test | 116 | 4K | Tests for get_chiper_home() profile-mode fallback warning. Regression test for https://github.com/iamtubasya/chiper-agent.git/issues/18594. When CHIPE |
| `tests/test_chiper_logging.py` | test | 1077 | 40K | Tests for chiper_logging — centralized logging setup. |
| `tests/test_chiper_state.py` | test | 4160 | 173K | Tests for chiper_state.py — SessionDB SQLite CRUD, FTS5 search, export. |
| `tests/test_chiper_state_compression_locks.py` | test | 149 | 5K | Tests for ``SessionDB`` compression-lock primitives. These cover the atomic per-session lock that prevents two compression paths from racing on the sa |
| `tests/test_chiper_state_wal_fallback.py` | test | 369 | 15K | Tests for the WAL→DELETE journal-mode fallback on NFS / SMB / FUSE. When ``PRAGMA journal_mode=WAL`` raises ``OperationalError("locking protocol")`` ( |
| `tests/test_cli_file_drop.py` | test | 194 | 7K | Tests for _detect_file_drop — file path detection that prevents dragged/pasted absolute paths from being mistaken for slash commands. |
| `tests/test_cli_manual_compress.py` | test | 58 | 2K | symbols: class DummyAgent, def test_manual_compress_does_not_pass_cached_system_prompt |
| `tests/test_cli_skin_integration.py` | test | 143 | 5K | symbols: def _make_cli_stub, class TestCliSkinPromptIntegration, class TestCompactBannerSkinIntegration, class TestAnsiRichTextHelper |
| `tests/test_ctx_halving_fix.py` | test | 362 | 15K | Tests for the context-halving bugfix. Background ---------- When the API returns "max_tokens too large given prompt" (input is fine, but input_tokens  |
| `tests/test_dashboard_sidecar_close_on_disconnect.py` | test | 25 | 1K | symbols: def test_sidecar_session_create_requests_close_on_disconnect, def test_sidecar_session_create_scopes_profile |
| `tests/test_desktop_electron_pin.py` | test | 135 | 6K | Regression: the desktop Electron dependency must be an exact, consistent pin. The Windows desktop install failed at "Building desktop app" because Ele |
| `tests/test_desktop_mac_entitlements.py` | test | 76 | 3K | Regression for #37718: macOS microphone entitlement must be inherited. Chiper Desktop signs with ``hardenedRuntime: true`` and points electron-builder |
| `tests/test_dispatch_session_id.py` | test | 75 | 3K | Tests that handle_function_call forwards session_id into registry.dispatch. |
| `tests/test_docker_home_override_scripts.py` | test | 91 | 4K | Regression tests for Docker HOME overrides under s6/with-contenv. |
| `tests/test_docker_stage2_browser_discovery.py` | test | 19 | 753B | Regression tests for Docker stage2 browser executable discovery. |
| `tests/test_dockerfile_tini_compat_shim.py` | test | 49 | 2K | Regression test for #34192 — Dockerfile must keep the tini compat shim for orchestration templates that still reference /usr/bin/tini. This is a docum |
| `tests/test_empty_model_fallback.py` | test | 159 | 7K | Tests for empty model fallback — when provider is configured but model is missing. |
| `tests/test_empty_session_hygiene.py` | test | 161 | 6K | Tests for empty-session hygiene — gemini-cli#27770 port. Starting the CLI and immediately quitting (or rotating sessions with /new) used to leave empt |
| `tests/test_env_loader_secret_sources.py` | test | 175 | 6K | Tests for the secret-source tracking in ``chiper_cli.env_loader``. These cover the small public surface that lets `chiper model` / `chiper setup` labe |
| `tests/test_evidence_store.py` | test | 184 | 6K | symbols: def test_evidence_store_init, def test_evidence_store_add, def test_evidence_store_add_persists, def test_evidence_store_sequential_ids |
| `tests/test_gateway_streaming_nested_config.py` | test | 43 | 2K | Regression test for #25676 — nested gateway.streaming config must be loaded. |
| `tests/test_get_tool_definitions_cache_isolation.py` | test | 115 | 5K | Regression tests for issue #17335. The ``quiet_mode=True`` fast path in :func:`model_tools.get_tool_definitions` memoizes results to avoid re-walking  |
| `tests/test_honcho_client_concurrency.py` | test | 109 | 3K | Concurrency test for get_honcho_client() — the TOCTOU race fix (#24759). Proves the Honcho client is constructed exactly once even when many threads r |
| `tests/test_honcho_client_config.py` | test | 127 | 5K | Tests for Honcho client configuration. |
| `tests/test_honcho_session_context.py` | test | 95 | 3K | Tests for Honcho session context peer resolution. |
| `tests/test_honcho_startup_fail_open.py` | test | 357 | 12K | Regression tests for Honcho startup fail-open behavior. |
| `tests/test_install_no_initial_commit.py` | test | 136 | 5K | Regression for #40998: installer fails on an interrupted prior clone. A previous clone that died before its first commit leaves ``$INSTALL_DIR/.git``  |
| `tests/test_install_ps1_native_stderr_eap.py` | test | 94 | 4K | Regression tests for #48352: Windows PowerShell 5.1 native stderr. PowerShell 5.1 turns stderr from native commands into ``NativeCommandError`` record |
| `tests/test_install_ps1_uv_powershell_host.py` | test | 77 | 3K | Regression: the Windows installer must not spawn a bare ``powershell``. A user on Windows reported the installer getting stuck; running ``irm https:// |
| `tests/test_install_sh_browser_install.py` | test | 60 | 2K | Regression tests for install.sh browser setup. Browser automation is optional. The installer should not leave Chiper half-installed just because Playw |
| `tests/test_install_sh_install_method_stamp.py` | test | 40 | 2K | Contract test: install.sh stamps the install method next to the code tree ($INSTALL_DIR), not into the shared $CHIPER_HOME. Background (shared-$CHIPER |
| `tests/test_install_sh_node_global_prefix.py` | test | 55 | 3K | Regression tests for the Chiper-managed Node's npm global prefix. When the installer falls back to a bundled Node under ``$CHIPER_HOME/node``, npm's d |
| `tests/test_install_sh_pythonpath_sanitization.py` | test | 30 | 1K | Regression tests for install.sh Python environment sanitization. When install.sh is launched from another Python-driven tool session, inherited PYTHON |
| `tests/test_install_sh_root_fhs_uv_python_path.py` | test | 59 | 3K | Regression test for install.sh root-mode uv Python install path. When installing as root with the FHS layout (INSTALL_DIR=/usr/local/lib/...), ``uv py |
| `tests/test_install_sh_setup_wizard_tty_probe.py` | test | 91 | 4K | Regression for #16746: install.sh /dev/tty gates must actually open /dev/tty. In a Docker build, ``/dev/tty`` exists as a device node (so a bare ``-e` |
| `tests/test_install_sh_symlink_stomp.py` | test | 122 | 5K | Regression for #21454: re-running install.sh on a symlinked prior install. Older versions of ``install.sh`` created ``$command_link_dir/chiper`` as a  |
| `tests/test_install_sh_termux_network_prereqs.py` | test | 22 | 824B | Regression tests for Termux network prerequisite handling in install.sh. |
| `tests/test_install_unmerged_index.py` | test | 143 | 5K | Regression: installer fails when the existing checkout has an unmerged index. A previously interrupted update can leave ``$INSTALL_DIR`` with unmerged |
| `tests/test_ipv4_preference.py` | test | 112 | 4K | Tests for network.force_ipv4 — the socket.getaddrinfo monkey-patch. |
| `tests/test_lazy_session_regressions.py` | test | 606 | 23K | Reproduction tests for #18370 fallout: lazy session creation regressions. Tests cover: 1. Bug #20001 — _finalize_session() uses stale session_key afte |
| `tests/test_lint_config.py` | test | 114 | 4K | Tests for ruff lint config — guards against accidental rule removal. PLW1514 (unspecified-encoding) was enabled after a debug session on Windows turne |
| `tests/test_live_system_guard_self_test.py` | test | 295 | 11K | Self-test for the live-system guard fixture in tests/conftest.py. This file is the canary. If anyone removes a guard or weakens it, these tests fail.  |
| `tests/test_mcp_serve.py` | test | 1238 | 48K | Tests for mcp_serve — Chiper MCP server. Three layers of tests: 1. Unit tests — helpers, content extraction, attachment parsing 2. EventBridge tests — |
| `tests/test_mini_swe_runner.py` | test | 60 | 2K | symbols: def test_run_task_kimi_omits_temperature, def test_run_task_public_moonshot_kimi_k2_5_omits_temperature |
| `tests/test_minimax_model_validation.py` | test | 130 | 6K | Tests for MiniMax model validation via static catalog (issues #12611, #12460, #12399, #12547). MiniMax and MiniMax-CN providers don't expose /v1/model |
| `tests/test_minimax_oauth.py` | test | 839 | 31K | Tests for MiniMax OAuth provider (chiper_cli/auth.py). Covers: - PKCE pair generation (S256 challenge) - _minimax_request_user_code happy path and sta |
| `tests/test_minisweagent_path.py` | test | 2 | 91B |  |
| `tests/test_model_forces_max_completion_tokens.py` | test | 137 | 5K | Targeted tests for ``utils.model_forces_max_completion_tokens``. This helper decides whether a given model name requires the newer ``max_completion_to |
| `tests/test_model_picker_scroll.py` | test | 117 | 5K | Tests for the scrolling viewport logic in _curses_prompt_choice (issue #5755). The "More providers" submenu has 13 entries (11 extended + custom + can |
| `tests/test_model_tools.py` | test | 459 | 19K | Tests for model_tools.py — function call dispatch, agent-loop interception, legacy toolsets. |
| `tests/test_model_tools_async_bridge.py` | test | 447 | 17K | Regression tests for the _run_async() event-loop lifecycle. These tests verify the fix for GitHub issue #2104: "Event loop is closed" after vision_ana |
| `tests/test_ollama_num_ctx.py` | test | 134 | 6K | Tests for Ollama num_ctx context length detection and injection. Covers: agent/model_metadata.py — query_ollama_num_ctx() run_agent.py — _ollama_num_c |
| `tests/test_output_cap_parsing.py` | test | 64 | 3K | symbols: class TestParseOpenRouterOutputCap, class TestParseCharBasedOutputCap |
| `tests/test_package_json_lazy_deps.py` | test | 85 | 4K | Invariants for what is eager vs lazy in the root ``package.json``. The root ``package.json`` is installed by ``chiper update`` on every user, includin |
| `tests/test_packaging_metadata.py` | test | 267 | 12K | symbols: def _distribution_name, def _packages_find_include, def test_every_on_disk_subpackage_is_covered_by_packages_find, def test_packaging_declare |
| `tests/test_plugin_skills.py` | test | 387 | 14K | Tests for namespaced plugin skill registration and resolution. Covers: - agent/skill_utils namespace helpers - chiper_cli/plugins register_skill API + |
| `tests/test_plugin_utils.py` | test | 159 | 4K | Tests for plugins/plugin_utils.py — thread-safe lazy singleton helpers. These exercise the actual concurrency guarantee with real threads (not mocks): |
| `tests/test_process_loop_event_loop_warning.py` | test | 130 | 4K | Tests for the process_loop RuntimeWarning fix -- issue #19285. In Python 3.10+, calling asyncio.get_event_loop() from a non-main thread that has no cu |
| `tests/test_project_metadata.py` | test | 253 | 10K | Regression tests for packaging metadata in pyproject.toml. |
| `tests/test_retry_utils.py` | test | 117 | 4K | Tests for agent.retry_utils jittered backoff. |
| `tests/test_run_tests_parallel.py` | test | 187 | 7K | Verify scripts/run_tests_parallel.py kills test-spawned grandchildren. Setup ----- A test in this file spawns a long-lived Python grandchild that writ |
| `tests/test_sanitize_tool_error.py` | test | 137 | 5K | Tests for `_sanitize_tool_error` in model_tools. Ported from ironclaw#1639 — defense-in-depth on tool exception strings before they enter the model's  |
| `tests/test_slash_worker_watchdog.py` | test | 21 | 694B | symbols: def test_is_orphaned_true_when_ppid_changes, def test_is_orphaned_true_when_parent_create_time_mismatch, def test_is_orphaned_false_when_pare |
| `tests/test_sql_injection.py` | test | 43 | 1K | Tests that verify SQL injection mitigations in insights and state modules. |
| `tests/test_state_db_malformed_repair.py` | test | 244 | 9K | Recovery from a malformed state.db schema (duplicate sqlite_master rows). This is the corruption class behind the user-reported symptom where Desktop  |
| `tests/test_subprocess_home_isolation.py` | test | 384 | 15K | Tests for subprocess HOME handling in profile mode. Chiper state stays profile-scoped through CHIPER_HOME. Host subprocesses should keep the user's re |
| `tests/test_termux_all_extra_compat.py` | test | 23 | 981B | Regression coverage for the Termux broad install profile. |
| `tests/test_timezone.py` | test | 385 | 15K | Tests for timezone support (chiper_time module + integration points). Covers: - Valid timezone applies correctly - Invalid timezone falls back safely  |
| `tests/test_toolset_distributions.py` | test | 102 | 4K | Tests for toolset_distributions.py — distribution CRUD, sampling, validation. |
| `tests/test_toolsets.py` | test | 255 | 9K | Tests for toolsets.py — toolset resolution, validation, and composition. |
| `tests/test_trajectory_compressor.py` | test | 630 | 23K | Tests for trajectory_compressor.py — config, metrics, and compression logic. |
| `tests/test_trajectory_compressor_async.py` | test | 201 | 8K | Tests for trajectory_compressor AsyncOpenAI event loop binding. The AsyncOpenAI client was created once at __init__ time and stored as an instance att |
| `tests/test_transform_llm_output_hook.py` | test | 159 | 5K | Tests for the ``transform_llm_output`` plugin hook. The hook fires inside ``AIAgent.run_conversation`` once the tool-calling loop has produced a final |
| `tests/test_transform_tool_result_hook.py` | test | 195 | 6K | Tests for the ``transform_tool_result`` plugin hook wired into ``model_tools.handle_function_call``. Mirrors the ``transform_terminal_output`` hook te |
| `tests/test_tui_gateway_server.py` | test | 7800 | 271K | symbols: def test_session_create_rejects_at_active_session_limit, def test_session_context_uses_session_cwd, def test_handoff_fail_marks_only_inflight |
| `tests/test_tui_gateway_ws.py` | test | 128 | 4K | symbols: def _run_disconnect, def test_ws_disconnect_reaps_flagged_session_and_closes_worker, def test_ws_disconnect_preserves_and_repoints_reconnecta |
| `tests/test_tui_mcp_late_refresh.py` | test | 167 | 6K | Tests for the TUI gateway's late MCP tool-snapshot refresh. When an MCP server connects slower than the bounded wait in ``_make_agent``, the agent is  |
| `tests/test_utils_truthy_values.py` | test | 29 | 952B | Tests for shared truthy-value helpers. |
| `tests/test_web_server.py` | test | 77 | 2K | Test that start_server configures ws-ping keepalive. The server now uses uvicorn.Server directly (not uvicorn.run) so we stub Config + Server + asynci |
| `tests/test_wheel_locales_e2e.py` | test | 137 | 5K | End-to-end: a built wheel, installed without a source tree, must resolve i18n catalogs and render human strings — not raw key paths. This is the test  |
| `tests/test_yuanbao_integration.py` | test | 413 | 15K | test_yuanbao_integration.py - Yuanbao 模块集成测试 验证各模块能正确组装和交互： - YuanbaoAdapter 初始化 - Config / Platform 枚举 - get_connected_platforms 逻辑 - Proto 编解码 round |
| `tests/test_yuanbao_markdown.py` | test | 324 | 13K | test_yuanbao_markdown.py - Unit tests for yuanbao_markdown.py Run (no pytest needed): cd /root/.openclaw/workspace/chiper-agent python3 tests/test_yua |
| `tests/test_yuanbao_pipeline.py` | test | 1384 | 49K | test_yuanbao_pipeline.py - Unit tests for the inbound middleware pipeline. Tests cover: 1. InboundPipeline engine (use, use_before, use_after, remove, |
| `tests/test_yuanbao_proto.py` | test | 649 | 23K | test_yuanbao_proto.py - yuanbao_proto 单元测试 测试覆盖： 1. varint 编解码 round-trip 2. conn 层 encode/decode round-trip 3. biz 层 encode/decode round-trip 4. deco |
| `tests/test_yuanbao_shutdown.py` | test | 117 | 3K | test_yuanbao_shutdown.py - Yuanbao adapter shutdown teardown timing. Regression coverage for #40383: a non-responsive Yuanbao WS server must not stall |
| `tests/tools/__init__.py` | test | 0 | 0B |  |
| `tests/tools/conftest.py` | test | 94 | 4K | Shared fixtures for tests/tools/ web-provider tests. Per-file subprocess isolation means each test file gets a fresh interpreter, so module-level stat |
| `tests/tools/test_accretion_caps.py` | test | 202 | 8K | Accretion caps for _read_tracker (file_tools) and _completion_consumed (process_registry). Both structures are process-lifetime singletons that previo |
| `tests/tools/test_ansi_strip.py` | test | 168 | 5K | Comprehensive tests for ANSI escape sequence stripping (ECMA-48). The strip_ansi function in tools/ansi_strip.py is the source-level fix for ANSI code |
| `tests/tools/test_approval.py` | test | 1739 | 68K | Tests for the dangerous command approval module. |
| `tests/tools/test_approval_heartbeat.py` | test | 60 | 2K | Tests for the activity-heartbeat behavior of the blocking gateway approval wait. Regression test for false gateway inactivity timeouts firing while th |
| `tests/tools/test_approval_plugin_hooks.py` | test | 152 | 6K | Tests for pre_approval_request / post_approval_response plugin hooks. These hooks fire in tools/approval.py::check_all_command_guards whenever a dange |
| `tests/tools/test_async_delegation.py` | test | 473 | 16K | Tests for async (background) delegation — tools/async_delegation.py. Covers the dispatch handle, non-blocking behavior, completion-event delivery onto |
| `tests/tools/test_base_environment.py` | test | 196 | 6K | Tests for BaseEnvironment unified execution model. Tests _wrap_command(), _extract_cwd_from_output(), _embed_stdin_heredoc(), init_session() failure h |
| `tests/tools/test_blueprints.py` | test | 188 | 6K | Tests for the blueprints layer (skill frontmatter <-> cron automation bridge). A blueprint is a skill with a metadata.chiper.blueprint block. These ve |
| `tests/tools/test_browser_camofox.py` | test | 428 | 19K | Tests for the Camofox browser backend. |
| `tests/tools/test_browser_camofox_persistence.py` | test | 401 | 16K | Persistence tests for the Camofox browser backend. Tests that managed persistence uses stable identity while default mode uses random identity. Camofo |
| `tests/tools/test_browser_camofox_state.py` | test | 62 | 2K | Tests for Chiper-managed Camofox state helpers. |
| `tests/tools/test_browser_cdp_override.py` | test | 118 | 5K | symbols: class TestResolveCdpOverride, class TestGetCdpOverride |
| `tests/tools/test_browser_cdp_tool.py` | test | 411 | 14K | Unit tests for browser_cdp tool. Uses a tiny in-process ``websockets`` server to simulate a CDP endpoint — gives real protocol coverage (connect, send |
| `tests/tools/test_browser_chromium_check.py` | test | 119 | 5K | Tests for Chromium-presence detection in browser_tool. Regression guard for the "browser tool advertised but Chromium missing" class of bug — where `` |
| `tests/tools/test_browser_cleanup.py` | test | 140 | 6K | Regression tests for browser session cleanup and screenshot recovery. |
| `tests/tools/test_browser_cloud_fallback.py` | test | 166 | 7K | Tests for cloud browser provider runtime fallback to local Chromium. Covers the fallback logic in _get_session_info() when a cloud provider is configu |
| `tests/tools/test_browser_cloud_provider_cache.py` | test | 125 | 5K | Tests for ``_get_cloud_provider()`` caching policy. Regression coverage for issue #22324: a transient ``None`` from the resolver must not be cached fo |
| `tests/tools/test_browser_console.py` | test | 429 | 17K | Tests for browser_console tool and browser_vision annotate param. |
| `tests/tools/test_browser_content_none_guard.py` | test | 108 | 5K | Tests for None guard on browser_tool LLM response content. browser_tool.py has two call sites that access response.choices[0].message.content without  |
| `tests/tools/test_browser_eval_supervisor_path.py` | test | 477 | 17K | Unit tests for the supervisor-WS fast path in browser_console / _browser_eval. These exercise the dispatch logic in ``tools.browser_tool._browser_eval |
| `tests/tools/test_browser_hardening.py` | test | 301 | 12K | Tests for browser_tool.py hardening: caching, security, thread safety, truncation. |
| `tests/tools/test_browser_homebrew_paths.py` | test | 513 | 21K | Tests for macOS Homebrew PATH discovery in browser_tool.py. |
| `tests/tools/test_browser_hybrid_routing.py` | test | 248 | 11K | Tests for hybrid browser-backend routing (LAN/localhost auto-local). When a cloud browser provider (Browserbase / Browser-Use / Firecrawl) is configur |
| `tests/tools/test_browser_lightpanda.py` | test | 636 | 29K | Tests for Lightpanda engine support in browser_tool.py. |
| `tests/tools/test_browser_orphan_reaper.py` | test | 407 | 15K | Tests for _reap_orphaned_browser_sessions() — kills orphaned agent-browser daemons whose Python parent exited without cleaning up. |
| `tests/tools/test_browser_secret_exfil.py` | test | 261 | 10K | Tests for secret exfiltration prevention in browser and web tools. |
| `tests/tools/test_browser_ssrf_local.py` | test | 337 | 14K | Tests that browser_navigate SSRF checks respect local-backend mode and the allow_private_urls setting. Local backends (Camofox, headless Chromium with |
| `tests/tools/test_browser_supervisor.py` | test | 668 | 25K | Integration tests for tools.browser_supervisor. Exercises the supervisor end-to-end against a real local Chrome (``--remote-debugging-port``). Skipped |
| `tests/tools/test_browser_supervisor_healthcheck.py` | test | 167 | 6K | Unit tests for _SupervisorRegistry cache-hit healthcheck. Verifies that get_or_start() does NOT return a cached supervisor whose thread has exited or  |
| `tests/tools/test_budget_config.py` | test | 176 | 6K | Unit tests for tools/budget_config.py. Covers default values, resolve_threshold() priority chain (pinned > tool_overrides > registry > default), immut |
| `tests/tools/test_checkpoint_manager.py` | test | 1051 | 40K | Tests for tools/checkpoint_manager.py — CheckpointManager (v2 single-store). |
| `tests/tools/test_clarify_gateway.py` | test | 226 | 8K | Tests for the gateway-side clarify primitive (tools/clarify_gateway.py). The clarify tool needs to ask the user a question and block the agent thread  |
| `tests/tools/test_clarify_tool.py` | test | 194 | 7K | Tests for tools/clarify_tool.py - Interactive clarifying questions. |
| `tests/tools/test_clipboard.py` | test | 1146 | 51K | Tests for clipboard image paste — clipboard extraction, multimodal conversion, and CLI integration. Coverage: chiper_cli/clipboard.py — platform-speci |
| `tests/tools/test_code_execution.py` | test | 969 | 40K | Tests for the code execution sandbox (programmatic tool calling). These tests monkeypatch handle_function_call so they don't require API keys or a run |
| `tests/tools/test_code_execution_modes.py` | test | 483 | 21K | Tests for execute_code's strict / project execution modes. The mode switch controls two things: - working directory: staging tmpdir (strict) vs sessio |
| `tests/tools/test_code_execution_windows_env.py` | test | 709 | 31K | Tests for execute_code env scrubbing on Windows. On Windows the child process needs a small set of OS-essential env vars (SYSTEMROOT, WINDIR, COMSPEC, |
| `tests/tools/test_command_guards.py` | test | 419 | 17K | Tests for check_all_command_guards() — combined tirith + dangerous command guard. |
| `tests/tools/test_computer_use.py` | test | 1529 | 63K | Tests for the computer_use toolset (cua-driver backend, universal schema). |
| `tests/tools/test_computer_use_capture_routing.py` | test | 462 | 18K | End-to-end regression for #24015 — capture routing via auxiliary.vision. When ``computer_use(action='capture', mode='som'/'vision')`` returns a screen |
| `tests/tools/test_computer_use_vision_routing.py` | test | 296 | 13K | Unit tests for tools.computer_use.vision_routing. Cover the small ``should_route_capture_to_aux_vision`` policy helper that decides whether a captured |
| `tests/tools/test_config_null_guard.py` | test | 110 | 5K | Tests for config.get() null-coalescing in tool configuration. YAML ``null`` values (or ``~``) for a present key make ``dict.get(key, default)`` return |
| `tests/tools/test_credential_files.py` | test | 522 | 20K | Tests for credential file passthrough and skills directory mounting. |
| `tests/tools/test_credential_pool_env_fallback.py` | test | 197 | 8K | Tests for credential_pool .env fallback and auth credential_pool lookup. Covers the fix from #15914 / PR #15920: - _seed_from_env reads API keys from  |
| `tests/tools/test_cron_approval_mode.py` | test | 350 | 17K | Tests for approvals.cron_mode — configurable approval behavior for cron jobs. |
| `tests/tools/test_cron_prompt_injection.py` | test | 48 | 2K | Regression tests for cron prompt injection scanner bypass. The original regex `ignore\s+(previous/all/above/prior)\s+instructions` only allowed ONE wo |
| `tests/tools/test_cronjob_tools.py` | test | 505 | 20K | Tests for tools/cronjob_tools.py — prompt scanning, schedule/list/remove dispatchers. |
| `tests/tools/test_cross_profile_guard.py` | test | 258 | 11K | Tests for the cross-profile soft guard wired into write_file / patch / skill_manage. The classifier is tested in tests/agent/test_file_safety_cross_pr |
| `tests/tools/test_daytona_environment.py` | test | 415 | 16K | Unit tests for the Daytona cloud sandbox environment backend. |
| `tests/tools/test_debug_helpers.py` | test | 117 | 4K | Tests for tools/debug_helpers.py — DebugSession class. |
| `tests/tools/test_delegate.py` | test | 2799 | 118K | Tests for the subagent delegation tool. Uses mock AIAgent instances to test the delegation logic without requiring API keys or real LLM calls. Run wit |
| `tests/tools/test_delegate_composite_toolsets.py` | test | 45 | 2K | Tests for composite toolset expansion in delegate_task intersection. |
| `tests/tools/test_delegate_subagent_timeout_diagnostic.py` | test | 284 | 11K | Regression tests for subagent timeout diagnostic dump (issue #14726). When delegate_task's child subagent times out without having made any API call,  |
| `tests/tools/test_delegate_toolset_scope.py` | test | 65 | 3K | Tests for delegate_tool toolset scoping. Verifies that subagents cannot gain tools that the parent does not have. The LLM controls the `toolsets` para |
| `tests/tools/test_discord_tool.py` | test | 1142 | 49K | Tests for the Discord server introspection and management tool. |
| `tests/tools/test_docker_config_migrate.py` | test | 134 | 4K | symbols: def _run_migration, def test_docker_config_migrate_backs_up_and_migrates_legacy_config, def test_docker_config_migrate_backs_up_and_migrates_ |
| `tests/tools/test_docker_environment.py` | test | 1836 | 75K | symbols: def _mock_subprocess_run, def _make_dummy_env, def test_ensure_docker_available_logs_and_raises_when_not_found, def test_ensure_docker_availa |
| `tests/tools/test_docker_find.py` | test | 104 | 4K | Tests for tools.environments.docker.find_docker — Docker CLI discovery. |
| `tests/tools/test_docker_orphan_reaper_integration.py` | test | 139 | 5K | Integration tests for the docker orphan-reaper wiring in terminal_tool. The reaper itself is unit-tested in tests/tools/test_docker_environment.py und |
| `tests/tools/test_dockerfile_immutable_install.py` | test | 86 | 3K | Contract tests for the Docker image's immutable /opt/chiper install tree. |
| `tests/tools/test_dockerfile_node_modules_perms.py` | test | 22 | 872B | Contract test: Docker TUI must not require writable node_modules. Older images made /opt/chiper/ui-tui and /opt/chiper/node_modules writable so a runt |
| `tests/tools/test_dockerfile_pid1_reaping.py` | test | 246 | 10K | Contract tests for the container Dockerfile. These tests assert invariants about how the Dockerfile composes its runtime — they deliberately avoid sna |
| `tests/tools/test_env_passthrough.py` | test | 230 | 9K | Tests for tools.env_passthrough — skill and config env var passthrough. |
| `tests/tools/test_env_probe.py` | test | 157 | 7K | Tests for tools/env_probe.py — local Python toolchain probe. |
| `tests/tools/test_execute_code_approval_cluster.py` | test | 396 | 16K | Regression tests for the execute_code approval-bypass cluster. Covers the canonical fix for issues #4146, #27303, #30882, #33057: 1. tools.thread_cont |
| `tests/tools/test_feishu_tools.py` | test | 62 | 2K | Tests for feishu_doc_tool and feishu_drive_tool — registration and schema validation. |
| `tests/tools/test_file_operations.py` | test | 850 | 35K | Tests for tools/file_operations.py — deny list, result dataclasses, helpers. |
| `tests/tools/test_file_operations_edge_cases.py` | test | 384 | 16K | Tests for edge cases in tools/file_operations.py. Covers: - ``_is_likely_binary()`` content-analysis branch (dead-code removal regression guard) - ``_ |
| `tests/tools/test_file_ops_cwd_tracking.py` | test | 175 | 7K | Regression tests for cwd-staleness in ShellFileOperations. The bug: ShellFileOperations captured the terminal env's cwd at __init__ time and used that |
| `tests/tools/test_file_read_guards.py` | test | 839 | 34K | Tests for read_file_tool safety guards: device-path blocking, character-count limits, file deduplication, and dedup reset on context compression. Run  |
| `tests/tools/test_file_staleness.py` | test | 296 | 10K | Tests for file staleness detection in write_file and patch. When a file is modified externally between the agent's read and write, the write should in |
| `tests/tools/test_file_state_registry.py` | test | 287 | 10K | Tests for the cross-agent FileStateRegistry (tools/file_state.py). Covers the three layers added for safe concurrent subagent file edits: 1. Cross-age |
| `tests/tools/test_file_sync.py` | test | 311 | 10K | Tests for FileSyncManager — mtime tracking, deletion detection, transactional rollback. |
| `tests/tools/test_file_sync_back.py` | test | 473 | 17K | Tests for FileSyncManager.sync_back() — pull remote changes to host. |
| `tests/tools/test_file_sync_perf.py` | test | 127 | 5K | Reproducible perf benchmark for file sync overhead. Measures actual env.execute() wall-clock time, no LLM in the loop. Run with: uv run pytest tests/t |
| `tests/tools/test_file_tools.py` | test | 488 | 21K | Tests for the file tools module (schema, handler wiring, error paths). Tests verify tool schemas, handler dispatch, validation logic, and error handli |
| `tests/tools/test_file_tools_container_config.py` | test | 85 | 4K | Tests for docker container_config key propagation in file_tools. |
| `tests/tools/test_file_tools_cwd_resolution.py` | test | 316 | 13K | Regression tests for file-tool path resolution base correctness. The bug (observed in a worktree dev session, May 2026): when the resolution base for  |
| `tests/tools/test_file_tools_live.py` | test | 454 | 18K | Live integration tests for file operations and terminal tools. These tests run REAL commands through the LocalEnvironment -- no mocks. They verify tha |
| `tests/tools/test_file_write_safety.py` | test | 283 | 12K | Tests for file write safety and CHIPER_WRITE_SAFE_ROOT sandboxing. Based on PR #1085 by ismoilh (salvaged). |
| `tests/tools/test_force_dangerous_override.py` | test | 81 | 3K | Regression tests for skills guard policy precedence. Official/builtin skills should follow the INSTALL_POLICY table even when their scan verdict is da |
| `tests/tools/test_fuzzy_match.py` | test | 546 | 23K | Tests for the fuzzy matching module. |
| `tests/tools/test_gateway_cwd_contract.py` | test | 69 | 2K | Tool-surface cwd contract tests for gateway workspaces. These cover the platform-neutral part of #29265: once the gateway has resolved ``TERMINAL_CWD` |
| `tests/tools/test_hardline_blocklist.py` | test | 376 | 13K | Tests for the unconditional hardline command blocklist. The hardline list is a floor below yolo: a small set of commands so catastrophic they should n |
| `tests/tools/test_heartbeat_stale_thresholds.py` | test | 34 | 2K | Tests for delegate heartbeat stale threshold configuration. |
| `tests/tools/test_hidden_dir_filter.py` | test | 94 | 4K | Tests for the hidden directory filter in skills listing. Regression test: the original filter used hardcoded forward-slash strings like '/.git/' which |
| `tests/tools/test_homeassistant_tool.py` | test | 518 | 21K | Tests for the Home Assistant tool module. Tests real logic: entity filtering, payload building, response parsing, handler validation, and availability |
| `tests/tools/test_image_generation.py` | test | 498 | 22K | Tests for tools/image_generation_tool.py — FAL multi-model support. Covers the pure logic of the new wrapper: catalog integrity, the three size famili |
| `tests/tools/test_image_generation_artifacts.py` | test | 124 | 4K | symbols: def test_postprocess_adds_agent_visible_image_for_active_ssh_env, def test_postprocess_maps_docker_cache_path_without_active_env, def test_po |
| `tests/tools/test_image_generation_env.py` | test | 98 | 3K | FAL_KEY env var normalization (whitespace-only treated as unset). |
| `tests/tools/test_image_generation_plugin_dispatch.py` | test | 99 | 4K | symbols: def _reset_registry, class _FakeCodexProvider, class TestPluginDispatch |
| `tests/tools/test_init_session_cwd_respect.py` | test | 148 | 5K | Tests that init_session() respects the configured cwd. The bug: when terminal.cwd is set in config.yaml, the configured path was displayed in the TUI  |
| `tests/tools/test_interrupt.py` | test | 305 | 11K | Tests for the interrupt system. Run with: python -m pytest tests/test_interrupt.py -v |
| `tests/tools/test_kanban_tools.py` | test | 1814 | 62K | Tests for the Kanban tool surface (tools/kanban_tools.py). Verifies: - Tools are gated on CHIPER_KANBAN_TASK: a normal chat session sees zero kanban t |
| `tests/tools/test_lazy_deps.py` | test | 406 | 17K | Tests for tools.lazy_deps — the supply-chain-resilient on-demand installer. The lazy_deps module is the architectural fix for the "one quarantined pac |
| `tests/tools/test_line_ending_preservation.py` | test | 236 | 8K | Tests for CRLF line-ending preservation in write_file and patch. Without this, the agent silently normalizes Windows-line-ending files to LF whenever  |
| `tests/tools/test_llm_content_none_guard.py` | test | 268 | 11K | Tests for None guard on response.choices[0].message.content.strip(). OpenAI-compatible APIs return ``message.content = None`` when the model responds  |
| `tests/tools/test_local_background_child_hang.py` | test | 153 | 6K | Regression tests for issue #8340. When a user command backgrounds a child process (``cmd &``, ``setsid cmd & disown``, etc.), the backgrounded grandch |
| `tests/tools/test_local_env_blocklist.py` | test | 473 | 20K | Tests for subprocess env sanitization in LocalEnvironment. Verifies that Chiper-managed provider, tool, and gateway env vars are stripped from subproc |
| `tests/tools/test_local_env_cwd_recovery.py` | test | 187 | 7K | Tests for LocalEnvironment recovery when ``self.cwd`` is deleted. When a tool call inside the persistent terminal session ``rm -rf``'s its own working |
| `tests/tools/test_local_env_windows_msys.py` | test | 198 | 8K | Tests for the Windows / Git Bash MSYS-path normalization in ``LocalEnvironment``. Background ---------- On Windows, ``pwd -P`` inside Git Bash emits p |
| `tests/tools/test_local_interrupt_cleanup.py` | test | 201 | 8K | Regression tests for _wait_for_process subprocess cleanup on exception exit. When the poll loop exits via KeyboardInterrupt or SystemExit (SIGTERM via |
| `tests/tools/test_local_shell_init.py` | test | 312 | 12K | Tests for terminal.shell_init_files / terminal.auto_source_bashrc. A bash ``-l -c`` invocation does NOT source ``~/.bashrc``, so tools that register t |
| `tests/tools/test_local_tempdir.py` | test | 51 | 2K | symbols: class TestLocalTempDir |
| `tests/tools/test_managed_browserbase_and_modal.py` | test | 619 | 23K | symbols: def _load_tool_module, def _load_plugin_module, def _reset_modules, def _restore_tool_and_agent_modules |
| `tests/tools/test_managed_media_gateways.py` | test | 518 | 19K | symbols: def _load_tool_module, def _restore_tool_and_agent_modules, def _enable_managed_nous_tools, def _install_fake_tools_package |
| `tests/tools/test_managed_modal_environment.py` | test | 326 | 13K | symbols: def _load_tool_module, def _reset_modules, def _restore_tool_and_agent_modules, def _install_fake_tools_package |
| `tests/tools/test_managed_tool_gateway.py` | test | 134 | 5K | symbols: def test_resolve_managed_tool_gateway_derives_vendor_origin_from_shared_domain, def test_resolve_managed_tool_gateway_uses_vendor_specific_ov |
| `tests/tools/test_mcp_cancelled_error_propagation.py` | test | 91 | 4K | Regression tests for ``MCPServerTask.run`` + ``asyncio.CancelledError``. Background ========== On Python 3.11+, ``asyncio.CancelledError`` inherits fr |
| `tests/tools/test_mcp_capability_gating.py` | test | 158 | 6K | Tests for capability-gated MCP tool discovery and keepalive. Prompt-only / resource-only MCP servers do not implement the ``tools/*`` request family.  |
| `tests/tools/test_mcp_circuit_breaker.py` | test | 252 | 9K | Tests for MCP tool-handler circuit-breaker recovery. The circuit breaker in ``tools/mcp_tool.py`` is intended to short-circuit calls to an MCP server  |
| `tests/tools/test_mcp_client_cert.py` | test | 521 | 18K | Tests for mTLS client certificate config on MCP HTTP/SSE transports. Covers: 1. ``_resolve_client_cert`` helper — string, tuple, encrypted-key, valida |
| `tests/tools/test_mcp_dynamic_discovery.py` | test | 165 | 7K | Tests for MCP dynamic tool discovery (notifications/tools/list_changed). |
| `tests/tools/test_mcp_empty_error_message.py` | test | 85 | 3K | Regression tests for MCP error messages when str(exc) is empty. Issue #19417: ClosedResourceError (and similar exceptions raised without a message arg |
| `tests/tools/test_mcp_image_content.py` | test | 136 | 6K | Regression tests for MCP ImageContent block handling. Background ========== MCP tool results may include ``ImageContent`` blocks (screenshots from Pla |
| `tests/tools/test_mcp_invalid_url.py` | test | 125 | 5K | Tests for the MCP remote-URL validator. Ported from anomalyco/opencode#25019 (``fix: handle invalid mcp urls``). Previously, a typo in ``config.yaml`` |
| `tests/tools/test_mcp_loop_profile_override.py` | test | 139 | 4K | Regression tests for CHIPER_HOME override propagation onto the MCP loop. Tasks scheduled via run_coroutine_threadsafe are created inside the MCP event |
| `tests/tools/test_mcp_oauth.py` | test | 829 | 32K | Tests for tools/mcp_oauth.py — OAuth 2.1 PKCE support for MCP servers. |
| `tests/tools/test_mcp_oauth_bidirectional.py` | test | 210 | 8K | Regression test for the ``ChiperMCPOAuthProvider.async_auth_flow`` bidirectional generator bridge. PR #11383 introduced a subclass method that wrapped |
| `tests/tools/test_mcp_oauth_cold_load_expiry.py` | test | 546 | 20K | Tests for cold-load token expiry tracking in MCP OAuth. PR #11383's consolidation fixed external-refresh reloading (mtime disk-watch) and 401 dedup, b |
| `tests/tools/test_mcp_oauth_integration.py` | test | 203 | 8K | End-to-end integration tests for the MCP OAuth consolidation. Exercises the full chain — manager, provider subclass, disk watch, 401 dedup — with real |
| `tests/tools/test_mcp_oauth_manager.py` | test | 166 | 6K | Tests for the MCP OAuth manager (tools/mcp_oauth_manager.py). The manager consolidates the eight scattered MCP-OAuth call sites into a single object w |
| `tests/tools/test_mcp_oauth_metadata.py` | test | 213 | 9K | Tests for OAuth server metadata persistence across process restarts. Covers: - :class:`ChiperTokenStorage` ``.meta.json`` roundtrip (save / load / rem |
| `tests/tools/test_mcp_preflight_content_type.py` | test | 237 | 8K | Tests for MCPServerTask._preflight_content_type fast-fail behaviour. These drive the REAL ``_preflight_content_type`` method against a real local HTTP |
| `tests/tools/test_mcp_probe.py` | test | 219 | 9K | Tests for probe_mcp_server_tools() in tools.mcp_tool. |
| `tests/tools/test_mcp_reconnect_signal.py` | test | 57 | 2K | Tests for the MCPServerTask reconnect signal. When the OAuth layer cannot recover in-place (e.g., external refresh of a single-use refresh_token made  |
| `tests/tools/test_mcp_sse_transport.py` | test | 209 | 8K | Regression tests for SSE transport in ``MCPServerTask._run_http``. Covers fixes distilled from @amiller's PR #5981 that couldn't be cherry-picked due  |
| `tests/tools/test_mcp_stability.py` | test | 570 | 22K | Tests for MCP stability fixes — event loop handler, PID tracking, shutdown robustness. |
| `tests/tools/test_mcp_structured_content.py` | test | 143 | 6K | Tests for MCP tool structuredContent preservation. |
| `tests/tools/test_mcp_tool.py` | test | 4138 | 156K | Tests for the MCP (Model Context Protocol) client support. All tests use mocks -- no real MCP servers or subprocesses are started. |
| `tests/tools/test_mcp_tool_401_handling.py` | test | 139 | 4K | Tests for MCP tool-handler auth-failure detection. When a tool call raises UnauthorizedError / OAuthNonInteractiveError / httpx.HTTPStatusError(401),  |
| `tests/tools/test_mcp_tool_issue_948.py` | test | 128 | 5K | symbols: def test_resolve_stdio_command_falls_back_to_chiper_node_bin, def test_resolve_stdio_command_falls_back_to_usr_local_bin, def test_resolve_st |
| `tests/tools/test_mcp_tool_session_expired.py` | test | 376 | 15K | Tests for MCP tool-handler transport-session auto-reconnect. When a Streamable HTTP MCP server garbage-collects its server-side session (idle TTL, ser |
| `tests/tools/test_mcp_utility_capability_gating.py` | test | 174 | 7K | Regression tests for capability-gated MCP utility schema registration. Background ========== For every connected MCP server, chiper-agent used to regi |
| `tests/tools/test_memory_tool.py` | test | 749 | 31K | Tests for tools/memory_tool.py — MemoryStore, security scanning, and tool dispatcher. |
| `tests/tools/test_memory_tool_import_fallback.py` | test | 31 | 1K | Regression tests for memory-tool import fallbacks. |
| `tests/tools/test_memory_tool_schema.py` | test | 54 | 2K | Schema-shape tests for the built-in memory tool. The memory tool previously used ``allOf: [{if: ..., then: {required: ...}}]`` at the top level of ``p |
| `tests/tools/test_microsoft_graph_auth.py` | test | 179 | 6K | Tests for tools/microsoft_graph_auth.py. |
| `tests/tools/test_microsoft_graph_client.py` | test | 257 | 9K | Tests for tools/microsoft_graph_client.py. |
| `tests/tools/test_mixture_of_agents_tool.py` | test | 85 | 3K | symbols: def test_moa_defaults_are_well_formed, async def test_reference_model_retry_warnings_avoid_exc_info_until_terminal_failure, async def test_mo |
| `tests/tools/test_modal_bulk_upload.py` | test | 294 | 10K | Tests for Modal bulk upload via tar/base64 archive. |
| `tests/tools/test_modal_sandbox_fixes.py` | test | 290 | 12K | Tests for Modal sandbox infrastructure fixes (TBLite baseline). Covers the bugs discovered while setting up TBLite evaluation: 1. Tool resolution — te |
| `tests/tools/test_modal_snapshot_isolation.py` | test | 258 | 9K | symbols: def _load_module, def _reset_modules, def _restore_tool_modules, def _install_modal_test_modules |
| `tests/tools/test_notify_on_complete.py` | test | 690 | 26K | Tests for notify_on_complete background process feature. Covers: - ProcessSession.notify_on_complete field - ProcessRegistry.completion_queue populati |
| `tests/tools/test_osv_check.py` | test | 201 | 7K | Tests for OSV malware check on MCP extension packages. |
| `tests/tools/test_parse_env_var.py` | test | 107 | 4K | Tests for _parse_env_var and _get_env_config env-var validation. |
| `tests/tools/test_patch_failure_tracking.py` | test | 222 | 7K | Tests for per-file consecutive patch-failure tracking. When the agent repeatedly fails to patch the same file with similar but non-matching old_string |
| `tests/tools/test_patch_parser.py` | test | 649 | 20K | Tests for the V4A patch format parser. |
| `tests/tools/test_pr_6656_regressions.py` | test | 292 | 11K | Regression tests for PR #6656 — skill uninstall + bundle hash + pairing lock. Three independent fixes that were salvaged together: 1. ``uninstall_skil |
| `tests/tools/test_process_registry.py` | test | 1320 | 47K | Tests for tools/process_registry.py — ProcessRegistry query methods, pruning, checkpoint. |
| `tests/tools/test_read_extract.py` | test | 295 | 11K | Tests for structured-document extraction in the read_file tool. Covers .ipynb / .docx / .xlsx extraction (ported from Kilo-Org/kilocode #10733, #10737 |
| `tests/tools/test_read_loop_detection.py` | test | 332 | 14K | Tests for the read-loop detection mechanism in file_tools. Verifies that: 1. Only *consecutive* identical reads trigger warnings/blocks 2. Any other t |
| `tests/tools/test_registry.py` | test | 546 | 17K | Tests for the central tool registry. |
| `tests/tools/test_resolve_path.py` | test | 84 | 3K | Tests for _resolve_path() — TERMINAL_CWD-aware path resolution in file_tools. |
| `tests/tools/test_schema_sanitizer.py` | test | 702 | 24K | Tests for tools/schema_sanitizer.py. Targets the known llama.cpp ``json-schema-to-grammar`` failure modes that cause ``HTTP 400: Unable to generate pa |
| `tests/tools/test_search_budget_truncation.py` | test | 133 | 5K | symbols: def ops, def timeout_output, def path_exists_or, def assert_timed_out |
| `tests/tools/test_search_error_guard.py` | test | 160 | 7K | Regression tests for the rg/grep error guard in content search. The guard in ``_search_with_rg`` / ``_search_with_grep`` had two defects on ``origin/m |
| `tests/tools/test_search_hidden_dirs.py` | test | 169 | 7K | Tests that search_files excludes hidden directories by default. Regression for #1558: the agent read a 3.5MB skills hub catalog cache file (.hub/index |
| `tests/tools/test_send_message_missing_platforms.py` | test | 389 | 16K | Tests for _send_mattermost, _send_matrix, _send_homeassistant, _send_dingtalk. |
| `tests/tools/test_send_message_react.py` | test | 97 | 3K | Tests for send_message action='react'/'unreact' dispatch. Kept separate from ``test_send_message_tool.py`` because that module skips wholesale when op |
| `tests/tools/test_send_message_target_parse.py` | test | 92 | 3K | Parser-only and lightweight routing tests for send_message targets. These stay separate from ``test_send_message_tool.py`` because that module skips w |
| `tests/tools/test_send_message_telegram_proxy.py` | test | 157 | 6K | Regression tests for the standalone Telegram send path's proxy support. The ``send_message`` tool, when invoked from a process *other than* the gatewa |
| `tests/tools/test_send_message_tool.py` | test | 2900 | 115K | Tests for tools/send_message_tool.py. |
| `tests/tools/test_session_search.py` | test | 522 | 22K | Tests for the single-shape session_search tool. Three calling shapes: 1. DISCOVERY — pass query → FTS5 + anchored window + bookends per hit 2. SCROLL  |
| `tests/tools/test_shared_container_task_id.py` | test | 153 | 6K | Regression tests for the shared-container task_id mapping. The top-level agent and all delegate_task subagents share a single terminal sandbox keyed b |
| `tests/tools/test_signal_media.py` | test | 207 | 7K | Tests for Signal media delivery in send_message_tool.py. |
| `tests/tools/test_singularity_preflight.py` | test | 77 | 3K | Tests for Singularity/Apptainer preflight availability check. Verifies that a clear error is raised when neither apptainer nor singularity is installe |
| `tests/tools/test_skill_env_passthrough.py` | test | 133 | 5K | Test that skill_view registers required env vars in the passthrough registry. |
| `tests/tools/test_skill_improvements.py` | test | 171 | 5K | Tests for skill fuzzy patching via tools.fuzzy_match. |
| `tests/tools/test_skill_manager_tool.py` | test | 1030 | 42K | Tests for tools/skill_manager_tool.py — skill creation, editing, and deletion. |
| `tests/tools/test_skill_provenance.py` | test | 95 | 3K | Tests for tools/skill_provenance.py — write-origin ContextVar. |
| `tests/tools/test_skill_size_limits.py` | test | 211 | 8K | Tests for skill content size limits. Agent writes (create/edit/patch/write_file) are constrained to MAX_SKILL_CONTENT_CHARS (100k) and MAX_SKILL_FILE_ |
| `tests/tools/test_skill_usage.py` | test | 775 | 28K | Tests for tools/skill_usage.py — sidecar telemetry + provenance filtering. |
| `tests/tools/test_skill_view_path_check.py` | test | 116 | 4K | Tests for the skill_view path boundary check. Regression test: the original check used a hardcoded "/" separator which fails on Windows where Path.res |
| `tests/tools/test_skill_view_traversal.py` | test | 120 | 5K | Tests for path traversal prevention in skill_view. Regression tests for issue #220: skill_view file_path parameter allowed reading arbitrary files (e. |
| `tests/tools/test_skills_ast_audit.py` | test | 102 | 3K | Tests for tools.skills_ast_audit — opt-in AST diagnostic scanner. |
| `tests/tools/test_skills_guard.py` | test | 721 | 29K | Tests for tools/skills_guard.py - security scanner for skills. |
| `tests/tools/test_skills_hub.py` | test | 2284 | 95K | Tests for tools/skills_hub.py — source adapters, lock file, taps, dedup logic. |
| `tests/tools/test_skills_hub_browse_sh.py` | test | 146 | 6K | symbols: class _MockResponse, class TestBrowseShSource |
| `tests/tools/test_skills_hub_clawhub.py` | test | 551 | 22K | symbols: class _MockResponse, class TestClawHubSource, class TestClawHubCatalogWalkBounded |
| `tests/tools/test_skills_list_modified_diff.py` | test | 132 | 5K | Tests for discovering and diffing user-modified bundled skills. `chiper update` keeps (does not overwrite) bundled skills the user edited locally, but |
| `tests/tools/test_skills_sync.py` | test | 1312 | 58K | Tests for tools/skills_sync.py — manifest-based skill seeding and updating. |
| `tests/tools/test_skills_tool.py` | test | 1383 | 51K | Tests for tools/skills_tool.py — skill discovery and viewing. |
| `tests/tools/test_slash_confirm.py` | test | 197 | 6K | Tests for tools/slash_confirm.py — the generic slash-command confirmation primitive. Covers register/resolve/clear lifecycle, stale-entry behavior, co |
| `tests/tools/test_spotify_client.py` | test | 299 | 10K | symbols: class _FakeResponse, class _StubSpotifyClient, def test_spotify_client_retries_once_after_401, def test_normalize_spotify_uri_accepts_urls |
| `tests/tools/test_ssh_bulk_upload.py` | test | 552 | 21K | Tests for SSH bulk upload via tar pipe. |
| `tests/tools/test_ssh_environment.py` | test | 290 | 11K | Tests for the SSH remote execution environment backend. |
| `tests/tools/test_stage2_hook_gateway_bootstrap_state.py` | test | 152 | 6K | Contract test: the s6-overlay stage2 hook seeds gateway_state.json from CHIPER_GATEWAY_BOOTSTRAP_STATE on first boot, so a freshly-provisioned contain |
| `tests/tools/test_stage2_hook_immutable_install.py` | test | 48 | 2K | Contract tests for the Docker stage2 immutable install-tree policy. Hosted/container Chiper keeps user-writable state under CHIPER_HOME (/opt/data). T |
| `tests/tools/test_stage2_hook_install_method_stamp.py` | test | 61 | 2K | Contract test: the s6-overlay stage2 hook must NOT stamp the install method into the shared $CHIPER_HOME, and must heal a stale 'docker' stamp left th |
| `tests/tools/test_stage2_hook_log_dir_seed.py` | test | 60 | 2K | Contract test: the s6-overlay stage2 hook seeds $CHIPER_HOME/logs/gateways as the chiper user. Regression guard for #45258: the per-profile gateway lo |
| `tests/tools/test_stage2_hook_puid_pgid.py` | test | 110 | 4K | Contract test: the s6-overlay stage2 hook accepts PUID/PGID as aliases for CHIPER_UID/CHIPER_GID. Regression guard for #15290. NAS platforms (UGOS, Sy |
| `tests/tools/test_stage2_hook_toplevel_chown.py` | test | 138 | 5K | Contract test: the s6-overlay stage2 hook resets ownership of chiper-owned top-level state files in $CHIPER_HOME — but only those, never arbitrary hos |
| `tests/tools/test_stage2_hook_unraid_uid.py` | test | 86 | 3K | Regression tests for Docker stage2 UID/GID handling on NAS hosts. Unraid commonly runs appdata as nobody:users (99:100). The stage2 hook must accept t |
| `tests/tools/test_stage2_hook_user_flag_guard.py` | test | 119 | 5K | Contract test: the s6-overlay stage2 hook and main-wrapper reject an unsupported `docker run --user <arbitrary-uid>:<gid>` start with actionable guida |
| `tests/tools/test_subprocess_stdin_guard.py` | test | 70 | 3K | Verify that TUI-context subprocess calls specify stdin=. This is the pytest wrapper for scripts/check_subprocess_stdin.py. It runs as part of the test |
| `tests/tools/test_symlink_prefix_confusion.py` | test | 171 | 6K | Tests for the symlink boundary check prefix confusion fix in skills_guard.py. Regression test: the original check used startswith() without a trailing |
| `tests/tools/test_sync_back_backends.py` | test | 495 | 19K | Tests for backend-specific bulk download implementations and cleanup() wiring. |
| `tests/tools/test_terminal_compound_background.py` | test | 179 | 6K | Regression tests for _rewrite_compound_background. Context: bash parses ``A && B &`` as ``(A && B) &`` — it forks a subshell for the compound and back |
| `tests/tools/test_terminal_config_env_sync.py` | test | 303 | 14K | Regression tests for terminal config -> env-var bridging. terminal_tool._get_env_config() reads ALL terminal settings from os.environ (TERMINAL_*). co |
| `tests/tools/test_terminal_exit_semantics.py` | test | 152 | 5K | Tests for terminal command exit code semantic interpretation. |
| `tests/tools/test_terminal_foreground_timeout_cap.py` | test | 233 | 10K | Tests for foreground timeout cap in terminal_tool. Ensures that foreground commands with timeout > FOREGROUND_MAX_TIMEOUT are rejected with an error s |
| `tests/tools/test_terminal_none_command_guard.py` | test | 21 | 646B | Regression tests for invalid/None terminal command handling. |
| `tests/tools/test_terminal_output_transform_hook.py` | test | 209 | 6K | symbols: def _make_env_config, def _run_terminal, def test_terminal_output_unchanged_when_transform_hook_not_registered, def test_terminal_output_unch |
| `tests/tools/test_terminal_requirements.py` | test | 187 | 7K | symbols: def _clear_terminal_env, def test_local_terminal_requirements, def test_unknown_terminal_env_logs_error_and_returns_false, def test_ssh_backe |
| `tests/tools/test_terminal_task_cwd.py` | test | 244 | 9K | Regression tests for task/session cwd propagation in terminal_tool. |
| `tests/tools/test_terminal_timeout_output.py` | test | 27 | 1K | Verify that terminal command timeouts preserve partial output. |
| `tests/tools/test_terminal_tool.py` | test | 245 | 9K | Regression tests for sudo detection and sudo password handling. |
| `tests/tools/test_terminal_tool_pty_fallback.py` | test | 91 | 3K | symbols: def _base_config, def test_command_requires_pipe_stdin_detects_gh_with_token, def test_terminal_background_disables_pty_for_gh_with_token, de |
| `tests/tools/test_terminal_tool_requirements.py` | test | 66 | 2K | Tests for terminal/file tool availability in local dev environments. |
| `tests/tools/test_threaded_process_handle.py` | test | 144 | 4K | Tests for _ThreadedProcessHandle — the adapter for SDK backends. |
| `tests/tools/test_threat_patterns.py` | test | 321 | 13K | Tests for tools/threat_patterns.py — shared threat-pattern library. Covers the scope split (all/context/strict), the Brainworm payload as the gold sta |
| `tests/tools/test_tirith_security.py` | test | 1429 | 70K | Tests for the tirith security scanning subprocess wrapper. |
| `tests/tools/test_todo_tool.py` | test | 177 | 6K | Tests for the todo tool module. |
| `tests/tools/test_tool_backend_helpers.py` | test | 403 | 16K | Unit tests for tools/tool_backend_helpers.py. Tests cover: - managed_nous_tools_enabled() subscription-based gate - normalize_browser_cloud_provider() |
| `tests/tools/test_tool_output_limits.py` | test | 162 | 6K | Tests for tools.tool_output_limits. Covers: 1. Default values when no config is provided. 2. Config override picks up user-supplied max_bytes / max_li |
| `tests/tools/test_tool_result_storage.py` | test | 550 | 21K | Tests for tools/tool_result_storage.py -- 3-layer tool result persistence. |
| `tests/tools/test_tool_search.py` | test | 538 | 22K | Tests for tools/tool_search.py — progressive tool disclosure. Coverage targets — these mirror the issues called out in the OpenClaw tool search report |
| `tests/tools/test_transcription.py` | test | 320 | 14K | Tests for transcription_tools.py — local (faster-whisper) and OpenAI providers. Tests cover provider selection, config loading, validation, and transc |
| `tests/tools/test_transcription_command_providers.py` | test | 600 | 24K | Tests for the STT command-provider registry (``stt.providers.<name>``). Mirrors ``tests/tools/test_tts_command_providers.py`` — same shape, same invar |
| `tests/tools/test_transcription_dotenv_fallback.py` | test | 303 | 13K | Regression tests for the transcription_tools variant of #17140. Same class of bug as ``tools/tts_tool.py`` (fixed in PR #17163): the STT provider call |
| `tests/tools/test_transcription_plugin_dispatch.py` | test | 462 | 20K | Tests for STT plugin dispatch in tools/transcription_tools.py. Covers the resolution invariants of the new plugin dispatcher (follow-up to #30398 — ST |
| `tests/tools/test_transcription_tools.py` | test | 1580 | 74K | Tests for tools.transcription_tools — three-provider STT pipeline. Covers the full provider matrix (local, groq, openai), fallback chains, model auto- |
| `tests/tools/test_tts_command_providers.py` | test | 498 | 19K | Tests for custom command-type TTS providers. These tests cover the ``tts.providers.<name>`` registry: built-in precedence, command resolution, placeho |
| `tests/tools/test_tts_dotenv_fallback.py` | test | 277 | 11K | Regression tests for #17140. TTS provider tools must resolve API keys from ``~/.chiper/.env`` (via ``chiper_cli.config.get_env_value``) and not only f |
| `tests/tools/test_tts_gemini.py` | test | 451 | 17K | Tests for the Google Gemini TTS provider in tools/tts_tool.py. |
| `tests/tools/test_tts_kittentts.py` | test | 197 | 7K | Tests for the KittenTTS local provider in tools/tts_tool.py. |
| `tests/tools/test_tts_max_text_length.py` | test | 194 | 8K | Tests for per-provider TTS input-character limits. Replaces the old global ``MAX_TEXT_LENGTH = 4000`` cap that truncated every provider at 4000 chars  |
| `tests/tools/test_tts_mistral.py` | test | 223 | 9K | Tests for the Mistral (Voxtral) TTS provider in tools/tts_tool.py. |
| `tests/tools/test_tts_opus_routing.py` | test | 70 | 2K | symbols: def _reset_session_context, def _clean_session_platform, async def _write_edge_output, def test_edge_cli_preserves_native_mp3 |
| `tests/tools/test_tts_path_traversal.py` | test | 60 | 2K | Regression: text_to_speech_tool output_path must reject '..' traversal. The TTS surface accepts agent/user-supplied absolute paths (writing to a chose |
| `tests/tools/test_tts_piper.py` | test | 305 | 13K | Tests for the native Piper TTS provider. These tests pin the resolution / caching / dispatch paths for Piper without requiring the ``piper-tts`` packa |
| `tests/tools/test_tts_plugin_dispatch.py` | test | 323 | 12K | Tests for TTS plugin dispatch in tools/tts_tool.py (issue #30398). Covers the three core invariants of the plugin dispatcher: 1. Built-in provider nam |
| `tests/tools/test_tts_speed.py` | test | 240 | 10K | Tests for TTS speed configuration across providers. |
| `tests/tools/test_tts_xai_speech_tags.py` | test | 128 | 5K | Tests for xAI TTS speech-tag handling. |
| `tests/tools/test_url_safety.py` | test | 597 | 26K | Tests for SSRF protection in url_safety module. |
| `tests/tools/test_video_analyze.py` | test | 331 | 13K | Tests for video_analyze tool in tools/vision_tools.py. |
| `tests/tools/test_video_generation_dispatch.py` | test | 126 | 5K | Tests for the unified ``video_generate`` tool dispatch surface. |
| `tests/tools/test_video_generation_dynamic_schema.py` | test | 153 | 5K | Tests for the dynamic schema builder under the simplified surface. |
| `tests/tools/test_video_generation_tool_surface_matrix.py` | test | 288 | 11K | Tool-surface routing matrix: every (provider, model, modality) combo. This is the integration test for the question Teknium asked: regardless of which |
| `tests/tools/test_vision_native_fast_path.py` | test | 303 | 13K | Tests for the native-vision fast path inside vision_analyze. When the active main model supports native vision AND the provider supports image content |
| `tests/tools/test_vision_tools.py` | test | 1071 | 42K | Tests for tools/vision_tools.py — URL validation, type hints, error logging. |
| `tests/tools/test_voice_cli_integration.py` | test | 1327 | 51K | Tests for CLI voice mode integration -- command parsing, markdown stripping, state management, streaming TTS activation, voice message prefix, _vprint |
| `tests/tools/test_voice_mode.py` | test | 1478 | 58K | Tests for tools.voice_mode -- all mocked, no real microphone or API calls. |
| `tests/tools/test_watch_patterns.py` | test | 487 | 21K | Tests for watch_patterns background process monitoring feature. Covers: - ProcessSession.watch_patterns field - ProcessRegistry._check_watch_patterns( |
| `tests/tools/test_web_providers.py` | test | 495 | 19K | Tests for the web tools provider architecture. Covers: - WebSearchProvider / WebExtractProvider ABC enforcement - Per-capability backend selection (_g |
| `tests/tools/test_web_providers_brave_free.py` | test | 274 | 12K | Tests for the Brave Search (free tier) web search provider. Covers: - BraveFreeWebSearchProvider.is_available() env var gating - BraveFreeWebSearchPro |
| `tests/tools/test_web_providers_ddgs.py` | test | 244 | 10K | Tests for the DuckDuckGo (ddgs) web search provider. Covers: - DDGSWebSearchProvider.is_available() — reflects package importability - DDGSWebSearchPr |
| `tests/tools/test_web_providers_searxng.py` | test | 366 | 16K | Tests for the SearXNG web search provider. Covers: - SearXNGWebSearchProvider.is_available() env var gating - SearXNGWebSearchProvider.search() — happ |
| `tests/tools/test_web_providers_xai.py` | test | 766 | 33K | Tests for the xAI Web Search provider (plugins/web/xai/). Covers: - XAIWebSearchProvider.is_available() — cheap probe (env var + auth.json) - search() |
| `tests/tools/test_web_tools_config.py` | test | 711 | 31K | Tests for web backend client configuration and singleton behavior. Coverage: _get_firecrawl_client() — configuration matrix, singleton caching, constr |
| `tests/tools/test_web_tools_tavily.py` | test | 227 | 10K | Tests for Tavily web backend integration. Coverage: _tavily_request() — API key handling, endpoint construction, error propagation. _normalize_tavily_ |
| `tests/tools/test_website_policy.py` | test | 469 | 16K | symbols: def test_load_website_blocklist_merges_config_and_shared_file, def test_check_website_access_matches_parent_domain_subdomains, def test_check |
| `tests/tools/test_windows_compat.py` | test | 80 | 3K | Tests for Windows compatibility of process management code. Verifies that os.setsid and os.killpg are never called unconditionally, and that each modu |
| `tests/tools/test_windows_native_support.py` | test | 1009 | 44K | Behavioral tests for Windows-specific compatibility fixes. Complements ``tests/tools/test_windows_compat.py`` (which does source-level pattern linting |
| `tests/tools/test_write_approval.py` | test | 384 | 15K | Tests for the memory/skill write-approval gate (tools/write_approval.py) and the shared slash-command handlers (chiper_cli/write_approval_commands.py) |
| `tests/tools/test_write_deny.py` | test | 128 | 5K | Tests for _is_write_denied() — verifies deny list blocks sensitive paths on all platforms. |
| `tests/tools/test_x_search_tool.py` | test | 725 | 24K | Tests for the X (Twitter) Search tool backed by xAI Responses API. Covers: - HTTP request shape (URL, headers, payload, model from config) - Handle fi |
| `tests/tools/test_yolo_mode.py` | test | 218 | 9K | Tests for --yolo (CHIPER_YOLO_MODE) approval bypass. |
| `tests/tools/test_zombie_process_cleanup.py` | test | 291 | 10K | Tests for zombie process cleanup — verifies processes spawned by tools are properly reaped when agent sessions end. Reproduction for issue #7131: zomb |
| `tests/tui_gateway/__init__.py` | test | 0 | 0B |  |
| `tests/tui_gateway/test_compaction_status.py` | test | 73 | 2K | Auto-compaction status re-tagging for the desktop "Summarizing…" indicator. Auto-compaction reaches the gateway as a generic ``lifecycle`` status. The |
| `tests/tui_gateway/test_custom_provider_session_persistence.py` | test | 354 | 14K | Session persistence must not strip a custom provider's identity. ``_runtime_model_config`` persists the live agent's RESOLVED provider into the sessio |
| `tests/tui_gateway/test_entry_sys_path.py` | test | 100 | 4K | Tests for tui_gateway/entry.py sys.path hardening (issue #15989). When the TUI backend is spawned by Node.js, the Python interpreter may have '' or '. |
| `tests/tui_gateway/test_goal_command.py` | test | 202 | 7K | Tests for /goal handling in tui_gateway. The TUI routes ``/goal`` through ``command.dispatch`` (not ``slash.exec``) because the CLI's ``_handle_goal_c |
| `tests/tui_gateway/test_make_agent_provider.py` | test | 469 | 17K | Regression test for #11884: _make_agent must resolve runtime provider. Without resolve_runtime_provider(), bare-slug models in config (e.g. ``claude-o |
| `tests/tui_gateway/test_protocol.py` | test | 1442 | 49K | Tests for tui_gateway JSON-RPC protocol plumbing. |
| `tests/tui_gateway/test_render.py` | test | 67 | 2K | Tests for tui_gateway.render — rendering bridge fallback behavior. |
| `tests/tui_gateway/test_review_summary_callback.py` | test | 167 | 7K | Tests for tui_gateway background-review summary delivery. When the self-improvement background review fires and saves a skill or memory entry, it call |
| `tests/tui_gateway/test_subagent_child_mirror.py` | test | 271 | 10K | Tests for the gateway's child-session live mirror. A delegated child runs synchronously inside the parent's turn; its activity reaches the gateway onl |
| `tests/tui_gateway/test_undo_command.py` | test | 183 | 6K | Tests for /undo handling in tui_gateway. The TUI routes ``/undo`` through ``command.dispatch`` (it's in ``_PENDING_INPUT_COMMANDS`` because the CLI ha |
| `tests/tui_gateway/test_wait_for_mcp_discovery.py` | test | 78 | 3K | Tests for tui_gateway.entry.wait_for_mcp_discovery (PR #35245). MCP tool discovery runs in a background daemon thread so a slow/dead server can't free |
| `tests/website/__init__.py` | test | 0 | 0B |  |
| `tests/website/test_extract_skills.py` | test | 116 | 4K | Tests for website/scripts/extract-skills.py helpers. Covers the two behavioral contracts added when the Skills Hub page gained per-skill source links  |
| `tests/website/test_generate_skill_docs.py` | test | 116 | 4K | Tests for website/scripts/generate-skill-docs.py. The generator turns every `skills/**/SKILL.md` into a Docusaurus page before the `docs-site-checks`  |

### `tools/` — 106 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `tools/__init__.py` | python | 25 | 726B | Tools package namespace. Keep package import side effects minimal. Importing ``tools`` should not eagerly import the full tool stack, because several  |
| `tools/ansi_strip.py` | python | 44 | 2K | Strip ANSI escape sequences from subprocess output. Used by terminal_tool, code_execution_tool, and process_registry to clean command output before re |
| `tools/approval.py` | python | 1858 | 80K | Dangerous command approval -- detection, prompting, and per-session state. This module is the single source of truth for the dangerous command system: |
| `tools/async_delegation.py` | python | 386 | 14K | Async (background) delegation registry. Backs ``delegate_task(background=true)``: the parent agent dispatches a subagent that runs on a module-level d |
| `tools/binary_extensions.py` | python | 42 | 2K | Binary file extensions to skip for text-based operations. These files can't be meaningfully compared as text and are often large. Ported from free-cod |
| `tools/blueprints.py` | python | 325 | 12K | Blueprints: shareable plain-language automations layered on skills + cron. A "blueprint" is NOT a new object type. It is an ordinary skill (a SKILL.md |
| `tools/browser_camofox.py` | python | 794 | 28K | Camofox browser backend — local anti-detection browser via REST API. Camofox-browser is a self-hosted Node.js server wrapping Camoufox (Firefox fork w |
| `tools/browser_camofox_state.py` | python | 47 | 2K | Chiper-managed Camofox state helpers. Provides profile-scoped identity and state directory paths for Camofox persistent browser profiles. When managed |
| `tools/browser_cdp_tool.py` | python | 569 | 22K | Raw Chrome DevTools Protocol (CDP) passthrough tool. Exposes a single tool, ``browser_cdp``, that sends arbitrary CDP commands to the browser's DevToo |
| `tools/browser_dialog_tool.py` | python | 148 | 5K | Agent-facing tool: respond to a native JS dialog captured by the CDP supervisor. This tool is response-only — the agent first reads ``pending_dialogs` |
| `tools/browser_supervisor.py` | python | 1475 | 60K | Persistent CDP supervisor for browser dialog + frame detection. One ``CDPSupervisor`` runs per Chiper ``task_id`` that has a reachable CDP endpoint. I |
| `tools/browser_tool.py` | python | 3890 | 161K | Browser Tool Module This module provides browser automation tools using agent-browser CLI. It supports multiple backends — **Browser Use** (cloud, def |
| `tools/budget_config.py` | python | 51 | 2K | Configurable budget constants for tool result persistence. Per-tool resolution: pinned > config overrides > registry > default. |
| `tools/checkpoint_manager.py` | python | 1642 | 59K | Checkpoint Manager — Transparent filesystem snapshots via a single shared shadow git store. Creates automatic snapshots of working directories before  |
| `tools/clarify_gateway.py` | python | 278 | 10K | Gateway-side clarify primitive (blocking event-based queue). The ``clarify`` tool needs to ask the user a question and block the agent thread until th |
| `tools/clarify_tool.py` | python | 141 | 5K | Clarify Tool Module - Interactive Clarifying Questions Allows the agent to present structured multiple-choice questions or open-ended prompts to the u |
| `tools/code_execution_tool.py` | python | 1848 | 73K | Code Execution Tool -- Programmatic Tool Calling (PTC) Lets the LLM write a Python script that calls Chiper tools via RPC, collapsing multi-step tool  |
| `tools/computer_use/__init__.py` | python | 43 | 2K | Computer use toolset — universal (any-model) macOS desktop control. Architecture ------------ This toolset drives macOS apps through cua-driver's back |
| `tools/computer_use/backend.py` | python | 158 | 6K | Abstract backend interface for computer use. Any implementation (cua-driver over MCP, pyautogui, noop, future Linux/Windows) must return the shape des |
| `tools/computer_use/cua_backend.py` | python | 780 | 31K | Cua-driver backend (macOS only). Speaks MCP over stdio to `cua-driver`. The Python `mcp` SDK is async, so we run a dedicated asyncio event loop on a b |
| `tools/computer_use/schema.py` | python | 213 | 10K | Schema for the generic `computer_use` tool. Model-agnostic. Any tool-calling model can drive this. Vision-capable models should prefer `capture(mode=' |
| `tools/computer_use/tool.py` | python | 823 | 32K | Entry point for the `computer_use` tool. Universal (any-model) macOS desktop control via cua-driver's background computer-use primitive. Replaces #456 |
| `tools/computer_use/vision_routing.py` | python | 204 | 8K | Vision-routing decisions for ``computer_use`` capture results. Background ---------- ``computer_use(action='capture', mode='som'/'vision')`` returns a |
| `tools/computer_use_tool.py` | python | 39 | 1K | Shim for tool discovery. Registers `computer_use` with tools.registry. The real implementation lives in the `tools/computer_use/` package to keep the  |
| `tools/credential_files.py` | python | 455 | 16K | File passthrough registry for remote terminal backends. Remote backends (Docker, Modal, SSH) create sandboxes with no host files. This module ensures  |
| `tools/cronjob_tools.py` | python | 896 | 41K | Cron job management tools for Chiper Agent. Expose a single compressed action-oriented tool to avoid schema/context bloat. Compatibility wrappers rema |
| `tools/debug_helpers.py` | python | 105 | 4K | Shared debug session infrastructure for Chiper tools. Replaces the identical DEBUG_MODE / _log_debug_call / _save_debug_log / get_debug_session_info b |
| `tools/delegate_tool.py` | python | 3126 | 133K | Delegate Tool -- Subagent Architecture Spawns child AIAgent instances with isolated context, restricted toolsets, and their own terminal sessions. Sup |
| `tools/discord_tool.py` | python | 959 | 34K | Discord server introspection and management tool. Provides the agent with the ability to interact with Discord servers when running on the Discord gat |
| `tools/env_passthrough.py` | python | 163 | 6K | Environment variable passthrough registry. Skills that declare ``required_environment_variables`` in their frontmatter need those vars available in sa |
| `tools/env_probe.py` | python | 248 | 8K | Local-environment toolchain probe for the system prompt. When the terminal backend is local (the agent's tools run on the same machine as Chiper itsel |
| `tools/environments/__init__.py` | python | 14 | 511B | Chiper execution environment backends. Each backend provides the same interface (BaseEnvironment ABC) for running shell commands in a specific executi |
| `tools/environments/base.py` | python | 895 | 36K | Base class for all Chiper execution environment backends. Unified spawn-per-call model: every command spawns a fresh ``bash -c`` process. A session sn |
| `tools/environments/daytona.py` | python | 270 | 10K | Daytona cloud execution environment. Uses the Daytona Python SDK to run commands in cloud sandboxes. Supports persistent sandboxes: when enabled, sand |
| `tools/environments/docker.py` | python | 1312 | 55K | Docker execution environment for sandboxed command execution. Security hardened (cap-drop ALL, no-new-privileges, PID limits), configurable resource l |
| `tools/environments/file_sync.py` | python | 403 | 16K | Shared file sync manager for remote execution backends. Tracks local file changes via mtime+size, detects deletions, and syncs to remote environments  |
| `tools/environments/local.py` | python | 747 | 29K | Local execution environment — spawn-per-call with session snapshot. |
| `tools/environments/managed_modal.py` | python | 282 | 10K | Managed Modal environment backed by tool-gateway. |
| `tools/environments/modal.py` | python | 478 | 17K | Modal cloud execution environment using the native Modal SDK directly. Uses ``Sandbox.create()`` + ``Sandbox.exec()`` instead of the older runtime wra |
| `tools/environments/modal_utils.py` | python | 204 | 7K | Shared Chiper-side execution flow for Modal transports. This module deliberately stops at the Chiper boundary: - command preparation - cwd/timeout nor |
| `tools/environments/singularity.py` | python | 265 | 9K | Singularity/Apptainer persistent container environment. Security-hardened with --containall, --no-home, capability dropping. Supports configurable res |
| `tools/environments/ssh.py` | python | 375 | 14K | SSH remote execution environment with ControlMaster connection persistence. |
| `tools/fal_common.py` | python | 163 | 7K | Shared FAL.ai SDK plumbing. Holds the stateless atoms that every FAL-backed tool needs: * :func:`import_fal_client` — lazy import + ``lazy_deps`` inte |
| `tools/feishu_doc_tool.py` | python | 138 | 4K | Feishu Document Tool -- read document content via Feishu/Lark API. Provides ``feishu_doc_read`` for reading document content as plain text. Uses the s |
| `tools/feishu_drive_tool.py` | python | 431 | 13K | Feishu Drive Tools -- document comment operations via Feishu/Lark API. Provides tools for listing, replying to, and adding document comments. Uses the |
| `tools/file_operations.py` | python | 2379 | 102K | File Operations Module Provides file manipulation capabilities (read, write, patch, search) that work across all terminal backends (local, docker, ssh |
| `tools/file_state.py` | python | 332 | 12K | Cross-agent file state coordination. Prevents mangled edits when concurrent subagents (same process, same filesystem) touch the same file. Complements |
| `tools/file_tools.py` | python | 1673 | 76K | File Tools Module - LLM agent file manipulation tools. |
| `tools/fuzzy_match.py` | python | 860 | 33K | Fuzzy Matching Module for File Operations Implements a multi-strategy matching chain to robustly find and replace text, accommodating variations in wh |
| `tools/homeassistant_tool.py` | python | 513 | 18K | Home Assistant tool for controlling smart home devices via REST API. Registers four LLM-callable tools: - ``ha_list_entities`` -- list/filter entities |
| `tools/image_generation_tool.py` | python | 1180 | 43K | Image Generation Tools Module Provides image generation via FAL.ai. Multiple FAL models are supported and selectable via ``chiper tools`` → Image Gene |
| `tools/interrupt.py` | python | 98 | 3K | Per-thread interrupt signaling for all tools. Provides thread-scoped interrupt tracking so that interrupting one agent session does not kill tools run |
| `tools/kanban_tools.py` | python | 1431 | 55K | Kanban tools — structured tool-call surface for worker + orchestrator agents. These tools are registered into the model's schema when the agent is run |
| `tools/lazy_deps.py` | python | 649 | 26K | Lazy dependency installer for opt-in Chiper Agent backends. Many Chiper features (Mistral TTS, ElevenLabs TTS, Honcho memory, Bedrock, Slack, Matrix,  |
| `tools/managed_tool_gateway.py` | python | 192 | 6K | Generic managed-tool gateway helpers for Chiper-hosted vendor passthroughs. |
| `tools/mcp_oauth.py` | python | 776 | 30K | MCP OAuth 2.1 Client Support Implements the browser-based OAuth 2.1 authorization code flow with PKCE for MCP servers that require OAuth authenticatio |
| `tools/mcp_oauth_manager.py` | python | 609 | 26K | Central manager for per-server MCP OAuth state. One instance shared across the process. Holds per-server OAuth provider instances and coordinates: - * |
| `tools/mcp_tool.py` | python | 4156 | 169K | MCP (Model Context Protocol) Client Support Connects to external MCP servers via stdio, HTTP/StreamableHTTP, or SSE transport, discovers their tools,  |
| `tools/memory_tool.py` | python | 1041 | 43K | Memory Tool Module - Persistent Curated Memory Provides bounded, file-backed memory that persists across sessions. Two stores: - MEMORY.md: agent's pe |
| `tools/microsoft_graph_auth.py` | python | 245 | 8K | Microsoft Graph app-only authentication helpers. |
| `tools/microsoft_graph_client.py` | python | 408 | 14K | Reusable Microsoft Graph REST client helpers. |
| `tools/mixture_of_agents_tool.py` | python | 542 | 22K | Mixture-of-Agents Tool Module This module implements the Mixture-of-Agents (MoA) methodology that leverages the collective strengths of multiple LLMs  |
| `tools/neutts_samples/jo.txt` | other | 1 | 262B |  |
| `tools/neutts_samples/jo.wav` | asset | 0 | 562K |  |
| `tools/neutts_synth.py` | python | 104 | 3K | Standalone NeuTTS synthesis helper. Called by tts_tool.py via subprocess to keep the TTS model (~500MB) in a separate process that exits after synthes |
| `tools/openrouter_client.py` | python | 33 | 1K | Shared OpenRouter API client for Chiper tools. Provides a single lazy-initialized AsyncOpenAI client that all tool modules can share. Routes through t |
| `tools/osv_check.py` | python | 169 | 5K | OSV malware check for MCP extension packages. Before launching an MCP server via npx/uvx, queries the OSV (Open Source Vulnerabilities) API to check i |
| `tools/patch_parser.py` | python | 622 | 23K | V4A Patch Format Parser Parses the V4A patch format used by codex, cline, and other coding agents. V4A Format: *** Begin Patch *** Update File: path/t |
| `tools/path_security.py` | python | 43 | 1K | Shared path validation helpers for tool implementations. Extracts the ``resolve() + relative_to()`` and ``..`` traversal check patterns previously dup |
| `tools/process_registry.py` | python | 1760 | 74K | Process Registry -- In-memory registry for managed background processes. Tracks processes spawned via terminal(background=true), providing: - Output b |
| `tools/read_extract.py` | python | 248 | 8K | Stdlib document-to-text extraction for ``read_file``. Supports Jupyter notebooks, DOCX, and XLSX without adding hard dependencies. Malformed documents |
| `tools/read_terminal_tool.py` | python | 93 | 3K | Read the in-app terminal pane in the Chiper desktop GUI. The embedded terminal's buffer lives in the desktop renderer (xterm.js), so this tool round-t |
| `tools/registry.py` | python | 589 | 24K | Central registry for all chiper-agent tools. Each tool file calls ``registry.register()`` at module level to declare its schema, handler, toolset memb |
| `tools/schema_sanitizer.py` | python | 483 | 20K | Sanitize tool JSON schemas for broad LLM-backend compatibility. Some local inference backends (notably llama.cpp's ``json-schema-to-grammar`` converte |
| `tools/send_message_tool.py` | python | 1914 | 82K | Send Message Tool -- cross-channel messaging via platform APIs. Sends a message to a user or channel on any connected messaging platform (Telegram, Di |
| `tools/session_search_tool.py` | python | 784 | 31K | Session Search Tool - Long-Term Conversation Recall Single-shape tool with three calling modes (inferred from args, no explicit mode parameter): 1. DI |
| `tools/skill_manager_tool.py` | python | 1233 | 46K | Skill Manager Tool -- Agent-Managed Skill Creation & Editing Allows the agent to create, update, and delete skills, turning successful approaches into |
| `tools/skill_provenance.py` | python | 78 | 3K | Skill write-origin provenance — ContextVar for distinguishing agent-sediment skill writes from foreground user-directed writes. The curator only conso |
| `tools/skill_usage.py` | python | 900 | 33K | Skill usage telemetry + provenance tracking for the Curator feature. Tracks per-skill usage metadata in a sidecar JSON file (~/.chiper/skills/.usage.j |
| `tools/skills_ast_audit.py` | python | 133 | 5K | AST-level deep audit for skill Python files — opt-in diagnostic, not a security gate. Per SECURITY.md §2.4, Skills Guard is in-process heuristics ("us |
| `tools/skills_guard.py` | python | 1086 | 43K | Skills Guard — Security scanner for externally-sourced skills. Every skill downloaded from a registry passes through this scanner before installation. |
| `tools/skills_hub.py` | python | 3888 | 145K | Skills Hub — Source adapters and hub state management for the Chiper Skills Hub. This is a library module (not an agent tool). It provides: - GitHubAu |
| `tools/skills_sync.py` | python | 1163 | 46K | Skills Sync -- Manifest-based seeding and updating of bundled skills. Copies bundled skills from the repo's skills/ directory into ~/.chiper/skills/ a |
| `tools/skills_tool.py` | python | 1695 | 63K | Skills Tool Module This module provides tools for listing and viewing skill documents. Skills are organized as directories containing a SKILL.md file  |
| `tools/slash_confirm.py` | python | 167 | 6K | Generic slash-command confirmation primitive (gateway-side). Slash commands that have a non-destructive but expensive side effect worth surfacing to t |
| `tools/terminal_tool.py` | python | 2696 | 117K | Terminal Tool Module A terminal tool that executes commands in local, Docker, Modal, SSH, Singularity, and Daytona environments. Supports local execut |
| `tools/thread_context.py` | python | 120 | 5K | Propagate agent-turn context into worker threads that dispatch Chiper tools. A bare ``threading.Thread`` / ``ThreadPoolExecutor`` worker starts with a |
| `tools/threat_patterns.py` | python | 252 | 12K | Shared threat-pattern library for context window security scanning. This module is the single source of truth for prompt-injection / promptware / exfi |
| `tools/tirith_security.py` | python | 822 | 31K | Tirith pre-exec security scanning wrapper. Runs the tirith binary as a subprocess to scan commands for content-level threats (homograph URLs, pipe-to- |
| `tools/todo_tool.py` | python | 308 | 11K | Todo Tool Module - Planning & Task Management Provides an in-memory task list the agent uses to decompose complex tasks, track progress, and maintain  |
| `tools/tool_backend_helpers.py` | python | 182 | 6K | Shared helpers for tool backend selection. |
| `tools/tool_output_limits.py` | python | 110 | 4K | Configurable tool-output truncation limits. Ported from anomalyco/opencode PR #23770 (``feat(truncate): allow configuring tool output truncation limit |
| `tools/tool_result_storage.py` | python | 232 | 8K | Tool result persistence -- preserves large outputs instead of truncating. Defense against context-window overflow operates at three levels: 1. **Per-t |
| `tools/tool_search.py` | python | 735 | 27K | Progressive tool disclosure ("tool search") for Chiper Agent. When enabled, MCP and non-core plugin tools are replaced in the model-visible tools arra |
| `tools/transcription_tools.py` | python | 1798 | 69K | Transcription Tools Module Provides speech-to-text transcription with six providers: - **local** (default, free) — faster-whisper running locally, no  |
| `tools/tts_tool.py` | python | 2731 | 103K | Text-to-Speech Tool Module Built-in TTS providers: - Edge TTS (default, free, no API key): Microsoft Edge neural voices - ElevenLabs (premium): High-q |
| `tools/url_safety.py` | python | 402 | 16K | URL safety checks — blocks requests to private/internal network addresses. Prevents SSRF (Server-Side Request Forgery) where a malicious prompt or ski |
| `tools/video_generation_tool.py` | python | 562 | 21K | Video Generation Tool ===================== Single ``video_generate`` tool that dispatches to a plugin-registered video generation provider. Mirrors t |
| `tools/vision_tools.py` | python | 1591 | 63K | Vision Tools Module This module provides vision analysis tools that work with image URLs. Uses the centralized auxiliary vision router, which can sele |
| `tools/voice_mode.py` | python | 1218 | 46K | Voice Mode -- Push-to-talk audio recording and playback for the CLI. Provides audio capture via sounddevice, WAV encoding via stdlib wave, STT dispatc |
| `tools/web_tools.py` | python | 1377 | 57K | Standalone Web Tools Module This module provides generic web tools that work with multiple backend providers. Backend is selected during ``chiper tool |
| `tools/website_policy.py` | python | 282 | 10K | Website access policy helpers for URL-capable tools. This module loads a user-managed website blocklist from ~/.chiper/config.yaml and optional shared |
| `tools/write_approval.py` | python | 493 | 19K | Write-approval gate + pending store for memory and skill writes. Background ---------- The agent writes to two persistent stores that survive across s |
| `tools/x_search_tool.py` | python | 525 | 19K | X Search tool backed by xAI's built-in ``x_search`` Responses API tool. Authentication -------------- The tool registers when **either** xAI credentia |
| `tools/xai_http.py` | python | 128 | 5K | Shared helpers for direct xAI HTTP integrations. |
| `tools/yuanbao_tools.py` | python | 737 | 27K | yuanbao_tools.py - 元宝平台工具集 提供以下工具函数，供 chiper-agent 的 "chiper-yuanbao" toolset 使用： - get_group_info : 查询群基本信息（群名、群主、成员数） - query_group_members : 查询群成员（ |

### `tui_gateway/` — 8 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `tui_gateway/__init__.py` | python | 0 | 0B |  |
| `tui_gateway/entry.py` | python | 325 | 14K | symbols: def _install_sidecar_publisher, def _shutdown_grace_seconds, def _log_signal, def _log_exit |
| `tui_gateway/event_publisher.py` | python | 126 | 4K | Best-effort WebSocket publisher transport for the PTY-side gateway. The dashboard's `/api/pty` spawns `chiper --tui` as a child process, which spawns  |
| `tui_gateway/render.py` | python | 49 | 1K | Rendering bridge — routes TUI content through Python-side renderers. When agent.rich_output exists, its functions are used. When it doesn't, everythin |
| `tui_gateway/server.py` | python | 0 | 402K |  |
| `tui_gateway/slash_worker.py` | python | 137 | 4K | Persistent slash-command worker — one ChiperCLI per TUI session. Protocol: reads JSON lines from stdin {id, command}, writes {id, ok, output/error} to |
| `tui_gateway/transport.py` | python | 219 | 8K | Transport abstraction for the tui_gateway JSON-RPC server. Historically the gateway wrote every JSON frame directly to real stdout. This module decoup |
| `tui_gateway/ws.py` | python | 340 | 13K | WebSocket transport for the tui_gateway JSON-RPC server. Reuses :func:`tui_gateway.server.dispatch` verbatim so every RPC method, every slash command, |

### `ui-tui/` — 361 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `ui-tui/.gitignore` | other | 4 | 34B |  |
| `ui-tui/.prettierrc` | other | 11 | 203B |  |
| `ui-tui/README.md` | docs | 346 | 18K | Chiper TUI |
| `ui-tui/dist/entry.js` | js | 0 | 3.6M |  |
| `ui-tui/eslint.config.mjs` | js | 107 | 4K |  |
| `ui-tui/package.json` | json | 46 | 1K |  |
| `ui-tui/packages/chiper-ink/ambient.d.ts` | ts | 83 | 3K | <reference types="react" /> |
| `ui-tui/packages/chiper-ink/index.d.ts` | ts | 40 | 3K | <reference path="./ambient.d.ts" /> |
| `ui-tui/packages/chiper-ink/index.js` | js | 1 | 40B |  |
| `ui-tui/packages/chiper-ink/package.json` | json | 54 | 1K |  |
| `ui-tui/packages/chiper-ink/src/bootstrap/state.ts` | ts | 9 | 255B | symbols: export flushInteractionTime, export updateLastInteractionTime, export markScrollActivity, export getIsInteractive |
| `ui-tui/packages/chiper-ink/src/entry-exports.ts` | ts | 32 | 2K |  |
| `ui-tui/packages/chiper-ink/src/hooks/use-stderr.ts` | ts | 15 | 310B | symbols: export useStderr |
| `ui-tui/packages/chiper-ink/src/hooks/use-stdout.ts` | ts | 15 | 310B | symbols: export useStdout |
| `ui-tui/packages/chiper-ink/src/ink/Ansi.tsx` | ts | 435 | 33K | symbols: export Ansi |
| `ui-tui/packages/chiper-ink/src/ink/app-mouse.test.ts` | ts | 123 | 4K |  |
| `ui-tui/packages/chiper-ink/src/ink/app-rawmode-mouse.test.ts` | ts | 91 | 3K |  |
| `ui-tui/packages/chiper-ink/src/ink/bidi.ts` | ts | 145 | 4K | symbols: export reorderBidi |
| `ui-tui/packages/chiper-ink/src/ink/cache-eviction.ts` | ts | 45 | 1K | Unified cache eviction for the four hot Ink module-level caches: - widthCache       (stringWidth.ts) - wrapCache        (wrap-text.ts) - sliceCache    |
| `ui-tui/packages/chiper-ink/src/ink/clearTerminal.ts` | ts | 68 | 2K | symbols: export getClearTerminalSequence, export clearTerminal |
| `ui-tui/packages/chiper-ink/src/ink/colorize.test.ts` | ts | 60 | 2K |  |
| `ui-tui/packages/chiper-ink/src/ink/colorize.ts` | ts | 277 | 9K | symbols: export shouldUseRichEightBitDowngradeForLegacyAppleTerminal, export richEightBitColorNumber, export CHALK_BOOSTED_FOR_XTERMJS, export CHALK_C |
| `ui-tui/packages/chiper-ink/src/ink/components/AlternateScreen.tsx` | ts | 133 | 5K | symbols: export AlternateScreen |
| `ui-tui/packages/chiper-ink/src/ink/components/App.tsx` | ts | 855 | 101K | symbols: export App, export handleMouseEvent |
| `ui-tui/packages/chiper-ink/src/ink/components/AppContext.ts` | ts | 20 | 391B |  |
| `ui-tui/packages/chiper-ink/src/ink/components/Box.tsx` | ts | 294 | 22K |  |
| `ui-tui/packages/chiper-ink/src/ink/components/Button.tsx` | ts | 236 | 16K |  |
| `ui-tui/packages/chiper-ink/src/ink/components/ClockContext.tsx` | ts | 133 | 12K | symbols: export createClock, export ClockContext, export ClockProvider |
| `ui-tui/packages/chiper-ink/src/ink/components/CursorAdvanceContext.ts` | ts | 35 | 2K |  |
| `ui-tui/packages/chiper-ink/src/ink/components/CursorDeclarationContext.ts` | ts | 28 | 1K |  |
| `ui-tui/packages/chiper-ink/src/ink/components/ErrorOverview.tsx` | ts | 130 | 15K | symbols: export ErrorOverview |
| `ui-tui/packages/chiper-ink/src/ink/components/Link.tsx` | ts | 38 | 2K | symbols: export Link |
| `ui-tui/packages/chiper-ink/src/ink/components/Newline.tsx` | ts | 43 | 2K | symbols: export Newline |
| `ui-tui/packages/chiper-ink/src/ink/components/NoSelect.tsx` | ts | 73 | 6K | symbols: export NoSelect |
| `ui-tui/packages/chiper-ink/src/ink/components/RawAnsi.tsx` | ts | 61 | 5K | symbols: export RawAnsi |
| `ui-tui/packages/chiper-ink/src/ink/components/ScrollBox.tsx` | ts | 290 | 31K |  |
| `ui-tui/packages/chiper-ink/src/ink/components/Spacer.tsx` | ts | 23 | 2K | symbols: export Spacer |
| `ui-tui/packages/chiper-ink/src/ink/components/StdinContext.ts` | ts | 25 | 678B |  |
| `ui-tui/packages/chiper-ink/src/ink/components/TerminalFocusContext.tsx` | ts | 63 | 6K | symbols: export TerminalFocusProvider |
| `ui-tui/packages/chiper-ink/src/ink/components/TerminalSizeContext.tsx` | ts | 7 | 979B | symbols: export TerminalSizeContext |
| `ui-tui/packages/chiper-ink/src/ink/components/Text.test.ts` | ts | 38 | 2K |  |
| `ui-tui/packages/chiper-ink/src/ink/components/Text.tsx` | ts | 336 | 18K | symbols: export shouldUseAnsiDim, export dimColorFallback, export Text |
| `ui-tui/packages/chiper-ink/src/ink/constants.ts` | ts | 6 | 311B | Shared frame interval for render throttling and animations (~60fps). |
| `ui-tui/packages/chiper-ink/src/ink/cursor.ts` | ts | 5 | 68B |  |
| `ui-tui/packages/chiper-ink/src/ink/devtools.ts` | ts | 2 | 70B |  |
| `ui-tui/packages/chiper-ink/src/ink/dom.ts` | ts | 495 | 15K | symbols: export createNode, export appendChildNode, export insertBeforeNode, export removeChildNode |
| `ui-tui/packages/chiper-ink/src/ink/events/click-event.ts` | ts | 38 | 1K | symbols: export ClickEvent |
| `ui-tui/packages/chiper-ink/src/ink/events/cmd-shortcuts.test.ts` | ts | 65 | 2K |  |
| `ui-tui/packages/chiper-ink/src/ink/events/dispatcher.ts` | ts | 242 | 6K | symbols: export Dispatcher |
| `ui-tui/packages/chiper-ink/src/ink/events/emitter.ts` | ts | 40 | 1K | symbols: export EventEmitter |
| `ui-tui/packages/chiper-ink/src/ink/events/event-handlers.ts` | ts | 84 | 3K | symbols: export HANDLER_FOR_EVENT, export EVENT_HANDLER_PROPS |
| `ui-tui/packages/chiper-ink/src/ink/events/event.ts` | ts | 11 | 250B | symbols: export Event |
| `ui-tui/packages/chiper-ink/src/ink/events/focus-event.ts` | ts | 18 | 674B | symbols: export FocusEvent |
| `ui-tui/packages/chiper-ink/src/ink/events/input-event.ts` | ts | 176 | 6K | symbols: export InputEvent |
| `ui-tui/packages/chiper-ink/src/ink/events/keyboard-event.ts` | ts | 57 | 2K | symbols: export KeyboardEvent |
| `ui-tui/packages/chiper-ink/src/ink/events/mouse-event.ts` | ts | 18 | 407B | symbols: export MouseEvent |
| `ui-tui/packages/chiper-ink/src/ink/events/paste-event.ts` | ts | 10 | 239B | symbols: export PasteEvent |
| `ui-tui/packages/chiper-ink/src/ink/events/resize-event.ts` | ts | 12 | 312B | symbols: export ResizeEvent |
| `ui-tui/packages/chiper-ink/src/ink/events/terminal-event.ts` | ts | 107 | 2K | symbols: export TerminalEvent |
| `ui-tui/packages/chiper-ink/src/ink/events/terminal-focus-event.ts` | ts | 19 | 512B | symbols: export TerminalFocusEvent |
| `ui-tui/packages/chiper-ink/src/ink/focus.ts` | ts | 219 | 5K | symbols: export FocusManager, export getRootNode, export getFocusManager |
| `ui-tui/packages/chiper-ink/src/ink/frame.ts` | ts | 124 | 4K | symbols: export emptyFrame, export shouldClearScreen |
| `ui-tui/packages/chiper-ink/src/ink/get-max-width.ts` | ts | 27 | 1K |  |
| `ui-tui/packages/chiper-ink/src/ink/global.d.ts` | ts | 1 | 10B |  |
| `ui-tui/packages/chiper-ink/src/ink/hit-test.test.ts` | ts | 38 | 1K |  |
| `ui-tui/packages/chiper-ink/src/ink/hit-test.ts` | ts | 224 | 6K | symbols: export hitTest, export dispatchClick, export dispatchMouse, export dispatchHover |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-animation-frame.ts` | ts | 62 | 2K | symbols: export useAnimationFrame |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-app.ts` | ts | 9 | 252B |  |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-cursor-advance.ts` | ts | 33 | 1K | symbols: export useCursorAdvance |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-declared-cursor.ts` | ts | 75 | 3K | symbols: export useDeclaredCursor |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-external-process.ts` | ts | 27 | 572B | symbols: export withInkSuspended, export useExternalProcess |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-input.ts` | ts | 95 | 3K |  |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-interval.ts` | ts | 71 | 2K | symbols: export useAnimationTimer, export useInterval |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-search-highlight.ts` | ts | 56 | 2K | symbols: export useSearchHighlight |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-selection.ts` | ts | 101 | 4K | symbols: export useSelection, export useHasSelection |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-stdin.ts` | ts | 9 | 233B |  |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-tab-status.ts` | ts | 71 | 2K | symbols: export useTabStatus |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-terminal-focus.ts` | ts | 18 | 558B | symbols: export useTerminalFocus |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-terminal-title.ts` | ts | 34 | 1K | symbols: export useTerminalTitle |
| `ui-tui/packages/chiper-ink/src/ink/hooks/use-terminal-viewport.ts` | ts | 100 | 4K | symbols: export useTerminalViewport |
| `ui-tui/packages/chiper-ink/src/ink/hyperlinkHover.ts` | ts | 52 | 2K | symbols: export applyHyperlinkHoverHighlight |
| `ui-tui/packages/chiper-ink/src/ink/ink-cursor-advance.test.ts` | ts | 234 | 8K |  |
| `ui-tui/packages/chiper-ink/src/ink/ink-resize.test.ts` | ts | 50 | 1K |  |
| `ui-tui/packages/chiper-ink/src/ink/ink.tsx` | ts | 2705 | 268K | symbols: export Ink, export drainStdin |
| `ui-tui/packages/chiper-ink/src/ink/instances.ts` | ts | 10 | 410B | Store all instances of Ink (instance.js) to ensure that consecutive render() calls use the same instance of Ink and don't create a new one This map ha |
| `ui-tui/packages/chiper-ink/src/ink/layout/engine.ts` | ts | 6 | 177B | symbols: export createLayoutNode |
| `ui-tui/packages/chiper-ink/src/ink/layout/geometry.ts` | ts | 98 | 2K | symbols: export edges, export edges, export edges, export edges |
| `ui-tui/packages/chiper-ink/src/ink/layout/node.ts` | ts | 145 | 4K | -- Adapter interface for the layout engine (Yoga) |
| `ui-tui/packages/chiper-ink/src/ink/layout/yoga.ts` | ts | 313 | 7K | symbols: export YogaLayoutNode, export createYogaLayoutNode |
| `ui-tui/packages/chiper-ink/src/ink/line-width-cache.ts` | ts | 38 | 874B | symbols: export lineWidth, export lineWidthCacheSize, export evictLineWidthCache |
| `ui-tui/packages/chiper-ink/src/ink/log-update.test.ts` | ts | 223 | 7K |  |
| `ui-tui/packages/chiper-ink/src/ink/log-update.ts` | ts | 752 | 26K | symbols: export LogUpdate |
| `ui-tui/packages/chiper-ink/src/ink/lru.ts` | ts | 14 | 463B | Shared eviction for the hot Ink LRU caches (widthCache, wrapCache, sliceCache, lineWidthCache). Hot-path touch-on-read stays inlined per cache — only  |
| `ui-tui/packages/chiper-ink/src/ink/measure-element.ts` | ts | 23 | 418B |  |
| `ui-tui/packages/chiper-ink/src/ink/measure-text.ts` | ts | 50 | 1K |  |
| `ui-tui/packages/chiper-ink/src/ink/node-cache.ts` | ts | 53 | 2K | symbols: export nodeCache, export pendingClears, export addPendingClear, export consumeAbsoluteRemovedFlag |
| `ui-tui/packages/chiper-ink/src/ink/optimizer.ts` | ts | 99 | 3K | symbols: export optimize |
| `ui-tui/packages/chiper-ink/src/ink/output.ts` | ts | 845 | 26K | symbols: export Output |
| `ui-tui/packages/chiper-ink/src/ink/parse-keypress.test.ts` | ts | 133 | 5K |  |
| `ui-tui/packages/chiper-ink/src/ink/parse-keypress.ts` | ts | 848 | 23K | symbols: export DECRPM_STATUS, export INITIAL_STATE, export parseMultipleKeypresses, export nonAlphanumericKeys |
| `ui-tui/packages/chiper-ink/src/ink/reconciler.ts` | ts | 382 | 10K | symbols: export dispatcher, export recordYogaMs, export getLastYogaMs, export markCommitStart |
| `ui-tui/packages/chiper-ink/src/ink/render-border.ts` | ts | 206 | 6K | symbols: export CUSTOM_BORDER_STYLES |
| `ui-tui/packages/chiper-ink/src/ink/render-node-to-output.ts` | ts | 1582 | 63K | symbols: export resetLayoutShifted, export didLayoutShift, export didAbsoluteOverlayMove, export resetScrollHint |
| `ui-tui/packages/chiper-ink/src/ink/render-to-screen.ts` | ts | 236 | 8K | symbols: export renderToScreen, export scanPositions, export applyPositionedHighlight |
| `ui-tui/packages/chiper-ink/src/ink/renderer.ts` | ts | 169 | 7K | symbols: export createRenderer |
| `ui-tui/packages/chiper-ink/src/ink/root.ts` | ts | 204 | 6K | symbols: export forceRedraw, export renderSync, export createRoot |
| `ui-tui/packages/chiper-ink/src/ink/screen.ts` | ts | 1590 | 50K | symbols: export CharPool, export HyperlinkPool, export StylePool, export enum |
| `ui-tui/packages/chiper-ink/src/ink/searchHighlight.ts` | ts | 91 | 3K | symbols: export applySearchHighlight |
| `ui-tui/packages/chiper-ink/src/ink/selection.test.ts` | ts | 82 | 3K |  |
| `ui-tui/packages/chiper-ink/src/ink/selection.ts` | ts | 1143 | 36K | symbols: export createSelectionState, export startSelection, export updateSelection, export finishSelection |
| `ui-tui/packages/chiper-ink/src/ink/squash-text-nodes.ts` | ts | 74 | 2K | symbols: export squashTextNodesToSegments |
| `ui-tui/packages/chiper-ink/src/ink/stringWidth.ts` | ts | 341 | 9K | symbols: export stringWidth, export widthCacheSize, export evictWidthCache |
| `ui-tui/packages/chiper-ink/src/ink/styles.ts` | ts | 750 | 20K |  |
| `ui-tui/packages/chiper-ink/src/ink/supports-hyperlinks.ts` | ts | 51 | 2K | symbols: export ADDITIONAL_HYPERLINK_TERMINALS, export supportsHyperlinks |
| `ui-tui/packages/chiper-ink/src/ink/tabstops.ts` | ts | 44 | 1K | Tab expansion, inspired by Ghostty's Tabstops.zig Uses 8-column intervals (POSIX default, hardcoded in terminals like Ghostty) |
| `ui-tui/packages/chiper-ink/src/ink/terminal-focus-state.ts` | ts | 52 | 1K | Terminal focus state signal — non-React access to DECSET 1004 focus events. 'unknown' is the default for terminals that don't support focus reporting; |
| `ui-tui/packages/chiper-ink/src/ink/terminal-querier.ts` | ts | 222 | 8K | symbols: export decrqm, export da1, export da2, export kittyKeyboard |
| `ui-tui/packages/chiper-ink/src/ink/terminal.test.ts` | ts | 15 | 691B |  |
| `ui-tui/packages/chiper-ink/src/ink/terminal.ts` | ts | 299 | 9K | symbols: export isProgressReportingAvailable, export isSynchronizedOutputSupported, export setXtversionName, export isXtermJs |
| `ui-tui/packages/chiper-ink/src/ink/termio.ts` | ts | 42 | 1K |  |
| `ui-tui/packages/chiper-ink/src/ink/termio/ansi.ts` | ts | 75 | 1K | symbols: export C0, export ESC, export BEL, export SEP |
| `ui-tui/packages/chiper-ink/src/ink/termio/csi.ts` | ts | 334 | 9K | symbols: export CSI_PREFIX, export CSI_RANGE, export isCSIParam, export isCSIIntermediate |
| `ui-tui/packages/chiper-ink/src/ink/termio/dec.ts` | ts | 99 | 4K | symbols: export DEC, export decset, export decreset, export BSU |
| `ui-tui/packages/chiper-ink/src/ink/termio/esc.ts` | ts | 69 | 1K | symbols: export parseEsc |
| `ui-tui/packages/chiper-ink/src/ink/termio/osc.test.ts` | ts | 191 | 10K |  |
| `ui-tui/packages/chiper-ink/src/ink/termio/osc.ts` | ts | 724 | 25K | symbols: export OSC_PREFIX, export ST, export osc, export wrapForMultiplexer |
| `ui-tui/packages/chiper-ink/src/ink/termio/parser.ts` | ts | 467 | 11K | symbols: export Parser |
| `ui-tui/packages/chiper-ink/src/ink/termio/sgr.ts` | ts | 362 | 6K | symbols: export applySGR |
| `ui-tui/packages/chiper-ink/src/ink/termio/tokenize.test.ts` | ts | 185 | 6K |  |
| `ui-tui/packages/chiper-ink/src/ink/termio/tokenize.ts` | ts | 350 | 11K | symbols: export createTokenizer |
| `ui-tui/packages/chiper-ink/src/ink/termio/types.ts` | ts | 230 | 7K | symbols: export defaultStyle, export stylesEqual, export colorsEqual |
| `ui-tui/packages/chiper-ink/src/ink/useTerminalNotification.ts` | ts | 110 | 3K | symbols: export TerminalWriteContext, export TerminalWriteProvider, export useTerminalNotification |
| `ui-tui/packages/chiper-ink/src/ink/warn.ts` | ts | 15 | 316B | symbols: export ifNotInteger |
| `ui-tui/packages/chiper-ink/src/ink/widest-line.ts` | ts | 22 | 444B | symbols: export widestLine |
| `ui-tui/packages/chiper-ink/src/ink/wrap-text.test.ts` | ts | 17 | 548B |  |
| `ui-tui/packages/chiper-ink/src/ink/wrap-text.ts` | ts | 144 | 4K | symbols: export wrapText, export wrapCacheSize, export evictWrapCache |
| `ui-tui/packages/chiper-ink/src/ink/wrapAnsi.ts` | ts | 13 | 364B |  |
| `ui-tui/packages/chiper-ink/src/native-ts/yoga-layout/enums.ts` | ts | 112 | 3K | symbols: export Align, export BoxSizing, export Dimension, export Direction |
| `ui-tui/packages/chiper-ink/src/native-ts/yoga-layout/index.ts` | ts | 2326 | 58K | symbols: export Node, export getYogaCounters, export loadYoga |
| `ui-tui/packages/chiper-ink/src/utils/debug.ts` | ts | 6 | 106B | symbols: export logForDebugging |
| `ui-tui/packages/chiper-ink/src/utils/earlyInput.ts` | ts | 131 | 2K | symbols: export startCapturingEarlyInput, export stopCapturingEarlyInput, export consumeEarlyInput, export hasEarlyInput |
| `ui-tui/packages/chiper-ink/src/utils/env.ts` | ts | 66 | 2K | symbols: export env, export supportsOsc52Clipboard |
| `ui-tui/packages/chiper-ink/src/utils/envUtils.ts` | ts | 13 | 267B | symbols: export isEnvTruthy |
| `ui-tui/packages/chiper-ink/src/utils/execFileNoThrow.test.ts` | ts | 146 | 6K |  |
| `ui-tui/packages/chiper-ink/src/utils/execFileNoThrow.ts` | ts | 115 | 3K | symbols: export execFileNoThrow |
| `ui-tui/packages/chiper-ink/src/utils/fullscreen.ts` | ts | 3 | 161B | symbols: export isMouseClicksDisabled |
| `ui-tui/packages/chiper-ink/src/utils/intl.ts` | ts | 87 | 2K | symbols: export getGraphemeSegmenter, export firstGrapheme, export lastGrapheme, export getWordSegmenter |
| `ui-tui/packages/chiper-ink/src/utils/log.ts` | ts | 7 | 136B | symbols: export logError |
| `ui-tui/packages/chiper-ink/src/utils/semver.ts` | ts | 57 | 1K | symbols: export gt, export gte, export lt, export lte |
| `ui-tui/packages/chiper-ink/src/utils/sliceAnsi.ts` | ts | 106 | 3K | symbols: export sliceAnsi, export sliceCacheSize, export evictSliceCache |
| `ui-tui/packages/chiper-ink/text-input.d.ts` | ts | 2 | 108B |  |
| `ui-tui/packages/chiper-ink/text-input.js` | js | 1 | 64B |  |
| `ui-tui/scripts/build.mjs` | js | 61 | 2K | Bundles src/entry.tsx into a single self-contained dist/entry.js. No runtime node_modules needed. |
| `ui-tui/scripts/profile-tui.mjs` | js | 121 | 5K |  |
| `ui-tui/src/__tests__/activeSessionSwitcher.test.ts` | ts | 204 | 9K |  |
| `ui-tui/src/__tests__/appChromeStatusRule.test.tsx` | ts | 330 | 10K |  |
| `ui-tui/src/__tests__/appChromeStatusRuleDevCredits.test.tsx` | ts | 73 | 2K |  |
| `ui-tui/src/__tests__/approvalAction.test.ts` | ts | 61 | 3K |  |
| `ui-tui/src/__tests__/asCommandDispatch.test.ts` | ts | 38 | 1K |  |
| `ui-tui/src/__tests__/blockLayout.test.ts` | ts | 122 | 5K |  |
| `ui-tui/src/__tests__/brandingMcpCount.test.ts` | ts | 111 | 4K |  |
| `ui-tui/src/__tests__/clipboard.test.ts` | ts | 369 | 11K |  |
| `ui-tui/src/__tests__/completionApply.test.ts` | ts | 51 | 2K |  |
| `ui-tui/src/__tests__/constants.test.ts` | ts | 53 | 2K |  |
| `ui-tui/src/__tests__/createGatewayEventHandler.test.ts` | ts | 1564 | 60K |  |
| `ui-tui/src/__tests__/createSlashHandler.test.ts` | ts | 849 | 29K |  |
| `ui-tui/src/__tests__/creditsCommand.test.ts` | ts | 144 | 5K |  |
| `ui-tui/src/__tests__/cursorDriftRegression.test.ts` | ts | 114 | 5K |  |
| `ui-tui/src/__tests__/details.test.ts` | ts | 115 | 5K |  |
| `ui-tui/src/__tests__/emoji.test.ts` | ts | 64 | 3K |  |
| `ui-tui/src/__tests__/externalLink.test.ts` | ts | 144 | 5K |  |
| `ui-tui/src/__tests__/forceTruecolor.test.ts` | ts | 191 | 6K |  |
| `ui-tui/src/__tests__/gatewayClient.test.ts` | ts | 375 | 11K |  |
| `ui-tui/src/__tests__/gatewayRecovery.test.ts` | ts | 47 | 2K |  |
| `ui-tui/src/__tests__/markdown.test.ts` | ts | 331 | 12K |  |
| `ui-tui/src/__tests__/mathUnicode.test.ts` | ts | 293 | 12K |  |
| `ui-tui/src/__tests__/memoryMonitor.test.ts` | ts | 102 | 4K |  |
| `ui-tui/src/__tests__/messageLine.test.ts` | ts | 19 | 929B |  |
| `ui-tui/src/__tests__/messages.test.ts` | ts | 92 | 3K |  |
| `ui-tui/src/__tests__/orchestratorPromptSession.test.ts` | ts | 64 | 2K |  |
| `ui-tui/src/__tests__/osc52.test.ts` | ts | 67 | 2K |  |
| `ui-tui/src/__tests__/parentLog.test.ts` | ts | 75 | 3K |  |
| `ui-tui/src/__tests__/paths.test.ts` | ts | 110 | 3K |  |
| `ui-tui/src/__tests__/platform.test.ts` | ts | 556 | 29K |  |
| `ui-tui/src/__tests__/precisionWheel.test.ts` | ts | 44 | 1K |  |
| `ui-tui/src/__tests__/prompt.test.ts` | ts | 31 | 1K |  |
| `ui-tui/src/__tests__/providers.test.ts` | ts | 65 | 2K |  |
| `ui-tui/src/__tests__/reasoning.test.ts` | ts | 76 | 3K |  |
| `ui-tui/src/__tests__/rpc.test.ts` | ts | 27 | 827B |  |
| `ui-tui/src/__tests__/scroll.test.ts` | ts | 99 | 3K |  |
| `ui-tui/src/__tests__/slashParity.test.ts` | ts | 123 | 3K |  |
| `ui-tui/src/__tests__/spawnHistoryStore.test.ts` | ts | 46 | 1K |  |
| `ui-tui/src/__tests__/stateIsolation.test.ts` | ts | 46 | 1K |  |
| `ui-tui/src/__tests__/statusBarTicker.test.ts` | ts | 18 | 511B |  |
| `ui-tui/src/__tests__/statusRule.test.ts` | ts | 120 | 4K |  |
| `ui-tui/src/__tests__/streamingMarkdown.test.ts` | ts | 121 | 5K |  |
| `ui-tui/src/__tests__/subagentTree.test.ts` | ts | 407 | 12K |  |
| `ui-tui/src/__tests__/syntax.test.ts` | ts | 45 | 1K |  |
| `ui-tui/src/__tests__/terminalModes.test.ts` | ts | 61 | 3K |  |
| `ui-tui/src/__tests__/terminalParity.test.ts` | ts | 77 | 2K |  |
| `ui-tui/src/__tests__/terminalSetup.test.ts` | ts | 386 | 14K |  |
| `ui-tui/src/__tests__/termux.test.ts` | ts | 35 | 1K |  |
| `ui-tui/src/__tests__/termuxComposerLayout.test.ts` | ts | 40 | 2K |  |
| `ui-tui/src/__tests__/text.test.ts` | ts | 256 | 8K |  |
| `ui-tui/src/__tests__/textInputBurstInput.test.ts` | ts | 40 | 1K |  |
| `ui-tui/src/__tests__/textInputCursorSourceOfTruth.test.ts` | ts | 50 | 3K |  |
| `ui-tui/src/__tests__/textInputFastEcho.test.ts` | ts | 200 | 9K |  |
| `ui-tui/src/__tests__/textInputLineNav.test.ts` | ts | 55 | 2K |  |
| `ui-tui/src/__tests__/textInputPassThrough.test.ts` | ts | 59 | 3K |  |
| `ui-tui/src/__tests__/textInputRightClick.test.ts` | ts | 48 | 1K |  |
| `ui-tui/src/__tests__/textInputWrap.test.ts` | ts | 151 | 6K |  |
| `ui-tui/src/__tests__/theme.test.ts` | ts | 311 | 12K |  |
| `ui-tui/src/__tests__/turnControllerNotice.test.ts` | ts | 43 | 2K |  |
| `ui-tui/src/__tests__/turnStore.test.ts` | ts | 66 | 2K |  |
| `ui-tui/src/__tests__/useCompletion.test.ts` | ts | 35 | 1K |  |
| `ui-tui/src/__tests__/useComposerState.test.ts` | ts | 59 | 2K |  |
| `ui-tui/src/__tests__/useConfigSync.test.ts` | ts | 460 | 16K |  |
| `ui-tui/src/__tests__/useInputHandlers.test.ts` | ts | 77 | 3K |  |
| `ui-tui/src/__tests__/useQueue.test.ts` | ts | 28 | 678B |  |
| `ui-tui/src/__tests__/useSessionLifecycle.test.ts` | ts | 60 | 2K |  |
| `ui-tui/src/__tests__/useVirtualHistoryHeights.test.ts` | ts | 39 | 1K |  |
| `ui-tui/src/__tests__/viewport.test.ts` | ts | 58 | 2K |  |
| `ui-tui/src/__tests__/viewportStore.test.ts` | ts | 85 | 2K |  |
| `ui-tui/src/__tests__/virtualHeights.test.ts` | ts | 104 | 4K |  |
| `ui-tui/src/__tests__/virtualHistoryClamp.test.ts` | ts | 19 | 730B |  |
| `ui-tui/src/__tests__/virtualHistoryOffsetCache.test.ts` | ts | 282 | 9K |  |
| `ui-tui/src/__tests__/wheelAccel.test.ts` | ts | 138 | 3K |  |
| `ui-tui/src/app.tsx` | ts | 25 | 805B | symbols: export App |
| `ui-tui/src/app/createGatewayEventHandler.ts` | ts | 921 | 29K | symbols: export createGatewayEventHandler |
| `ui-tui/src/app/createSlashHandler.ts` | ts | 143 | 4K | symbols: export createSlashHandler |
| `ui-tui/src/app/delegationStore.ts` | ts | 77 | 2K | symbols: export $delegationState, export getDelegationState, export patchDelegationState, export resetDelegationState |
| `ui-tui/src/app/gatewayContext.tsx` | ts | 19 | 521B | symbols: export GatewayProvider, export useGateway |
| `ui-tui/src/app/gatewayRecovery.ts` | ts | 35 | 2K | Crash-recovery budget for the gateway exit handler. A gateway that crash-loops on startup must not let the TUI spawn-storm, so respawn+resume attempts |
| `ui-tui/src/app/inputSelectionStore.ts` | ts | 15 | 386B | symbols: export $inputSelection, export setInputSelection, export getInputSelection |
| `ui-tui/src/app/interfaces.ts` | ts | 417 | 12K | symbols: export INDICATOR_STYLES, export DEFAULT_INDICATOR_STYLE |
| `ui-tui/src/app/overlayStore.ts` | ts | 55 | 2K | symbols: export $overlayState, export $isBlocked, export getOverlayState, export patchOverlayState |
| `ui-tui/src/app/scroll.ts` | ts | 71 | 2K | symbols: export scrollWithSelectionBy |
| `ui-tui/src/app/setupHandoff.ts` | ts | 54 | 1K | symbols: export runExternalSetup |
| `ui-tui/src/app/slash/commands/core.ts` | ts | 636 | 18K | symbols: export coreCommands |
| `ui-tui/src/app/slash/commands/credits.ts` | ts | 57 | 2K | symbols: export creditsCommands |
| `ui-tui/src/app/slash/commands/debug.ts` | ts | 48 | 1K | symbols: export debugCommands |
| `ui-tui/src/app/slash/commands/ops.ts` | ts | 745 | 23K | symbols: export opsCommands |
| `ui-tui/src/app/slash/commands/session.ts` | ts | 598 | 19K | symbols: export sessionCommands |
| `ui-tui/src/app/slash/commands/setup.ts` | ts | 20 | 623B | symbols: export setupCommands |
| `ui-tui/src/app/slash/registry.ts` | ts | 22 | 765B | symbols: export SLASH_COMMANDS, export findSlashCommand |
| `ui-tui/src/app/slash/types.ts` | ts | 21 | 555B |  |
| `ui-tui/src/app/spawnHistoryStore.ts` | ts | 159 | 5K | symbols: export $spawnHistory, export $spawnDiff, export getSpawnHistory, export getSpawnDiff |
| `ui-tui/src/app/turnController.ts` | ts | 1009 | 32K | symbols: export turnController |
| `ui-tui/src/app/turnStore.ts` | ts | 85 | 2K | symbols: export $turnState, export getTurnState, export useTurnSelector, export patchTurnState |
| `ui-tui/src/app/uiStore.ts` | ts | 46 | 1K | symbols: export $uiState, export $uiTheme, export $uiSessionId, export getUiState |
| `ui-tui/src/app/useComposerState.ts` | ts | 367 | 10K | symbols: export looksLikeDroppedPath, export useComposerState |
| `ui-tui/src/app/useConfigSync.ts` | ts | 288 | 9K | symbols: export normalizeStatusBar, export normalizeBusyInputMode, export normalizeIndicatorStyle, export normalizeMouseTracking |
| `ui-tui/src/app/useInputHandlers.ts` | ts | 580 | 19K | symbols: export shouldFallThroughForScroll, export applyVoiceRecordResponse, export useInputHandlers |
| `ui-tui/src/app/useLongRunToolCharms.ts` | ts | 69 | 2K | symbols: export useLongRunToolCharms |
| `ui-tui/src/app/useMainApp.ts` | ts | 1130 | 35K | symbols: export startPromptLiveSession, export useMainApp |
| `ui-tui/src/app/useSessionLifecycle.ts` | ts | 375 | 11K | symbols: export writeActiveSessionFile, export liveSessionInflightMessages, export hydrateLiveSessionInflight, export useSessionLifecycle |
| `ui-tui/src/app/useSubmission.ts` | ts | 421 | 13K | symbols: export useSubmission |
| `ui-tui/src/banner.ts` | ts | 93 | 5K | symbols: export parseRichMarkup, export LOGO_WIDTH, export CADUCEUS_WIDTH, export logo |
| `ui-tui/src/components/activeSessionSwitcher.tsx` | ts | 915 | 28K | symbols: export fixedSessionColumnStyle, export activeSessionCountLabel, export sessionsCountLabel, export sessionRowKindAt |
| `ui-tui/src/components/agentsOverlay.tsx` | ts | 1073 | 35K | symbols: export AgentsOverlay, export closeAgentsOverlay, export openAgentsOverlay |
| `ui-tui/src/components/appChrome.tsx` | ts | 785 | 28K | symbols: export VERB_PAD_LEN, export padVerb, export MAX_DURATION_WIDTH, export busyIndicatorWidth |
| `ui-tui/src/components/appLayout.tsx` | ts | 454 | 15K | symbols: export AppLayout |
| `ui-tui/src/components/appOverlays.tsx` | ts | 250 | 8K | symbols: export PromptZone, export FloatingOverlays |
| `ui-tui/src/components/branding.tsx` | ts | 478 | 15K | symbols: export ArtLines, export Banner, export SessionPanel, export Panel |
| `ui-tui/src/components/fpsOverlay.tsx` | ts | 30 | 883B | FPS counter overlay (CHIPER_TUI_FPS=1). Zero-cost when disabled. |
| `ui-tui/src/components/helpHint.tsx` | ts | 73 | 2K | symbols: export HelpHint |
| `ui-tui/src/components/markdown.tsx` | ts | 1119 | 34K | symbols: export MEDIA_LINE_RE, export AUDIO_DIRECTIVE_RE, export INLINE_RE, export stripInlineMarkup |
| `ui-tui/src/components/maskedPrompt.tsx` | ts | 34 | 825B | symbols: export MaskedPrompt |
| `ui-tui/src/components/messageLine.tsx` | ts | 259 | 9K | symbols: export MessageLine, export shouldShowResponseSeparator |
| `ui-tui/src/components/modelPicker.tsx` | ts | 646 | 20K | symbols: export ModelPicker |
| `ui-tui/src/components/overlayControls.tsx` | ts | 50 | 1K | symbols: export useOverlayKeys, export OverlayHint, export windowOffset, export windowItems |
| `ui-tui/src/components/pluginsHub.tsx` | ts | 238 | 6K | symbols: export PluginsHub |
| `ui-tui/src/components/prompts.tsx` | ts | 290 | 8K | symbols: export approvalAction, export ApprovalPrompt, export ClarifyPrompt, export ConfirmPrompt |
| `ui-tui/src/components/queuedMessages.tsx` | ts | 64 | 2K | symbols: export QUEUE_WINDOW, export getQueueWindow, export QueuedMessages |
| `ui-tui/src/components/skillsHub.tsx` | ts | 308 | 8K | symbols: export SkillsHub |
| `ui-tui/src/components/streamingAssistant.tsx` | ts | 118 | 4K | symbols: export StreamingAssistant, export LiveTodoPanel |
| `ui-tui/src/components/streamingMarkdown.tsx` | ts | 174 | 6K | StreamingMd — incremental markdown renderer for in-flight assistant text. Naive approach (render <Md text={full}/>) re-tokenizes the entire message on |
| `ui-tui/src/components/textInput.tsx` | ts | 1340 | 36K | symbols: export applyPrintableInsert, export shouldRouteMultiCharInputAsPaste, export shouldPreserveCtrlJNewline, export lineNav |
| `ui-tui/src/components/themed.tsx` | ts | 30 | 878B | symbols: export Fg |
| `ui-tui/src/components/thinking.tsx` | ts | 1224 | 32K | symbols: export Spinner, export Thinking, export ToolTrail |
| `ui-tui/src/components/todoPanel.tsx` | ts | 93 | 3K | symbols: export TodoPanel |
| `ui-tui/src/config/env.ts` | ts | 68 | 3K | symbols: export TERMUX_TUI_MODE, export STARTUP_RESUME_ID, export STARTUP_QUERY, export STARTUP_IMAGE |
| `ui-tui/src/config/limits.ts` | ts | 26 | 1K | symbols: export LARGE_PASTE, export LIVE_RENDER_MAX_CHARS, export LIVE_RENDER_MAX_LINES, export VERBOSE_TRAIL_MAX_CHARS |
| `ui-tui/src/config/timing.ts` | ts | 6 | 227B | symbols: export STREAM_BATCH_MS, export STREAM_IDLE_BATCH_MS, export STREAM_SCROLL_BATCH_MS, export STREAM_TYPING_BATCH_MS |
| `ui-tui/src/content/charms.ts` | ts | 1 | 103B | symbols: export LONG_RUN_CHARMS |
| `ui-tui/src/content/faces.ts` | ts | 17 | 304B | symbols: export FACES |
| `ui-tui/src/content/fortunes.ts` | ts | 30 | 1K | symbols: export randomFortune, export dailyFortune |
| `ui-tui/src/content/hotkeys.ts` | ts | 37 | 1K | symbols: export HOTKEYS |
| `ui-tui/src/content/placeholders.ts` | ts | 13 | 346B | symbols: export PLACEHOLDERS, export PLACEHOLDER |
| `ui-tui/src/content/setup.ts` | ts | 17 | 483B | symbols: export SETUP_REQUIRED_TITLE, export buildSetupRequiredSections |
| `ui-tui/src/content/verbs.ts` | ts | 38 | 791B | symbols: export TOOL_VERBS, export VERBS |
| `ui-tui/src/domain/blockLayout.ts` | ts | 146 | 5K | symbols: export messageGroup, export hasLeadGap, export blockRenders, export prevRenderedMsg |
| `ui-tui/src/domain/details.ts` | ts | 76 | 3K | symbols: export SECTION_NAMES, export parseDetailsMode, export isSectionName, export resolveDetailsMode |
| `ui-tui/src/domain/messages.ts` | ts | 91 | 2K | symbols: export introMsg, export imageTokenMeta, export attachedImageNotice, export userDisplay |
| `ui-tui/src/domain/paths.ts` | ts | 40 | 1K | symbols: export shortCwd, export fmtCwdBranch, export composeTabTitle |
| `ui-tui/src/domain/providers.ts` | ts | 11 | 374B | symbols: export providerDisplayNames |
| `ui-tui/src/domain/roles.ts` | ts | 9 | 501B | symbols: export ROLE |
| `ui-tui/src/domain/slash.ts` | ts | 50 | 2K | symbols: export TUI_SESSION_MODEL_FLAG, export looksLikeSlashCommand, export parseSlashCommand, export applyCompletion |
| `ui-tui/src/domain/usage.ts` | ts | 3 | 113B | symbols: export ZERO |
| `ui-tui/src/domain/viewport.ts` | ts | 51 | 1K | symbols: export stickyPromptFromViewport |
| `ui-tui/src/entry.tsx` | ts | 140 | 6K | Must be first import. If the user explicitly opts into truecolor, this nudges chalk / supports-color before either package is initialized. |
| `ui-tui/src/gatewayClient.ts` | ts | 744 | 22K | symbols: export GatewayClient |
| `ui-tui/src/gatewayTypes.ts` | ts | 603 | 16K |  |
| `ui-tui/src/hooks/useCompletion.ts` | ts | 112 | 3K | symbols: export completionRequestForInput, export useCompletion |
| `ui-tui/src/hooks/useGitBranch.ts` | ts | 72 | 2K | symbols: export useGitBranch |
| `ui-tui/src/hooks/useInputHistory.ts` | ts | 11 | 398B | symbols: export useInputHistory |
| `ui-tui/src/hooks/useQueue.ts` | ts | 76 | 2K | symbols: export removeAtInPlace, export useQueue |
| `ui-tui/src/hooks/useVirtualHistory.ts` | ts | 554 | 20K | symbols: export virtualHistorySnapshotKey, export shouldSetVirtualClamp, export ensureVirtualItemHeight, export useVirtualHistory |
| `ui-tui/src/lib/circularBuffer.ts` | ts | 48 | 994B | symbols: export CircularBuffer |
| `ui-tui/src/lib/clipboard.ts` | ts | 182 | 6K | symbols: export isUsableClipboardText, export readClipboardText, export writeClipboardText |
| `ui-tui/src/lib/editor.test.ts` | ts | 74 | 2K |  |
| `ui-tui/src/lib/editor.ts` | ts | 47 | 1K | symbols: export resolveEditor |
| `ui-tui/src/lib/emoji.ts` | ts | 55 | 3K | symbols: export ensureEmojiPresentation |
| `ui-tui/src/lib/externalCli.ts` | ts | 16 | 498B | symbols: export launchChiperCommand |
| `ui-tui/src/lib/externalLink.ts` | ts | 434 | 10K | symbols: export normalizeExternalUrl, export hostPathLabel, export urlSlugTitleLabel, export isTitleFetchable |
| `ui-tui/src/lib/forceTruecolor.ts` | ts | 60 | 2K | symbols: export shouldForceTruecolor, export shouldDowngradeAppleTerminalTruecolor |
| `ui-tui/src/lib/fpsStore.ts` | ts | 51 | 1K | Tiny FPS tracker fed by ink's onFrame callback. Each entry is an Ink frame (React commit + drain-only frames) — the right notion for user-perceived mo |
| `ui-tui/src/lib/fuzzy.test.ts` | ts | 109 | 4K |  |
| `ui-tui/src/lib/fuzzy.ts` | ts | 177 | 5K | Lightweight fuzzy subsequence scorer for picker filtering. Matches a query as an ordered subsequence of the target (so `g4o` matches `gpt-4o`) and sco |
| `ui-tui/src/lib/gracefulExit.ts` | ts | 47 | 1K | symbols: export setupGracefulExit |
| `ui-tui/src/lib/history.ts` | ts | 82 | 1K | symbols: export load, export append |
| `ui-tui/src/lib/inputMetrics.ts` | ts | 203 | 7K | symbols: export COMPOSER_PROMPT_GAP_WIDTH, export cursorLayout, export offsetFromPosition, export inputVisualHeight |
| `ui-tui/src/lib/liveProgress.test.ts` | ts | 116 | 4K |  |
| `ui-tui/src/lib/liveProgress.ts` | ts | 79 | 2K | symbols: export countPendingTodos, export isTodoDone, export isToolShelfMessage, export canHoldToolShelf |
| `ui-tui/src/lib/mathUnicode.ts` | ts | 770 | 20K | Best-effort LaTeX → Unicode for inline / display math captured by the markdown renderer. The terminal can't typeset LaTeX, but Unicode covers most of  |
| `ui-tui/src/lib/memory.test.ts` | ts | 162 | 5K |  |
| `ui-tui/src/lib/memory.ts` | ts | 246 | 9K | symbols: export captureMemoryDiagnostics, export performHeapDump, export formatBytes |
| `ui-tui/src/lib/memoryMonitor.ts` | ts | 184 | 7K | symbols: export startMemoryMonitor |
| `ui-tui/src/lib/messages.test.ts` | ts | 29 | 1K |  |
| `ui-tui/src/lib/messages.ts` | ts | 8 | 384B | symbols: export appendTranscriptMessage, export upsert |
| `ui-tui/src/lib/openExternalUrl.test.ts` | ts | 217 | 9K |  |
| `ui-tui/src/lib/openExternalUrl.ts` | ts | 158 | 6K | symbols: export openExternalUrl, export parseSafeUrl, export openCommand |
| `ui-tui/src/lib/osc52.ts` | ts | 73 | 2K | symbols: export OSC52_CLIPBOARD_QUERY, export buildOsc52ClipboardQuery, export parseOsc52ClipboardData, export readOsc52Clipboard |
| `ui-tui/src/lib/parentLog.ts` | ts | 57 | 3K | symbols: export recordParentLifecycle |
| `ui-tui/src/lib/perfPane.tsx` | ts | 107 | 3K | Perf instrumentation for the full render pipeline. PerfPane (React.Profiler)  → per-pane commit times logFrameEvent (ink.onFrame) → yoga / renderer /  |
| `ui-tui/src/lib/platform.ts` | ts | 409 | 17K | symbols: export isMac, export isActionMod, export isMacActionFallback, export isAction |
| `ui-tui/src/lib/precisionWheel.ts` | ts | 48 | 1K | symbols: export initPrecisionWheel, export computePrecisionWheelStep |
| `ui-tui/src/lib/prompt.ts` | ts | 35 | 1K | symbols: export composerPromptText |
| `ui-tui/src/lib/reasoning.ts` | ts | 55 | 1K | symbols: export splitReasoning, export hasReasoningTag |
| `ui-tui/src/lib/rpc.ts` | ts | 49 | 1K | symbols: export asRpcResult, export asCommandDispatch, export rpcErrorMessage |
| `ui-tui/src/lib/subagentTree.ts` | ts | 355 | 10K | symbols: export buildSubagentTree, export aggregate, export widthByDepth, export treeTotals |
| `ui-tui/src/lib/syntax.ts` | ts | 117 | 3K | symbols: export isHighlightable, export highlightLine |
| `ui-tui/src/lib/terminalModes.ts` | ts | 51 | 1K | symbols: export TERMINAL_MODE_RESET, export resetTerminalModes |
| `ui-tui/src/lib/terminalParity.ts` | ts | 78 | 2K | symbols: export detectMacTerminalContext, export terminalParityHints |
| `ui-tui/src/lib/terminalSetup.ts` | ts | 444 | 11K | symbols: export detectVSCodeLikeTerminal, export stripJsonComments, export isRemoteShellSession, export getVSCodeStyleConfigDir |
| `ui-tui/src/lib/termux.ts` | ts | 29 | 808B | symbols: export isTermuxEnv, export isTermuxTuiMode |
| `ui-tui/src/lib/text.test.ts` | ts | 49 | 2K |  |
| `ui-tui/src/lib/text.ts` | ts | 366 | 11K | symbols: export stripAnsi, export sanitizeAnsiForRender, export hasAnsi, export compactPreview |
| `ui-tui/src/lib/todo.test.ts` | ts | 21 | 716B |  |
| `ui-tui/src/lib/todo.ts` | ts | 9 | 406B | symbols: export todoGlyph, export todoTone |
| `ui-tui/src/lib/viewportStore.ts` | ts | 124 | 3K | symbols: export getViewportSnapshot, export viewportSnapshotKey, export getScrollbarSnapshot, export scrollbarSnapshotKey |
| `ui-tui/src/lib/virtualHeights.ts` | ts | 158 | 5K | symbols: export messageHeightKey, export wrappedLines, export estimatedMsgHeight |
| `ui-tui/src/lib/wheelAccel.ts` | ts | 190 | 6K | Wheel-scroll acceleration state machine. One event = 1 row feels sluggish on trackpads (200+ ev/s) and sustained mouse-wheel; one event = 6 rows telep |
| `ui-tui/src/protocol/interpolation.ts` | ts | 3 | 113B | symbols: export INTERPOLATION_RE, export hasInterpolation |
| `ui-tui/src/protocol/paste.ts` | ts | 1 | 51B | symbols: export PASTE_SNIPPET_RE |
| `ui-tui/src/theme.ts` | ts | 589 | 17K | symbols: export DARK_THEME, export LIGHT_THEME, export detectLightMode, export normalizeThemeForAnsiLightTerminal |
| `ui-tui/src/types.ts` | ts | 217 | 5K |  |
| `ui-tui/src/types/chiper-ink.d.ts` | ts | 176 | 6K | symbols: export Box, export AlternateScreen, export Ansi, export Link |
| `ui-tui/tsconfig.build.json` | json | 8 | 135B |  |
| `ui-tui/tsconfig.json` | json | 20 | 528B |  |
| `ui-tui/vitest.config.ts` | ts | 7 | 137B |  |

### `web/` — 113 file

| file | kind | LOC | size | role |
|---|---|---|---|---|
| `web/README.md` | docs | 104 | 6K | Chiper Agent — Web UI |
| `web/eslint.config.js` | js | 23 | 616B |  |
| `web/index.html` | other | 20 | 684B |  |
| `web/package.json` | json | 53 | 1K |  |
| `web/public/apple-touch-icon.png` | asset | 0 | 70K |  |
| `web/public/favicon.ico` | asset | 0 | 193K |  |
| `web/public/fonts-terminal/JetBrainsMono-Bold.woff2` | asset | 0 | 92K |  |
| `web/public/fonts-terminal/JetBrainsMono-Italic.woff2` | asset | 0 | 94K |  |
| `web/public/fonts-terminal/JetBrainsMono-Regular.woff2` | asset | 0 | 90K |  |
| `web/public/icon-512.png` | asset | 0 | 479K |  |
| `web/src/App.tsx` | ts | 1272 | 39K | symbols: export App |
| `web/src/components/AuthWidget.tsx` | ts | 150 | 5K | symbols: export AuthWidget |
| `web/src/components/AutoField.tsx` | ts | 206 | 6K | symbols: export AutoField |
| `web/src/components/AutomationBlueprints.tsx` | ts | 222 | 7K | symbols: export AutomationBlueprints |
| `web/src/components/Backdrop.tsx` | ts | 154 | 7K | symbols: export Backdrop |
| `web/src/components/ChatSidebar.tsx` | ts | 411 | 13K | symbols: export ChatSidebar |
| `web/src/components/ConfirmDialog.tsx` | ts | 122 | 3K | symbols: export ConfirmDialog |
| `web/src/components/DeleteConfirmDialog.tsx` | ts | 40 | 843B | symbols: export DeleteConfirmDialog |
| `web/src/components/LanguageSwitcher.tsx` | ts | 186 | 6K | symbols: export LanguageSwitcher |
| `web/src/components/Markdown.tsx` | ts | 383 | 11K | symbols: export Markdown |
| `web/src/components/ModelInfoCard.tsx` | ts | 112 | 4K | symbols: export ModelInfoCard |
| `web/src/components/ModelPickerDialog.tsx` | ts | 609 | 18K | symbols: export ModelPickerDialog |
| `web/src/components/OAuthLoginModal.tsx` | ts | 374 | 13K | symbols: export OAuthLoginModal |
| `web/src/components/OAuthProvidersCard.tsx` | ts | 287 | 10K | symbols: export OAuthProvidersCard |
| `web/src/components/PlatformsCard.tsx` | ts | 97 | 3K | symbols: export PlatformsCard |
| `web/src/components/ProfileScopeBanner.tsx` | ts | 30 | 1K | symbols: export ProfileScopeBanner |
| `web/src/components/ProfileSwitcher.tsx` | ts | 67 | 2K | symbols: export ProfileSwitcher |
| `web/src/components/ScheduleBuilder.tsx` | ts | 273 | 9K | symbols: export ScheduleBuilder |
| `web/src/components/SidebarFooter.tsx` | ts | 42 | 1K | symbols: export SidebarFooter |
| `web/src/components/SidebarStatusStrip.tsx` | ts | 72 | 2K | symbols: export SidebarStatusStrip, export gatewayLine |
| `web/src/components/SkillEditorDialog.tsx` | ts | 215 | 7K | symbols: export SkillEditorDialog |
| `web/src/components/SlashPopover.tsx` | ts | 171 | 5K | symbols: export SlashPopover |
| `web/src/components/ThemeSwitcher.tsx` | ts | 368 | 12K | symbols: export ThemeSwitcher |
| `web/src/components/ToolCall.tsx` | ts | 228 | 7K | symbols: export ToolCall |
| `web/src/components/ToolsetConfigDrawer.tsx` | ts | 451 | 17K | symbols: export ToolsetConfigDrawer |
| `web/src/contexts/PageHeaderProvider.tsx` | ts | 139 | 5K | symbols: export PageHeaderProvider |
| `web/src/contexts/ProfileProvider.tsx` | ts | 137 | 5K | symbols: export ProfileProvider |
| `web/src/contexts/SystemActions.tsx` | ts | 136 | 4K | symbols: export SystemActionsProvider |
| `web/src/contexts/page-header-context.ts` | ts | 12 | 340B | symbols: export PageHeaderContext |
| `web/src/contexts/profile-context.ts` | ts | 19 | 560B | symbols: export ProfileContext |
| `web/src/contexts/system-actions-context.ts` | ts | 18 | 516B | symbols: export SystemActionsContext |
| `web/src/contexts/usePageHeader.ts` | ts | 10 | 341B | symbols: export usePageHeader |
| `web/src/contexts/useProfileScope.ts` | ts | 6 | 173B | symbols: export useProfileScope |
| `web/src/contexts/useSystemActions.ts` | ts | 15 | 369B | symbols: export useSystemActions |
| `web/src/hooks/useModalBehavior.ts` | ts | 44 | 1K | symbols: export useModalBehavior |
| `web/src/hooks/useSidebarStatus.ts` | ts | 27 | 674B | symbols: export useSidebarStatus |
| `web/src/i18n/af.ts` | ts | 753 | 28K | symbols: export af |
| `web/src/i18n/context.tsx` | ts | 123 | 3K | symbols: export LOCALE_META, export I18nProvider, export useI18n |
| `web/src/i18n/de.ts` | ts | 752 | 30K | symbols: export de |
| `web/src/i18n/en.ts` | ts | 812 | 29K | symbols: export en |
| `web/src/i18n/es.ts` | ts | 753 | 29K | symbols: export es |
| `web/src/i18n/fr.ts` | ts | 753 | 30K | symbols: export fr |
| `web/src/i18n/ga.ts` | ts | 761 | 30K | symbols: export ga |
| `web/src/i18n/hu.ts` | ts | 753 | 30K | symbols: export hu |
| `web/src/i18n/index.ts` | ts | 2 | 117B |  |
| `web/src/i18n/it.ts` | ts | 752 | 29K | symbols: export it |
| `web/src/i18n/ja.ts` | ts | 752 | 34K | symbols: export ja |
| `web/src/i18n/ko.ts` | ts | 752 | 30K | symbols: export ko |
| `web/src/i18n/pt.ts` | ts | 754 | 29K | symbols: export pt |
| `web/src/i18n/ru.ts` | ts | 753 | 40K | symbols: export ru |
| `web/src/i18n/tr.ts` | ts | 753 | 29K | symbols: export tr |
| `web/src/i18n/types.ts` | ts | 813 | 19K |  |
| `web/src/i18n/uk.ts` | ts | 754 | 39K | symbols: export uk |
| `web/src/i18n/zh-hant.ts` | ts | 752 | 27K | symbols: export zhHant |
| `web/src/i18n/zh.ts` | ts | 748 | 26K | symbols: export zh |
| `web/src/index.css` | other | 718 | 26K |  |
| `web/src/lib/api.ts` | ts | 2241 | 71K | The dashboard can be served either at the root of its host (e.g. https://kanban.tilos.com/) or under a URL prefix when reverse-proxied (e.g. https://m |
| `web/src/lib/dashboard-flags.ts` | ts | 24 | 906B | symbols: export isDashboardEmbeddedChatEnabled |
| `web/src/lib/format.ts` | ts | 9 | 373B | symbols: export formatTokenCount |
| `web/src/lib/fuzzy.ts` | ts | 192 | 5K | Lightweight fuzzy subsequence scorer for picker filtering. Matches a query as an ordered subsequence of the target (so `g4o` matches `gpt-4o`) and sco |
| `web/src/lib/gatewayClient.ts` | ts | 253 | 7K | symbols: export GatewayClient |
| `web/src/lib/neon-random.ts` | ts | 126 | 5K | symbols: export startNeonRandomiser |
| `web/src/lib/nested.ts` | ts | 23 | 802B | symbols: export getNestedValue, export setNestedValue |
| `web/src/lib/resolve-page-title.ts` | ts | 41 | 1K | symbols: export resolvePageTitle |
| `web/src/lib/schedule.ts` | ts | 382 | 13K | symbols: export WEEKDAY_INDEXES, export DEFAULT_SCHEDULE_STATE, export buildScheduleString, export describeSchedule |
| `web/src/lib/slashExec.ts` | ts | 163 | 5K | symbols: export executeSlash, export parseSlash |
| `web/src/lib/utils.ts` | ts | 35 | 1K | symbols: export cn, export themedFont, export themedBody, export themedChrome |
| `web/src/main.tsx` | ts | 31 | 1K |  |
| `web/src/pages/AnalyticsPage.tsx` | ts | 604 | 22K | symbols: export AnalyticsPage |
| `web/src/pages/ChannelsPage.tsx` | ts | 818 | 28K | symbols: export ChannelsPage |
| `web/src/pages/ChatPage.tsx` | ts | 985 | 39K | symbols: export ChatPage |
| `web/src/pages/ConfigPage.tsx` | ts | 670 | 22K | symbols: export ConfigPage |
| `web/src/pages/CronPage.tsx` | ts | 917 | 31K | symbols: export CronPage |
| `web/src/pages/DocsPage.tsx` | ts | 69 | 2K | symbols: export CHIPER_DOCS_URL, export DocsPage |
| `web/src/pages/EnvPage.tsx` | ts | 937 | 29K | symbols: export EnvPage |
| `web/src/pages/FilesPage.tsx` | ts | 525 | 18K | symbols: export FilesPage |
| `web/src/pages/LogsPage.tsx` | ts | 246 | 8K | symbols: export LogsPage |
| `web/src/pages/McpPage.tsx` | ts | 834 | 29K | symbols: export McpPage |
| `web/src/pages/ModelsPage.tsx` | ts | 1072 | 37K | symbols: export ModelsPage |
| `web/src/pages/PairingPage.tsx` | ts | 276 | 9K | symbols: export PairingPage |
| `web/src/pages/PluginsPage.tsx` | ts | 580 | 18K | symbols: export PluginsPage |
| `web/src/pages/ProfileBuilderPage.tsx` | ts | 611 | 23K | symbols: export ProfileBuilderPage |
| `web/src/pages/ProfilesPage.tsx` | ts | 1425 | 48K | symbols: export ProfilesPage |
| `web/src/pages/SessionsPage.tsx` | ts | 1712 | 56K | symbols: export SessionsPage |
| `web/src/pages/SkillsPage.tsx` | ts | 1537 | 51K | symbols: export SkillsPage |
| `web/src/pages/SystemPage.tsx` | ts | 1289 | 51K | symbols: export SystemPage |
| `web/src/pages/WebhooksPage.tsx` | ts | 613 | 21K | symbols: export WebhooksPage |
| `web/src/plugins/PluginPage.tsx` | ts | 64 | 2K | symbols: export PluginPage |
| `web/src/plugins/index.ts` | ts | 6 | 430B |  |
| `web/src/plugins/registry.ts` | ts | 168 | 5K | symbols: export notifyPluginRegistry, export getPluginComponent, export getPluginLoadError, export setPluginLoadError |
| `web/src/plugins/sdk.d.ts` | ts | 160 | 7K |  |
| `web/src/plugins/slots.ts` | ts | 199 | 7K | symbols: export KNOWN_SLOT_NAMES, export registerSlot, export getSlotEntries, export onSlotRegistered |
| `web/src/plugins/types.ts` | ts | 37 | 1K |  |
| `web/src/plugins/usePlugins.ts` | ts | 133 | 5K | symbols: export usePlugins |
| `web/src/themes/context.tsx` | ts | 613 | 22K | symbols: export ThemeProvider, export useTheme |
| `web/src/themes/fonts.ts` | ts | 160 | 6K | symbols: export THEME_DEFAULT_FONT_ID, export FONT_CHOICES, export getFontChoice, export isOverrideFont |
| `web/src/themes/index.ts` | ts | 10 | 379B |  |
| `web/src/themes/presets.ts` | ts | 347 | 12K | symbols: export defaultTheme, export midnightTheme, export emberTheme, export monoTheme |
| `web/src/themes/types.ts` | ts | 218 | 9K |  |
| `web/tsconfig.app.json` | json | 33 | 803B |  |
| `web/tsconfig.json` | json | 7 | 119B |  |
| `web/tsconfig.node.json` | json | 26 | 653B |  |
| `web/vite.config.ts` | ts | 101 | 3K |  |

## Folder besar (dihitung, tidak dienumerasi baris-per-baris)

Semua path tetap ada di `FULL-INDEX.txt`.

| folder | file |
|---|---|
| `skills/` | 180,017 |
| `website/` | 729 |
| `.plans/` | 2 |
| `acp_registry/` | 2 |
| `assets/` | 1 |
| `plans/` | 1 |
