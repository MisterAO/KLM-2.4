# Operations

> **Running and maintaining production systems**  
> **Status:** Production Ready

---

## Overview

This folder contains operational guides for running AOKhmerPlaylist in production.

## Documents

| Document | Purpose | Audience |
|----------|---------|----------|
| [MONITORING.md](./MONITORING.md) | Observability stack setup and alerts | DevOps, SRE |
| [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) | Common issues and solutions | All Engineers |
| [MAINTENANCE.md](./MAINTENANCE.md) | Scheduled maintenance procedures | DevOps |

## Quick Reference

### Health Checks
```bash
curl https://khmerlyricsmastery.com/health
```

### View Logs
```bash
kubectl logs -f deployment/aokhmer-web -n aokhmer
```

### Emergency Rollback
```bash
kubectl rollout undo deployment/aokhmer-web -n aokhmer
```

### Get Help
- Slack: #ops-support
- On-call: Check PagerDuty
- Docs: [Troubleshooting Guide](./TROUBLESHOOTING.md)

---

**See Also:**
- [Deployment Guide](../30-Implementation/DEPLOYMENT_GUIDE.md)
- [SOP 02: Self-Healing](../40-SOPs/Phase-2-God-Tier/02-Self-Healing.md)
- [Architecture: Monitoring Stack](../20-Architecture/diagrams/operations/01_monitoring_stack.md)
