# Maintenance Guide

> **Scheduled maintenance, updates, and routine procedures**  
> **Status:** Production Ready  
> **Last Updated:** 2026-02-11

---

## Maintenance Schedule

### Daily
| Task | Time | Owner | Automation |
|------|------|-------|------------|
| Check error logs | Morning | On-call | Semi |
| Verify backups | 06:00 UTC | System | ✅ Yes |
| Review alerts | Morning | On-call | ❌ No |
| Check disk usage | 08:00 UTC | System | ✅ Yes |

### Weekly
| Task | Day | Owner | Automation |
|------|-----|-------|------------|
| Security updates | Monday | DevOps | ❌ No |
| Performance review | Wednesday | Team | ❌ No |
| Dependency audit | Friday | DevOps | ✅ Yes |
| Cost analysis | Friday | Finance | ✅ Yes |

### Monthly
| Task | Day | Owner | Automation |
|------|-----|-------|------------|
| Database maintenance | 1st | DBA | Semi |
| SSL certificate check | 15th | DevOps | ✅ Yes |
| Access review | Last | Security | ❌ No |
| Disaster recovery test | Last | Team | ❌ No |

### Quarterly
| Task | Owner | Automation |
|------|-------|------------|
| Penetration testing | Security | ❌ No |
| Architecture review | CTO | ❌ No |
| Disaster recovery drill | Team | ❌ No |
| Vendor evaluation | Procurement | ❌ No |

---

## Daily Procedures

### Error Log Review

```bash
# View yesterday's errors
kubectl logs -f deployment/aokhmer-web -n aokhmer --since=24h | grep "ERROR\|FATAL"

# Generate error report
./scripts/generate-error-report.sh --since=yesterday

# Check error trends
# (View in Grafana dashboard)
```

**Action Items:**
- [ ] Document any new error patterns
- [ ] Create tickets for recurring errors
- [ ] Escalate critical errors immediately

---

### Backup Verification

```bash
# Check backup status
render database backup list --database aokhmer-db

# Verify backup integrity (weekly sample)
pg_restore --list /backups/latest.sql.gz > /dev/null && echo "Valid"

# Check backup age
find /backups -name "*.sql.gz" -mtime +1 | wc -l
# Should be 0 (all backups less than 1 day old)
```

**Alert if:**
- Backup not created in last 24 hours
- Backup size < 50% of expected
- Restore test fails

---

## Weekly Procedures

### Security Updates

```bash
# 1. Check for security advisories
npm audit

# 2. Review OS vulnerabilities
kubectl exec -it deployment/aokhmer-web -n aokhmer -- apt list --upgradable

# 3. Apply security patches
npm audit fix

# 4. Update base images
docker pull node:20-alpine
# Rebuild and redeploy

# 5. Restart services if needed
kubectl rollout restart deployment/aokhmer-web -n aokhmer
```

**Maintenance Window:**
- Schedule: Sunday 02:00-04:00 UTC
- Announce: 48 hours in advance
- Duration: Max 2 hours
- Rollback plan ready

---

### Performance Review

**Metrics to Review:**
- [ ] Average response time (target: < 200ms)
- [ ] 95th percentile latency (target: < 500ms)
- [ ] Error rate (target: < 0.1%)
- [ ] CPU utilization (target: < 70%)
- [ ] Memory utilization (target: < 80%)
- [ ] Database query performance

**Grafana Dashboards:**
1. Application Performance
2. Database Performance
3. Infrastructure Health

**Action Items:**
- [ ] Document performance trends
- [ ] Identify bottlenecks
- [ ] Create optimization tickets
- [ ] Update capacity planning

---

### Dependency Updates

```bash
# Check for outdated packages
npm outdated

# Update minor versions
npm update

# Test updates
npm test
npm run build

# Deploy to staging
./scripts/deploy.sh staging

# Deploy to production (if staging passes)
./scripts/deploy.sh production
```

**Update Policy:**
- Patch versions: Auto-apply
- Minor versions: Weekly review
- Major versions: Monthly review + testing

---

## Monthly Procedures

### Database Maintenance

**1. Vacuum and Analyze**
```bash
# Full vacuum (requires maintenance window)
psql $DATABASE_URL -c "VACUUM FULL;"

# Update statistics
psql $DATABASE_URL -c "ANALYZE;"
```

**2. Index Maintenance**
```sql
-- Check for unused indexes
SELECT schemaname, tablename, indexname, idx_scan
FROM pg_stat_user_indexes
WHERE idx_scan = 0
AND indexrelname NOT LIKE 'pg_toast%'
ORDER BY pg_relation_size(indexrelid) DESC;

-- Reindex if needed
REINDEX INDEX CONCURRENTLY idx_songs_status;
```

**3. Log Cleanup**
```sql
-- Archive old logs
DELETE FROM application_logs 
WHERE created_at < NOW() - INTERVAL '90 days';

-- Vacuum to reclaim space
VACUUM application_logs;
```

**Maintenance Window:**
- First Sunday of month
- 02:00-06:00 UTC
- Announce 1 week in advance

---

### SSL Certificate Management

```bash
# Check certificate expiration
echo | openssl s_client -servername khmerlyricsmastery.com -connect khmerlyricsmastery.com:443 2>/dev/null | openssl x509 -noout -dates

# Check all certificates
./scripts/check-ssl-expiry.sh

# Renew if using manual certificates
# (Let's Encrypt auto-renews via cert-manager)
```

**Alert Thresholds:**
- 30 days: Warning
- 14 days: Critical
- 7 days: Emergency

---

### Access Review

**Review Checklist:**
- [ ] List all users with database access
- [ ] List all users with production access
- [ ] List all API keys and tokens
- [ ] Review team member access (offboarding)
- [ ] Rotate shared credentials

```bash
# Database users
psql $DATABASE_URL -c "\du"

# Kubernetes access
kubectl get rolebindings -n aokhmer

# Check for stale API keys
# (Review in Stripe, Notion, etc. dashboards)
```

---

### Disaster Recovery Test

**Test Scenario:** Complete database loss

```bash
# 1. Create test environment
kubectl create namespace dr-test

# 2. Restore from backup
render database restore --database aokhmer-db-dr --snapshot latest

# 3. Verify data integrity
psql $DATABASE_URL_DR -c "SELECT COUNT(*) FROM songs;"

# 4. Run smoke tests
./scripts/smoke-tests.sh https://dr-test.khmerlyricsmastery.com

# 5. Document RTO (Recovery Time Objective)
# 6. Document RPO (Recovery Point Objective)

# 7. Cleanup
kubectl delete namespace dr-test
render database delete aokhmer-db-dr
```

**Target RTO:** < 4 hours  
**Target RPO:** < 1 hour

---

## Quarterly Procedures

### Security Penetration Test

**Scope:**
- External penetration test
- API security review
- Dependency vulnerability scan
- Configuration audit

**Tools:**
- OWASP ZAP
- Burp Suite
- npm audit
- Trivy (container scanning)

**Deliverables:**
- Security report
- Remediation plan
- Updated security controls

---

### Architecture Review

**Review Areas:**
- [ ] Current architecture diagram
- [ ] Performance bottlenecks
- [ ] Scalability concerns
- [ ] Cost optimization
- [ ] Technical debt
- [ ] Security improvements

**Outputs:**
- Updated architecture docs
- Refactoring roadmap
- Capacity planning updates

---

## Automated Maintenance

### Scripts

**Daily Automation:**
```bash
# cron job: 06:00 UTC
0 6 * * * /app/scripts/backup-database.sh
0 6 * * * /app/scripts/clean-old-logs.sh --days=30
0 8 * * * /app/scripts/check-disk-space.sh --threshold=85
```

**Weekly Automation:**
```bash
# cron job: Sunday 03:00 UTC
0 3 * * 0 /app/scripts/update-dependencies.sh --auto-patch
0 3 * * 0 /app/scripts/security-audit.sh
```

**Monthly Automation:**
```bash
# cron job: 1st of month 02:00 UTC
0 2 1 * * /app/scripts/database-maintenance.sh
0 3 1 * * /app/scripts/generate-cost-report.sh
```

---

## Maintenance Windows

### Standard Maintenance
- **Schedule:** Sunday 02:00-04:00 UTC
- **Frequency:** Weekly
- **Downtime:** < 15 minutes
- **Scope:** Security updates, minor patches

### Extended Maintenance
- **Schedule:** First Sunday 02:00-06:00 UTC
- **Frequency:** Monthly
- **Downtime:** < 30 minutes
- **Scope:** Database maintenance, major updates

### Emergency Maintenance
- **Schedule:** As needed
- **Notice:** Immediate
- **Downtime:** Variable
- **Scope:** Critical security patches, outages

---

## Communication

### Maintenance Announcements

**48 Hours Before:**
```
Subject: Scheduled Maintenance - [DATE] 02:00-04:00 UTC

We will be performing routine maintenance on [DATE].

Impact: Brief service interruption (< 15 min)
Scope: Security updates and performance improvements
Status Page: https://status.khmerlyricsmastery.com
```

**1 Hour Before:**
```
Subject: Reminder: Maintenance begins in 1 hour

Maintenance window opens in 1 hour.
Duration: 02:00-04:00 UTC
```

**Post-Maintenance:**
```
Subject: Maintenance Complete

All systems operational.
Duration: [X] minutes
Changes: [Summary]
```

---

## Maintenance Checklist Templates

### Pre-Maintenance
- [ ] Announce maintenance window
- [ ] Verify backups are current
- [ ] Prepare rollback procedure
- [ ] Notify on-call team
- [ ] Update status page
- [ ] Document change plan

### During Maintenance
- [ ] Set status page to "Maintenance"
- [ ] Execute maintenance tasks
- [ ] Monitor for errors
- [ ] Test critical paths
- [ ] Document any issues

### Post-Maintenance
- [ ] Verify all services healthy
- [ ] Run smoke tests
- [ ] Update status page to "Operational"
- [ ] Send completion notice
- [ ] Document lessons learned
- [ ] Update runbooks if needed

---

## Tools & Resources

**Monitoring:**
- Grafana: https://grafana.khmerlyricsmastery.com
- PagerDuty: https://pagerduty.com
- Status Page: https://status.khmerlyricsmastery.com

**Documentation:**
- Runbooks: [Troubleshooting Guide](./TROUBLESHOOTING.md)
- Monitoring: [Monitoring Guide](./MONITORING.md)
- Architecture: [Diagrams](../20-Architecture/diagrams/)

**Communication:**
- Slack: #maintenance
- Email: ops@khmerlyricsmastery.com
- On-call: Check PagerDuty rotation

---

## Metrics

Track maintenance effectiveness:
- Planned vs unplanned maintenance ratio (target: 80/20)
- Maintenance duration vs estimate (target: < 110%)
- Rollback frequency (target: < 5%)
- Post-maintenance incidents (target: 0)

---

## Next Review

**Last Review:** 2026-02-11  
**Next Review:** 2026-05-11 (Quarterly)

**Review Checklist:**
- [ ] Update schedule based on learnings
- [ ] Add new procedures discovered
- [ ] Remove obsolete procedures
- [ ] Update automation scripts
- [ ] Review maintenance windows effectiveness
