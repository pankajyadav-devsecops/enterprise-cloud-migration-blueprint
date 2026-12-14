# Pre-Migration Readiness Checklist

- [ ] Target Azure Landing Zone spoke VNet provisioned and peered to Hub VNet.
- [ ] User Defined Routes (`0.0.0.0/0` -> Azure Firewall) and NSG rules validated.
- [ ] DNS conditional forwarders and Private DNS Zones resolving cleanly across hybrid link.
- [ ] Azure Migrate appliance healthy; initial replication RPO within target threshold.
- [ ] Key Vault secrets, certificates, and Managed Identities pre-staged in target subscription.
- [ ] Test migration completed in isolated sandbox subnet with application smoke test sign-off.
- [ ] CAB change request approved with explicit Go/No-Go checkpoint and rollback owner.
