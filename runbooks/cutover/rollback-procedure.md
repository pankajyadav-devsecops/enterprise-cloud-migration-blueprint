# Deterministic Rollback Procedure

## Rollback Triggers
Initiate immediate rollback if any of the following occur prior to `T+60m`:
- Critical database corruption or data mismatch after final sync.
- Unresolved P1 authentication or firewall routing failure lasting > 20 minutes.
- Core business transaction failure rate > 1% during smoke testing.

## Rollback Steps
1. **Freeze Target Writes:** Disable Azure Application Gateway listener / stop target app services to prevent split-brain writes.
2. **Restore Traffic to Source:** Revert DNS / Traffic Manager weight back to on-premises VIP (`TTL = 60s`).
3. **Re-Enable Source Services:** Start drained services on source VMs (preserved powered-off, never deleted during cutover).
4. **Verify Source Health:** Confirm end-to-end transaction success on source environment.
5. **Post-Incident Review:** Capture Azure Migrate logs, firewall flow logs, and schedule RCA before next wave attempt.
