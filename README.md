# `jobseeker-friend` — Extensible Multi-Agent Career Accelerator for Kubernetes & Cloud Engineers

[![Validate Multi-Agent Framework](https://github.com/vivekmahajen-star/jobseeker-friend/actions/workflows/validate-agents.yml/badge.svg)](https://github.com/vivekmahajen-star/jobseeker-friend/actions/workflows/validate-agents.yml)

An open-source, plugin-driven **Multi-Agent AI Framework** built for engineers targeting **Kubernetes, Docker, Cloud Platform, and SRE** roles. Instead of generating generic career advice, `jobseeker-friend` ingests a candidate's **current resume** and a **target job requisition**, audits ATS keyword gaps, and orchestrates specialized agents to generate verifiable hands-on proof of work, deep interview preparation, and an ATS-aligned application package.

## Multi-Agent Collaboration Architecture

Agents coordinate asynchronously over a shared JSON state bus (`workspace_state.json`) managed by a dynamic dependency-resolving Orchestrator (`orchestrator.py`) and declarative plugin registry (`agents_registry.yaml`).

```mermaid
flowchart TD
    User(["Candidate: Resume + Job Req"]) --> Orch["<b>Orchestrator Agent</b><br/>(Dependency Resolver & Plugin Registry)"]
    Orch <--> State[("<b>Shared Context Bus</b><br/>workspace_state.json")]

    subgraph CoreAgents["Core Functional Block Agents"]
        A1["<b>01. ATS & Gap Analyst</b><br/>Scores resume & identifies Lab-Closed Gaps"]
        A2["<b>02. Docker & K8s Architect</b><br/>Builds docker-compose.yml & K8s manifests"]
        A3["<b>03. SRE & CI/CD Engineer</b><br/>Generates platform_ops.py & kind CI pipeline"]
        A4["<b>04. Interview & STAR Coach</b><br/>Generates 100 Q&As & STAR+Metrics Matrix"]
        A5["<b>05. Resume & Portfolio Packager</b><br/>Rewrites ATS resume, README, Cover Letter & LinkedIn"]
    end

    subgraph Extensible["Pluggable Scope Expansion"]
        A6["<b>06. Terraform & Argo CD Agent</b><br/>Provisions EKS IaC & GitOps sync manifests"]
    end

    Orch --> A1
    A1 --> State
    Orch --> A2 & A3 & A4
    State --> A2 & A3 & A4
    A2 & A3 --> State
    Orch --> A5 & A6
    State --> A5 & A6
```

## Repository Structure

```text
jobseeker-friend/
├── agents/
│   ├── 01_ats_gap_analyst.md       # Extracts JD keywords, scores match %, flags gaps
│   ├── 02_infra_architect.md       # Generates Docker Compose + K8s + NetworkPolicies
│   ├── 03_sre_ci_engineer.md       # Generates Python SRE CLI + GitHub Actions kind CI
│   ├── 04_interview_coach.md       # Generates 100 JD-weighted Q&As + STAR Matrix
│   ├── 05_portfolio_packager.md    # Generates truthful ATS resume, README, Cover Letter
│   └── 06_terraform_gitops.md      # Pluggable Terraform (EKS) + Argo CD GitOps agent
├── agents_registry.yaml            # Declarative dependency graph & plugin registry
├── orchestrator.py                 # Zero-dependency Python multi-agent DAG runner
├── REQUIREMENTS.md                 # Full Product Requirements Document (v2.0)
├── SKILL.md                        # Portable single-file agent skill definition
└── .gitignore                      # Protects candidate PII in workspace_state.json
```

## Quick Start

1. **Initialize the Shared Workspace State:**
   ```bash
   python orchestrator.py
   ```
   *(Creates a template `workspace_state.json` ignored by Git so personal resume data never leaks.)*

2. **Add Your Resume & Target Job Description:**
   Paste your plain-text/Markdown resume into `"raw_resume"` and the job posting into `"raw_jd"` inside `workspace_state.json`.

3. **Point to Your LLM Gateway (Local LiteLLM or OpenAI-Compatible Endpoint):**
   ```bash
   export LITELLM_URL="http://localhost:4000/v1/chat/completions"
   export LITELLM_MASTER_KEY="sk-shasta-intel-lab-2026-998877"
   export AGENT_MODEL="enterprise-llm"
   ```

4. **Execute the Multi-Agent Pipeline:**
   ```bash
   python orchestrator.py
   ```

## Extending Scope with New Pluggable Agents

`orchestrator.py` resolves execution order dynamically from `agents_registry.yaml` using each agent's `depends_on` and `produces` keys—requiring **zero orchestrator code changes** when expanding scope:

1. Create a new agent specification file in `agents/` (e.g., `agents/07_security_auditor.md`).
2. Register the plugin in `agents_registry.yaml`:
   ```yaml
   - id: security_auditor
     name: "Kubernetes Security & RBAC Auditor Agent"
     spec_file: "agents/07_security_auditor.md"
     depends_on: ["k8s_platform_yaml"]
     produces: ["rbac_policies_yaml", "security_audit_report"]
   ```
3. Run `python orchestrator.py`—the new agent automatically executes as soon as `k8s_platform_yaml` is available in `workspace_state.json`.

## Core Design Principles
- **Zero-Fabrication Integrity:** Agents are strictly prohibited from inventing employers, dates, degrees, or certifications; skill gaps are closed exclusively through verifiable hands-on proof-of-concept labs.
- **Zero External Dependencies:** `orchestrator.py` uses only Python's standard library (`json`, `os`, `re`, `urllib.request`) for maximum portability across Linux, macOS, and Windows environments.

