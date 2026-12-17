# Product Requirements Document: `jobseeker-friend` (v2.0)

## 1. Purpose & Vision
`jobseeker-friend` is an agentic career-acceleration skill engineered for **Kubernetes, Docker, Cloud Platform, and SRE** candidates. It ingests a candidate's **current resume** and a **target job requisition**, audits ATS keyword gaps, builds a verifiable dual-runtime proof-of-concept lab (`Docker Compose` + `Kubernetes` + `Python SRE CLI` + `GitHub Actions CI`), generates **100 JD-weighted technical Q&As + STAR behavioral bridges**, and produces a complete application and portfolio package.

## 2. Inputs & Validation Guardrails
* **Input A — Candidate's Current Resume:** Plain text, Markdown, PDF, or DOCX detailing employers, dates, titles, degrees, certifications, awards, and technical skills.
* **Input B — Target Job Requisition (JD):** Full job posting detailing roles, responsibilities, required infrastructure stack, and experience level.
* **Validation Rule:** If either Input A or Input B is missing or incomplete, the skill must pause and request the missing document(s) before generating artifacts.

## 3. Core Functional Requirements

### FR-1: Quantitative ATS Gap Scorecard
* Extract the top 15–20 technical keywords, architectural patterns, and operational responsibilities from Input B.
* Output a **Before vs. After ATS Gap Scorecard Table** categorizing requirements into:
  * **Direct Match:** Explicitly proven on the candidate's existing resume.
  * **Reframable Adjacent Experience:** Parallel enterprise experience (e.g., OpenShift/PCF/VMware/Puppet -> Kubernetes/Terraform/GitOps) that can be truthfully reframed.
  * **Lab-Closed Gaps:** Required JD technologies missing from the resume to be built and demonstrated in FR-2.
* Provide an estimated **Baseline ATS Match %** vs. **Post-Upgrade ATS Match %**.

### FR-2: Dual-Runtime Proof-of-Concept Lab & CI/CD Pipeline
Generate a cohesive, runnable infrastructure repository closing every **Lab-Closed Gap** from FR-1:
1. **`docker-compose.yml` (Local Rapid Prototype):** Multi-service stack (gateway, primary service, Redis cache/state store, Prometheus metrics) with `healthcheck`, cgroup resource limits, isolated bridge network, and persistent volumes.
2. **`k8s-poc-platform.yaml` (Production Kubernetes Architecture):** Native manifests covering `Deployments`, `StatefulSets` (with `volumeClaimTemplates` and `PVCs`), `Services`, `Endpoints` / `CoreDNS` discovery, `ConfigMaps`, `Secrets` (zero hardcoded credentials), `ResourceQuotas`, `PodDisruptionBudgets`, `startupProbe`/`readinessProbe`, and zero-trust `NetworkPolicies`.
3. **`platform_ops.py` (Zero-Dependency Python SRE CLI):** Standard-library Python CLI providing:
   * `status`: Pod readiness, container cgroup `requests/limits` audit, and live synthetic health probe.
   * `benchmark`: Before/after latency comparison table (e.g., Cache Miss vs. Redis Cache Hit).
   * `chaos-failover`: Controlled `1 -> 0 -> 1` replica outage test verifying zero-downtime circuit-breaker failover and recovery.
   * `backup`: Timestamped Kubernetes YAML manifest and Docker image digest inventory export.
4. **`.github/workflows/validate-paas.yml` (Two-Stage GitHub Actions CI):**
   * **Stage 1 (`static-validation`):** Python syntax/CLI check + `kubeconform -strict` manifest validation.
   * **Stage 2 (`live-paas-integration`):** Ephemeral `kind` cluster deployment executing live `status` and `benchmark` verification on every push.

### FR-3: Top 100 Role-Specific Technical Q&As + STAR Behavioral Bridge Matrix
* **100 Deep Technical Q&As:** Weighted strictly to Input B across 7–10 infrastructure domains, grounded in real CLI commands (`kubectl`, `docker`, Linux signals) and production failure modes (`OOMKilled` Exit Code `137`, `CrashLoopBackOff`, `Multi-Attach` PVC errors). Delivered in two complete batches of 50 if needed to prevent truncation.
* **STAR+Metrics Behavioral Bridge Matrix:** A structured table mapping high-probability architectural and leadership interview prompts directly to the candidate's **authentic past employers/metrics** + their **new FR-2 PoC lab**.

### FR-4: Truthful ATS-Aligned Resume & Turnkey Portfolio Kit
* **Zero-Fabrication Rule (Strict):** Never invent employers, job titles, employment dates, degrees, universities, or certifications not present in Input A.
* **ATS-Optimized Resume Rewrite:** Integrates the FR-2 PoC under **Featured Platform Engineering Project** with concrete benchmark metrics while preserving 100% of factual career history.
* **Go-to-Market Portfolio Kit:** Generates a copy-pasteable **GitHub `README.md`** (with Mermaid architecture diagram and incident RCA runbook), a **Tailored Cover Letter**, and a **LinkedIn Project Showcase Post**.

## 4. Non-Functional & Quality Guardrails
* **Structure & Scannability:** Clean Markdown subheadings, tables, and copy-pasteable code blocks.
* **Security by Default:** Parameterize all secrets via Kubernetes `Secrets` or environment variables; exclude local backup snapshots via `.gitignore`.
