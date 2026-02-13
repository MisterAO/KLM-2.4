# Infrastructure Stack

## Description
Complete infrastructure architecture from DNS through to monitoring.

## Diagram

```mermaid
flowchart TB
    subgraph DNS["🌐 DNS Layer"]
        D1["CloudFlare<br/>DNS + CDN + WAF"]
        D2["Route 53<br/>Health Checks"]
    end

    subgraph Edge["⚡ Edge Layer"]
        E1["CloudFlare Workers<br/>Edge Functions"]
        E2["CloudFront<br/>Static Assets"]
        E3["DDoS Protection"]
    end

    subgraph LoadBalancers["⚖️ Load Balancers"]
        LB1["AWS ALB<br/>Application"]
        LB2["NGINX Ingress<br/>Kubernetes"]
        LB3["Internal LB<br/>Services"]
    end

    subgraph KubernetesCluster["☸️ Kubernetes Cluster"]
        subgraph ControlPlane["Control Plane"]
            CP1["API Server"]
            CP2["etcd"]
            CP3["Scheduler"]
            CP4["Controller Manager"]
        end

        subgraph WorkerNodes["Worker Nodes"]
            subgraph Node1["Node 1"]
                P1["API Pod"]
                P2["Agent Pod"]
            end
            subgraph Node2["Node 2"]
                P3["Worker Pod"]
                P4["Cache Pod"]
            end
            subgraph Node3["Node 3"]
                P5["n8n Pod"]
                P6["Prefect Pod"]
            end
        end

        subgraph Services["Services"]
            S1["API Service"]
            S2["Agent Service"]
            S3["WebSocket Service"]
        end
    end

    subgraph DataStores["💾 Data Stores"]
        DS1["Supabase<br/>PostgreSQL"]
        DS2["Chroma<br/>Vector DB"]
        DS3["Redis<br/>Cluster"]
        DS4["S3<br/>Object Store"]
        DS5["ClickHouse<br/>Analytics"]
    end

    subgraph Monitoring["📊 Monitoring"]
        M1["Prometheus<br/>Metrics"]
        M2["Grafana<br/>Dashboards"]
        M3["Loki<br/>Logs"]
        M4["Jaeger<br/>Traces"]
        M5["PagerDuty<br/>Alerts"]
    end

    DNS --> Edge
    Edge --> LoadBalancers
    LoadBalancers --> KubernetesCluster
    KubernetesCluster --> DataStores
    KubernetesCluster --> Monitoring
```

## Layer Details

### DNS Layer
- **CloudFlare**: Primary DNS, CDN, WAF
- **Route 53**: AWS DNS with health checks
- **Geo-routing**: Route users to nearest region

### Edge Layer
- **CloudFlare Workers**: Edge computing
- **CloudFront**: Static asset delivery
- **DDoS Protection**: Mitigation at edge

### Load Balancers
- **AWS ALB**: Application layer routing
- **NGINX Ingress**: Kubernetes ingress
- **Internal LB**: Service-to-service communication

### Kubernetes Cluster

#### Control Plane
- **API Server**: Cluster management
- **etcd**: Distributed state store
- **Scheduler**: Pod placement
- **Controller Manager**: Resource controllers

#### Worker Nodes
- **Node 1**: API and Agent pods
- **Node 2**: Workers and cache
- **Node 3**: Workflow engines

#### Services
- **API Service**: REST API endpoints
- **Agent Service**: Agent swarm
- **WebSocket Service**: Real-time features

### Data Stores
- **Supabase**: PostgreSQL + pgvector
- **Chroma**: Vector database
- **Redis**: Cache and sessions
- **S3**: Object storage
- **ClickHouse**: Analytics

### Monitoring
- **Prometheus**: Metrics collection
- **Grafana**: Visualization
- **Loki**: Log aggregation
- **Jaeger**: Distributed tracing
- **PagerDuty**: Alerting

## High Availability

- Multi-zone deployment
- Auto-scaling enabled
- Database replicas
- Backup strategies
- Disaster recovery plans
