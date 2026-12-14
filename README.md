# Enterprise Cloud Migration Blueprint

[![Azure Migrate](https://img.shields.io/badge/Azure%20Migrate-CAF%20Aligned-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](#migration-lifecycle-architecture)
[![6R Framework](https://img.shields.io/badge/Strategy-6R%20Decision%20Matrix-10B981?style=for-the-badge)](#repository-structure)
[![Zero Downtime](https://img.shields.io/badge/Cutover-Wave%20Based%20Runbooks-8B5CF6?style=for-the-badge)](#repository-structure)
[![Automation](https://img.shields.io/badge/Validation-PowerShell%20%26%20Python-F59E0B?style=for-the-badge)](#quick-start)

Structured, production-tested **Enterprise Cloud Migration Blueprint** aligned with the Microsoft Cloud Adoption Framework (CAF). Includes a **6R workload decision matrix**, **dependency-driven wave planning**, **stage-gate checklists** (pre/during/post-migration), **cutover & rollback runbooks**, and **automated validation scripts**.

---

## Migration Lifecycle Architecture

```mermaid
flowchart LR
    Discover["1. Discover & Assess<br/>Azure Migrate + Dependency Map"] --> Matrix["2. 6R Decision Matrix<br/>Rehost / Replatform / Refactor"]
    Matrix --> Waves["3. Wave Planning<br/>Pilot -> Non-Prod -> Tier-1 Prod"]
    Waves --> PreCheck["4. Pre-Migration Gates<br/>Network, DNS, RBAC, Backup"]
    PreCheck --> Cutover["5. Cutover Execution<br/>Sync -> Freeze -> Cutover -> DNS"]
    Cutover --> Validate["6. Post-Cutover Validation<br/>Health Probes + Hypercare Sign-Off"]
```

---

## Repository Structure

```text
enterprise-cloud-migration-blueprint/
├── decision-matrix/
│   ├── 6r-strategy-matrix.md              # Criteria & scoring model for 6R disposition
│   └── workload-assessment-template.csv   # Application inventory & dependency scoring sheet
├── wave-planning/
│   ├── migration-wave-roadmap.md          # Multi-wave sequencing strategy & exit criteria
│   └── wave-schedule-template.csv         # Wave tracker with owner, window & SLA targets
├── checklists/
│   ├── pre-migration/
│   │   └── readiness-checklist.md         # Landing Zone, ExpressRoute, DNS & IAM gates
│   ├── during-migration/
│   │   └── execution-checklist.md         # Replication, freeze window & smoke tests
│   └── post-migration/
│       └── hypercare-signoff-checklist.md # SLA, observability, FinOps & decommission sign-off
├── runbooks/
│   └── cutover/
│       ├── production-cutover-runbook.md  # Step-by-step T-24h to T+4h cutover runbook
│       └── rollback-procedure.md          # Deterministic RPO/RTO rollback playbook
├── scripts/
│   └── validation/
│       ├── Validate-MigrationReadiness.ps1 # Pre-flight DNS, port & Azure Landing Zone checks
│       └── verify_post_cutover.py         # Post-cutover HTTP/TCP & latency verification
├── .gitignore
├── LICENSE
└── README.md
```

---

## Quick Start

### 1. Run Pre-Migration Readiness Checks (PowerShell)

```powershell
.\scripts\validation\Validate-MigrationReadiness.ps1 `
  -Targets @("app01.corp.local:443", "sql01.corp.local:1433") `
  -OutputJson ".\validation-report.json"
```

### 2. Run Post-Cutover Endpoint Verification (Python)

```bash
python scripts/validation/verify_post_cutover.py \
  --endpoints https://api.enterprise.internal/health https://portal.enterprise.internal/health \
  --timeout 5
```
