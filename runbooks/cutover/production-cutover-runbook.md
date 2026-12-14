# Production Cutover Runbook

## Window Overview
- **Target:** Tier-1 / Tier-2 Wave Cutover
- **Decision Gate:** Go/No-Go at `T-30m` and Rollback Cutoff at `T+60m`

## Step-by-Step Execution
1. **Freeze & Pre-Flight (`T-60m`):**
   - Lower external/internal DNS record TTL to `60s` (completed at `T-24h`).
   - Run `Validate-MigrationReadiness.ps1` against target Azure subnet.
2. **Application Drain & Final Sync (`T-30m`):**
   - Put source application into maintenance mode.
   - Perform final incremental sync in Azure Migrate / Azure Database Migration Service.
3. **Target Activation (`T-15m`):**
   - Complete Azure Migrate cutover without auto-deleting source VMs.
   - Verify Private Endpoint DNS resolution and Managed Identity token acquisition.
4. **Traffic Cutover (`T-0m`):**
   - Flip DNS / Application Gateway backend pool to Azure target IP/FQDN.
5. **Automated Smoke & Functional Verification (`T+15m`):**
   - Execute `python scripts/validation/verify_post_cutover.py`.
   - Confirm QA/Business Owner functional transaction sign-off.
6. **Exit Maintenance Mode (`T+30m`):**
   - Enable Azure Monitor alert rules and close cutover bridge.
