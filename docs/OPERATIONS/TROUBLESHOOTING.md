# Troubleshooting Guide

> **Common issues and their solutions**  
> **Status:** Living Document - Add new issues as discovered  
> **Last Updated:** 2026-02-11

---

## Quick Diagnostics

```bash
# Full system health check
./scripts/health-check.sh

# Check all services
kubectl get pods -n aokhmer

# View recent errors
kubectl logs -f deployment/web -n aokhmer --tail=100 | grep ERROR

# Check resource usage
kubectl top pods -n aokhmer
```

---

## Application Issues

### 🔴 Service Won't Start

**Symptoms:**
- Container exits immediately
- Health check failing
- Port binding errors

**Diagnosis:**
```bash
# Check logs
kubectl logs deployment/aokhmer-web -n aokhmer

# Check for missing env vars
kubectl describe pod <pod-name> -n aokhmer | grep -A 20 Environment

# Verify configuration
kubectl get configmap aokhmer-config -n aokhmer -o yaml
```

**Solutions:**

1. **Missing Environment Variables**
   ```bash
   # Check if secrets exist
   kubectl get secrets -n aokhmer
   
   # Recreate if missing
   kubectl apply -f kubernetes/secrets.yaml
   
   # Restart deployment
   kubectl rollout restart deployment/aokhmer-web -n aokhmer
   ```

2. **Port Already in Use**
   ```bash
   # Find process using port
   sudo lsof -i :3000
   
   # Kill process or change port
   kill -9 <PID>
   ```

3. **Permission Errors**
   ```bash
   # Check file permissions
   ls -la /app/uploads/
   
   # Fix ownership
   sudo chown -R 1001:1001 /app/uploads
   ```

---

### 🟡 High Error Rate

**Symptoms:**
- Error rate > 1%
- 5xx responses increasing
- User complaints

**Diagnosis:**
```bash
# Check error logs
kubectl logs -f deployment/aokhmer-web -n aokhmer | grep "ERROR\|5[0-9][0-9]"

# Check recent deployments
kubectl rollout history deployment/aokhmer-web -n aokhmer

# Check external service health
curl -I https://api.stripe.com/v1/health
curl -I https://generativelanguage.googleapis.com/v1/models
```

**Common Causes & Solutions:**

1. **Bad Deployment**
   ```bash
   # Rollback to previous version
   kubectl rollout undo deployment/aokhmer-web -n aokhmer
   
   # Verify rollback
   kubectl rollout status deployment/aokhmer-web -n aokhmer
   ```

2. **Database Connection Pool Exhausted**
   ```bash
   # Check active connections
   psql $DATABASE_URL -c "SELECT count(*) FROM pg_stat_activity;"
   
   # Increase pool size in config
   # Or restart to clear connections
   kubectl rollout restart deployment/aokhmer-web -n aokhmer
   ```

3. **External API Issues**
   ```bash
   # Check API rate limits
   # Implement exponential backoff
   # Add circuit breaker pattern
   ```

---

### 🟡 Slow Response Times

**Symptoms:**
- Page load > 2 seconds
- API latency > 500ms
- Timeout errors

**Diagnosis:**
```bash
# Check resource usage
kubectl top pods -n aokhmer

# Check database performance
psql $DATABASE_URL -c "SELECT * FROM pg_stat_statements ORDER BY mean_time DESC LIMIT 5;"

# Trace a request
# Enable debug logging temporarily
kubectl set env deployment/aokhmer-web LOG_LEVEL=debug -n aokhmer
```

**Solutions:**

1. **Database Query Optimization**
   ```sql
   -- Find slow queries
   SELECT query, mean_time, calls 
   FROM pg_stat_statements 
   ORDER BY mean_time DESC 
   LIMIT 10;
   
   -- Add missing indexes
   CREATE INDEX CONCURRENTLY idx_songs_status ON songs(status);
   ```

2. **Resource Constraints**
   ```bash
   # Scale up
   kubectl scale deployment aokhmer-web --replicas=5 -n aokhmer
   
   # Or increase resource limits
   kubectl patch deployment aokhmer-web -n aokhmer -p '{"spec":{"template":{"spec":{"containers":[{"name":"web","resources":{"limits":{"cpu":"1000m","memory":"1Gi"}}}]}}}}'
   ```

3. **Cache Issues**
   ```bash
   # Check cache hit rate
   redis-cli info stats | grep keyspace
   
   # Clear cache if corrupted
   redis-cli FLUSHDB
   ```

---

## Database Issues

### 🔴 Database Connection Failed

**Symptoms:**
- "connection refused" errors
- Pool timeout errors
- Application crashes

**Diagnosis:**
```bash
# Test connection
psql $DATABASE_URL -c "SELECT 1;"

# Check if PostgreSQL is running
kubectl get pods -n aokhmer | grep postgres

# Check logs
kubectl logs aokhmer-postgres-0 -n aokhmer
```

**Solutions:**

1. **Database Pod Down**
   ```bash
   # Check events
   kubectl describe pod aokhmer-postgres-0 -n aokhmer
   
   # Restart if needed
   kubectl delete pod aokhmer-postgres-0 -n aokhmer
   # StatefulSet will recreate it
   ```

2. **SSL Mode Issues**
   ```bash
   # For local dev, disable SSL
   export DATABASE_URL="postgresql://user:pass@localhost:5432/db?sslmode=disable"
   
   # For production, ensure SSL is enabled
   export DATABASE_URL="postgresql://user:pass@host:5432/db?sslmode=require"
   ```

3. **Max Connections Reached**
   ```sql
   -- Check current connections
   SELECT count(*) FROM pg_stat_activity;
   
   -- Check max connections
   SHOW max_connections;
   
   -- Kill idle connections
   SELECT pg_terminate_backend(pid) 
   FROM pg_stat_activity 
   WHERE state = 'idle' 
   AND state_change < NOW() - INTERVAL '1 hour';
   ```

---

### 🟡 Database Performance Issues

**Symptoms:**
- Slow queries (> 1 second)
- High CPU usage
- Lock contention

**Diagnosis:**
```bash
# Check for locks
psql $DATABASE_URL -c "SELECT * FROM pg_locks WHERE NOT granted;"

# Check table bloat
psql $DATABASE_URL -c "SELECT schemaname, tablename, n_tup_ins, n_tup_upd, n_tup_del FROM pg_stat_user_tables;"

# Check index usage
psql $DATABASE_URL -c "SELECT schemaname, tablename, indexname, idx_scan, idx_tup_read FROM pg_stat_user_indexes ORDER BY idx_scan;"
```

**Solutions:**

1. **Add Missing Indexes**
   ```sql
   -- Check for sequential scans on large tables
   SELECT schemaname, tablename, seq_scan, seq_tup_read
   FROM pg_stat_user_tables
   WHERE seq_scan > 1000
   ORDER BY seq_tup_read DESC;
   
   -- Create index (CONCURRENTLY to avoid locks)
   CREATE INDEX CONCURRENTLY idx_songs_created_at ON songs(created_at);
   ```

2. **Vacuum and Analyze**
   ```bash
   # Run vacuum
   psql $DATABASE_URL -c "VACUUM ANALYZE;"
   
   # For large tables, vacuum specific table
   psql $DATABASE_URL -c "VACUUM ANALYZE songs;"
   ```

3. **Query Optimization**
   ```sql
   -- Use EXPLAIN ANALYZE
   EXPLAIN ANALYZE SELECT * FROM songs WHERE status = 'PENDING';
   
   -- Look for seq scans and high cost
   ```

---

## Infrastructure Issues

### 🔴 Out of Memory (OOM)

**Symptoms:**
- Pod status: `OOMKilled`
- Container restarts
- Memory errors in logs

**Diagnosis:**
```bash
# Check memory usage
kubectl top pods -n aokhmer

# Check OOM events
kubectl get events -n aokhmer | grep OOM

# Check pod description
kubectl describe pod <pod-name> -n aokhmer | grep -A 5 "Last State"
```

**Solutions:**

1. **Increase Memory Limits**
   ```bash
   kubectl patch deployment aokhmer-web -n aokhmer -p '{"spec":{"template":{"spec":{"containers":[{"name":"web","resources":{"limits":{"memory":"2Gi"}}}]}}}}'
   ```

2. **Optimize Application**
   ```python
   # Check for memory leaks
   # Use streaming for large files
   # Implement pagination for large queries
   ```

3. **Scale Horizontally**
   ```bash
   kubectl scale deployment aokhmer-web --replicas=5 -n aokhmer
   ```

---

### 🟡 Disk Space Full

**Symptoms:**
- "No space left on device" errors
- Write operations failing
- PostgreSQL errors

**Diagnosis:**
```bash
# Check disk usage
kubectl exec -it aokhmer-postgres-0 -n aokhmer -- df -h

# Find large files
kubectl exec -it aokhmer-postgres-0 -n aokhmer -- du -sh /var/lib/postgresql/data/* | sort -hr

# Check PostgreSQL size
psql $DATABASE_URL -c "SELECT pg_size_pretty(pg_database_size('aokhmer'));"
```

**Solutions:**

1. **Clean Up Logs**
   ```bash
   # Rotate logs
   kubectl exec -it deployment/aokhmer-web -n aokhmer -- find /app/logs -name "*.log" -mtime +7 -delete
   ```

2. **Clean Up Old Data**
   ```sql
   -- Archive old data
   DELETE FROM logs WHERE created_at < NOW() - INTERVAL '30 days';
   
   -- VACUUM to reclaim space
   VACUUM FULL;
   ```

3. **Increase PVC Size**
   ```bash
   kubectl patch pvc postgres-data -n aokhmer -p '{"spec":{"resources":{"requests":{"storage":"50Gi"}}}}'
   ```

---

## External Service Issues

### 🔴 Stripe API Errors

**Symptoms:**
- Payment failures
- Webhook errors
- "Invalid API key" errors

**Solutions:**

1. **Check API Keys**
   ```bash
   # Verify keys are set
   kubectl get secret aokhmer-secrets -n aokhmer -o jsonpath='{.data.STRIPE_SECRET_KEY}' | base64 -d
   ```

2. **Check Webhook Configuration**
   ```bash
   # Verify webhook endpoint
   curl https://api.stripe.com/v1/webhook_endpoints \
     -u sk_live_xxx:
   ```

3. **Check Rate Limits**
   ```bash
   # Monitor rate limit headers
   curl -I https://api.stripe.com/v1/charges \
     -u sk_live_xxx:
   ```

---

### 🟡 Notion API Errors

**Symptoms:**
- Sync failures
- "Unauthorized" errors
- Rate limit errors (429)

**Solutions:**

1. **Verify Token**
   ```bash
   curl https://api.notion.com/v1/users \
     -H "Authorization: Bearer $NOTION_API_KEY" \
     -H "Notion-Version: 2022-06-28"
   ```

2. **Implement Rate Limiting**
   ```python
   import time
   from functools import wraps
   
   def rate_limit(calls_per_second=3):
       min_interval = 1.0 / calls_per_second
       last_call = [0.0]
       
       def decorator(func):
           @wraps(func)
           def wrapper(*args, **kwargs):
               elapsed = time.time() - last_call[0]
               if elapsed < min_interval:
                   time.sleep(min_interval - elapsed)
               last_call[0] = time.time()
               return func(*args, **kwargs)
           return wrapper
       return decorator
   ```

---

## Network Issues

### 🔴 DNS Resolution Failures

**Symptoms:**
- "getaddrinfo ENOTFOUND" errors
- Intermittent connectivity
- Slow external requests

**Diagnosis:**
```bash
# Test DNS resolution
kubectl run -it --rm debug --image=busybox:1.28 --restart=Never -- nslookup google.com

# Check CoreDNS
kubectl get pods -n kube-system | grep dns
```

**Solutions:**

1. **Check DNS Configuration**
   ```bash
   # View DNS config
   kubectl get configmap coredns -n kube-system -o yaml
   ```

2. **Add DNS Options**
   ```yaml
   # In pod spec
   dnsConfig:
     options:
       - name: ndots
         value: "2"
       - name: timeout
         value: "5"
   ```

---

## Security Issues

### 🟡 Suspicious Activity

**Symptoms:**
- Unusual traffic patterns
- Failed login attempts
- Unexpected API calls

**Diagnosis:**
```bash
# Check for brute force attempts
kubectl logs -f deployment/aokhmer-web -n aokhmer | grep "401\|403"

# Analyze traffic patterns
# Check firewall logs
```

**Solutions:**

1. **Enable Rate Limiting**
   ```bash
   # Already configured in ingress
   # Increase strictness if needed
   ```

2. **Block IP Addresses**
   ```bash
   # Add to network policy
   kubectl apply -f - <<EOF
   apiVersion: networking.k8s.io/v1
   kind: NetworkPolicy
   metadata:
     name: block-malicious
     namespace: aokhmer
   spec:
     podSelector: {}
     policyTypes:
     - Ingress
     ingress:
     - from:
       - ipBlock:
           cidr: 0.0.0.0/0
           except:
           - 192.168.1.100/32  # Block this IP
   EOF
   ```

---

## Emergency Procedures

### Complete System Failure

```bash
# 1. Check if it's a deployment issue
kubectl rollout history deployment/aokhmer-web -n aokhmer

# 2. Emergency rollback
kubectl rollout undo deployment/aokhmer-web -n aokhmer

# 3. If rollback fails, delete and recreate
kubectl delete deployment aokhmer-web -n aokhmer
kubectl apply -f kubernetes/web-deployment.yaml

# 4. Check all services
kubectl get pods -n aokhmer

# 5. Verify health
curl https://khmerlyricsmastery.com/health
```

### Data Loss

```bash
# 1. Stop all writes
kubectl scale deployment aokhmer-web --replicas=0 -n aokhmer

# 2. Restore from backup
# Get latest backup
render database restore --database aokhmer-db --snapshot <id>

# 3. Verify data integrity
psql $DATABASE_URL -c "SELECT COUNT(*) FROM songs;"

# 4. Resume services
kubectl scale deployment aokhmer-web --replicas=3 -n aokhmer
```

---

## Getting Help

**Internal:**
- Slack: #ops-support
- On-call: Check PagerDuty
- Docs: [Operations Wiki](../)

**External:**
- Render Support: support@render.com
- Database Issues: AWS/Azure support (if applicable)
- Domain Issues: Registrar support

**Escalation:**
1. Level 1: Check runbooks (this doc)
2. Level 2: Team lead
3. Level 3: CTO

---

## Contributing

When you solve a new issue:
1. Document it here
2. Add diagnosis commands
3. Include exact error messages
4. Note the solution
5. Update the index below

---

## Issue Index

| Issue | Severity | Section |
|-------|----------|---------|
| Service Won't Start | 🔴 Critical | Application Issues |
| High Error Rate | 🔴 Critical | Application Issues |
| Database Connection Failed | 🔴 Critical | Database Issues |
| Out of Memory | 🔴 Critical | Infrastructure Issues |
| Disk Space Full | 🔴 Critical | Infrastructure Issues |
| Slow Response Times | 🟡 Warning | Application Issues |
| Database Performance | 🟡 Warning | Database Issues |
| External API Errors | 🟡 Warning | External Services |
| DNS Resolution | 🔴 Critical | Network Issues |
| Suspicious Activity | 🟡 Warning | Security Issues |
