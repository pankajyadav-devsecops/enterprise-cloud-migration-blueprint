# 6R Workload Migration Decision Matrix

| Strategy | Trigger / Technical Profile | Target Azure Pattern | Relative Effort | Typical Timeline |
| :--- | :--- | :--- | :--- | :--- |
| **Rehost** (Lift & Shift) | Legacy OS/apps, urgent DC exit, minimal code access | Azure VMs via Azure Migrate | Low | 1-2 weeks / wave |
| **Replatform** (Lift & Optimize) | Self-managed DBs or IIS/Tomcat web apps | Azure SQL MI, App Service, AKS | Medium | 3-6 weeks / wave |
| **Refactor** (Re-architect) | Monoliths hitting scaling limits or high licensing cost | Microservices on AKS, Functions, Cosmos DB | High | 8-16 weeks |
| **Repurchase** | Commodity COTS apps (CRM, ITSM, HR) | SaaS replacement (M365, Dynamics, ServiceNow) | Low-Medium | 4-8 weeks |
| **Retire** | Zero active users, redundant reporting systems | Decommission after archival backup | Minimal | 1 week |
| **Retain** | Mainframe/regulated hardware with latency constraints | Hybrid connectivity via ExpressRoute | N/A | Revisit in 12 months |

## Scoring Guardrails
1. **Hard Dependencies First:** Workloads sharing a synchronous database connection must be placed in the **same migration wave** unless cross-DC latency is `< 5 ms`.
2. **Compliance Filter:** PCI/HIPAA workloads require Private Endpoints, Customer-Managed Keys (CMK), and Azure Firewall inspection before Wave promotion.
