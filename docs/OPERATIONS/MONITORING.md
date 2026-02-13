# Monitoring & Observability

> **Complete monitoring stack for production operations**  
> **Status:** Production Ready  
> **Last Updated:** 2026-02-11

---

## Overview

```mermaid
flowchart TB
    subgraph Metrics["📊 Metrics"]
        M1["Prometheus"]
        M2["Grafana"]
        M3["Custom Dashboards"]
    end

    subgraph Logs["📝 Logs"]
        L1["Loki"]
        L2["Promtail"]
        L3["Structured Logging"]
    end

    subgraph Traces["🔍 Traces"]
        T1["Jaeger"]
        T2["OpenTelemetry"]
        T3["Trace Analysis"]
    end

    subgraph Alerting["🚨 Alerting"]
        A1["AlertManager"]
        A2["PagerDuty"]
        A3["Slack"]
        A4["Email"]
    end

    Metrics --> Alerting
    Logs --> Alerting
    Traces --> Alerting
```

**Three Pillars of Observability:**
1. **Metrics** - What's happening? (Numbers over time)
2. **Logs** - Why is it happening? (Events and context)
3. **Traces** - Where is it happening? (Request flow)

---

## Quick Start

```bash
# Deploy monitoring stack
docker-compose -f monitoring/docker-compose.yml up -d

# Access dashboards
open http://localhost:3000  # Grafana
open http://localhost:9090  # Prometheus

# View logs
kubectl logs -f deployment/web -n aokhmer
```

---

## Metrics (Prometheus + Grafana)

### Key Metrics to Track

#### Application Metrics
| Metric | Description | Alert Threshold |
|--------|-------------|-----------------|
| `http_requests_total` | Total HTTP requests | N/A |
| `http_request_duration_seconds` | Request latency | p95 > 500ms |
| `http_request_errors_total` | Error rate | > 1% |
| `active_users` | Concurrent users | N/A |

#### Business Metrics
| Metric | Description | Target |
|--------|-------------|--------|
| `songs_processed_total` | Songs processed | Track growth |
| `processing_duration` | Time per song | < 5 min |
| `api_calls_total` | External API usage | Monitor costs |
| `revenue_daily` | Daily revenue | Track trends |

#### Infrastructure Metrics
| Metric | Description | Alert Threshold |
|--------|-------------|-----------------|
| `cpu_usage_percent` | CPU utilization | > 80% |
| `memory_usage_bytes` | Memory usage | > 85% |
| `disk_usage_percent` | Disk utilization | > 90% |
| `database_connections` | Active DB connections | > 80% of max |

### Grafana Dashboards

**Dashboard URLs:**
- Production: https://grafana.khmerlyricsmastery.com
- Staging: https://grafana-staging.khmerlyricsmastery.com

**Available Dashboards:**
1. **Application Overview** - Core app metrics
2. **Business KPIs** - Revenue, users, growth
3. **Infrastructure** - CPU, memory, disk
4. **Database Performance** - Query times, connections
5. **Error Tracking** - 5xx errors, exceptions

### Custom Metrics Code

```python
from prometheus_client import Counter, Histogram, Gauge
import time

# Define metrics
REQUEST_COUNT = Counter('http_requests_total', 'Total requests', ['method', 'endpoint'])
REQUEST_DURATION = Histogram('http_request_duration_seconds', 'Request duration', ['endpoint'])
ACTIVE_USERS = Gauge('active_users', 'Current active users')
SONGS_PROCESSED = Counter('songs_processed_total', 'Total songs processed', ['status'])

# Use in application
@contextmanager
def timed_request(endpoint):
    start = time.time()
    yield
    duration = time.time() - start
    REQUEST_DURATION.labels(endpoint=endpoint).observe(duration)

# Increment counters
REQUEST_COUNT.labels(method='GET', endpoint='/api/songs').inc()
SONGS_PROCESSED.labels(status='success').inc()
```

---

## Logs (Loki + Promtail)

### Log Levels

| Level | Usage | Retention |
|-------|-------|-----------|
| `DEBUG` | Development details | 7 days |
| `INFO` | Normal operations | 30 days |
| `WARN` | Warning conditions | 90 days |
| `ERROR` | Errors (non-fatal) | 1 year |
| `FATAL` | Critical failures | 1 year |

### Structured Logging Format

```json
{
  "timestamp": "2026-02-11T10:30:00Z",
  "level": "INFO",
  "service": "aokhmer-web",
  "trace_id": "abc123",
  "user_id": "user_456",
  "message": "Song processed successfully",
  "song_id": 123,
  "processing_time_ms": 4500,
  "metadata": {
    "artist": "Sinn Sisamouth",
    "title": "Champa Muang Lao"
  }
}
```

### Log Queries

```bash
# View all errors
{service="aokhmer-web"} |= "ERROR"

# Find slow requests
{service="aokhmer-web"} 
  | json 
  | processing_time_ms > 10000

# Search by trace ID
{service="aokhmer-web"} |= "trace_id=\"abc123\""

# Database errors
{service="aokhmer-web"} 
  | json 
  | message =~ "database|connection|timeout"
```

---

## Traces (Jaeger + OpenTelemetry)

### When to Use Traces

- Debugging slow requests
- Finding bottlenecks
- Understanding service dependencies
- Distributed request tracking

### Trace Anatomy

```
Trace ID: abc123
├── Span 1: API Request (100ms)
│   ├── Span 1.1: Auth Check (5ms)
│   ├── Span 1.2: Database Query (50ms) ← Bottleneck!
│   │   └── Span 1.2.1: Connection Pool Wait (20ms)
│   └── Span 1.3: External API Call (40ms)
└── Span 2: Background Job (2000ms)
    └── Span 2.1: Audio Processing (1800ms)
```

### Instrumentation

```python
from opentelemetry import trace
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

# Setup
trace.set_tracer_provider(TracerProvider())
tracer = trace.get_tracer(__name__)

jaeger_exporter = JaegerExporter(
    agent_host_name="jaeger",
    agent_port=6831,
)
span_processor = BatchSpanProcessor(jaeger_exporter)
trace.get_tracer_provider().add_span_processor(span_processor)

# Use in code
with tracer.start_as_current_span("process_song") as span:
    span.set_attribute("song_id", song_id)
    span.set_attribute("user_id", user_id)
    
    with tracer.start_as_current_span("transcribe_audio"):
        result = transcribe(audio_file)
    
    with tracer.start_as_current_span("save_to_db"):
        save(result)
```

---

## Alerting

### Alert Rules

```yaml
# Critical Alerts (Page immediately)
- alert: HighErrorRate
  expr: rate(http_request_errors_total[5m]) > 0.01
  for: 2m
  severity: critical
  summary: "Error rate above 1%"

- alert: DatabaseDown
  expr: up{job="postgres"} == 0
  for: 1m
  severity: critical
  summary: "Database is down"

# Warning Alerts (Slack notification)
- alert: HighLatency
  expr: histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m])) > 0.5
  for: 5m
  severity: warning
  summary: "95th percentile latency > 500ms"

- alert: DiskSpaceLow
  expr: disk_usage_percent > 85
  for: 10m
  severity: warning
  summary: "Disk usage above 85%"

# Info Alerts (Daily digest)
- alert: DailyRevenueDrop
  expr: revenue_daily < revenue_daily offset 1d * 0.5
  severity: info
  summary: "Revenue dropped 50% from yesterday"
```

### Notification Channels

**PagerDuty** (Critical only):
- Database down
- Service unavailable
- Data loss detected

**Slack** (#alerts channel):
- High error rates
- Performance degradation
- Disk space warnings

**Email** (Daily digest):
- Performance summaries
- Cost reports
- Usage statistics

---

## Health Checks

### Endpoint Monitoring

```bash
# Basic health
curl https://khmerlyricsmastery.com/health
# Expected: {"status":"ok","timestamp":"..."}

# Detailed health
curl https://khmerlyricsmastery.com/health/detailed
# Expected: {"status":"healthy","checks":{"database":true,"redis":true}}

# Readiness probe (for Kubernetes)
curl https://khmerlyricsmastery.com/health/ready
# Used by k8s to determine if pod should receive traffic

# Liveness probe (for Kubernetes)
curl https://khmerlyricsmastery.com/health/live
# Used by k8s to restart unresponsive pods
```

### Synthetic Monitoring

**Uptime Checks** (every 60 seconds):
- Homepage loads
- API responds
- Health check passes
- SSL valid

**Runbook for Downtime:**
1. Check: https://status.khmerlyricsmastery.com
2. Check: Render dashboard
3. Check: Recent deployments
4. Rollback if needed: `./scripts/deploy.sh production --rollback`

---

## Dashboard Access

| Service | URL | Credentials |
|---------|-----|-------------|
| Grafana | https://grafana.khmerlyricsmastery.com | SSO |
| Prometheus | https://prometheus.internal | VPN required |
| Jaeger | https://jaeger.internal | VPN required |
| Render Dashboard | https://dashboard.render.com | Email |

---

## Runbooks

### High Error Rate

```bash
# 1. Check recent deployments
git log --oneline -10

# 2. Check error logs
kubectl logs -f deployment/web -n aokhmer | grep ERROR

# 3. Check external services
curl https://api.stripe.com/v1/health

# 4. If needed, rollback
./scripts/deploy.sh production --rollback
```

### Database Performance Issues

```bash
# 1. Check active connections
psql -c "SELECT count(*) FROM pg_stat_activity;"

# 2. Check slow queries
psql -c "SELECT * FROM pg_stat_statements ORDER BY mean_time DESC LIMIT 10;"

# 3. Check table sizes
psql -c "SELECT schemaname,tablename,pg_size_pretty(pg_total_relation_size(quote_ident(tablename))) FROM pg_tables WHERE schemaname='public';"
```

---

## Cost Monitoring

**Monthly Budget:** $500

| Service | Current | Budget | Status |
|---------|---------|--------|--------|
| Render Web | $85 | $100 | 🟢 |
| Render DB | $45 | $50 | 🟢 |
| Render Redis | $25 | $30 | 🟢 |
| External APIs | $120 | $150 | 🟡 |
| Storage | $30 | $50 | 🟢 |
| **Total** | **$305** | **$500** | 🟢 |

**Cost Alerts:**
- 80% of budget → Slack warning
- 100% of budget → PagerDuty

---

## Next Steps

1. Set up Grafana alerts
2. Configure PagerDuty on-call rotation
3. Create custom dashboards for business metrics
4. Set up weekly performance reports

**See Also:**
- [SOP 02: Self-Healing Workflows](../40-SOPs/Phase-2-God-Tier/02-Self-Healing.md)
- [Troubleshooting Guide](./TROUBLESHOOTING.md)
- [Maintenance Schedule](./MAINTENANCE.md)
