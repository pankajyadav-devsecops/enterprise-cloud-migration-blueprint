# During-Migration Execution Checklist

- [ ] T-1h: Confirm application freeze window and notify stakeholders.
- [ ] T-45m: Stop non-essential batch jobs and drain load balancer connections on source.
- [ ] T-30m: Trigger final delta replication / database log shipping sync; verify zero lag.
- [ ] T-15m: Execute target VM/PaaS cutover and attach production NICs/Private Endpoints.
- [ ] T-0m: Update DNS TTL/A-records or Azure Traffic Manager weights to target endpoints.
- [ ] T+15m: Execute `verify_post_cutover.py` and business transaction smoke tests.
- [ ] T+30m: Declare Go-Live or initiate deterministic rollback before cutoff window.
