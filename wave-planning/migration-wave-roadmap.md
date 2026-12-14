# Enterprise Migration Wave Roadmap

## Wave Sequencing Strategy
- **Wave 0 (Foundation):** Validate Azure Landing Zone, Hub-Spoke ExpressRoute/VPN, Private DNS forwarding, Backup Vaults, and Defender for Cloud.
- **Wave 1 (Pilot & Low Risk):** Stateless dev/test apps and `Retire` candidates to benchmark cutover runbooks and replication throughput.
- **Wave 2 (Non-Production & Tier-2):** UAT environments and departmental internal applications (`Rehost` / `Replatform`).
- **Wave 3 (Tier-1 Production):** Mission-critical ERP, payment, and customer-facing systems during approved CAB maintenance windows.

## Wave Promotion Exit Criteria
1. 100% of previous wave workloads passed 7-day hypercare SLA without Sev-1/Sev-2 incidents.
2. Monitoring alerts, backup policies, and cost tags verified in Log Analytics.
3. CAB sign-off recorded in ITSM change ticket.
