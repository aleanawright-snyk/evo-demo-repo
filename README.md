# Evo AI-BOM Demo Repository

Sample repo built to surface every asset type Evo's Code Discovery detects.

## What Evo is

Evo is Snyk's AI Security Agent -- a single place to see and control your org's
AI footprint across discovery, model risk data, and policy enforcement:

- **Code Discovery** -- finds AI assets (models, datasets, agents, MCP servers,
  tools, skills, prompts, etc.) in repositories. *This repo targets Code Discovery.*
- **Machine Discovery** -- finds AI assets on developer machines (scan status,
  transports, launch commands). Not applicable to a git repo demo.
- **Policy Management** -- allow/block assets by name, vendor, license, country
  of origin, risk score, etc. Configured in the Evo UI once assets exist.
- **Risk Intelligence** -- scores discovered models against the Snyk AI Risk DB
  (bias, safety, insecure code gen, data leakage, attack recon) and surfaces
  vendor/license/country-of-origin/parameter-count/lineage metadata.
- **Issue Management** -- surfaces and prioritizes policy violations across assets.

Policy, Risk Intelligence, and Issue Management activate automatically once
Code Discovery has inventoried assets -- nothing extra to add to the repo for those.

## Coverage map

| Asset type   | Where it shows up here                                       |
|--------------|----------------------------------------------------------------|
| Models       | `config/model_config.yaml`, `requirements.txt`                 |
| Datasets     | `datasets/dataset_card.yaml`, `datasets/load_dataset.py`       |
| Agents       | `agents/research_agent.py` (LangGraph)                         |
| MCP servers  | `mcp/server.py` (official MCP Python SDK, `FastMCP`)            |
| Tools        | `tools/web_search_tool.py`, `tools/document_retriever_tool.py`, `tools/tools_manifest.json` |
| Skills       | `skills/customer-support/SKILL.md`, `skills/skill_loader.py`   |
| Prompts      | `prompts/system_prompts.yaml`, `prompts/prompt_templates.py`   |

## Importing into Evo

1. Import this repo via the Workspaces integration, or upload via CLI.
2. Wait for the scan (status on the **Scans and jobs** page; usually within 24 hours).
3. Browse the **Inventory** page to see each asset type populated.
4. Try creating a Policy (e.g. block any model with a given country of origin
   or below a risk threshold) and confirm it flags an Issue against one of the
   demo models.

## CI gating example

`.github/workflows/aibom-gate.yml` shows `snyk aibom test` blocking a PR based on AI-BOM results.
