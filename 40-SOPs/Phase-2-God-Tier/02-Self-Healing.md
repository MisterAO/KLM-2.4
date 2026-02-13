# SELF_HEALING_WORKFLOWS.md

## **WORKFLOWS THAT FIX THEMSELVES**

**SOP ID:** INF-HEAL-001  
**Version:** 1.0.0  
**Classification:** CRITICAL - Operational Resilience  
**Owner:** Technician Agent + Guardian Agent  
**Review Cycle:** Continuous (Auto-Monitored)

---

## 🎯 PURPOSE

Transform KhmerLyricsMastery from "it broke, help!" into a **self-healing, fault-tolerant organism**. This SOP implements:

1. **Error Prediction** - Detect failures before they happen
2. **Automatic Recovery** - Fix issues without human intervention
3. **Graceful Degradation** - System stays functional even when components fail
4. **Chaos Engineering** - Deliberately break things to make them stronger

**Why This Matters:**
- You mentioned breaking things often - this catches and fixes them automatically
- 99.9% uptime even during failures
- Sleep through the night (alerts only for truly novel issues)
- Scale without proportional ops overhead

**Success Metrics:**
- MTTR (Mean Time To Recovery): < 5 minutes
- MTBF (Mean Time Between Failures): > 30 days
- Automated recovery rate: > 90%
- False positive rate: < 2%

---

## 🏗️ SELF-HEALING ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────────┐
│                    MONITORING LAYER                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │ Health       │  │ Error        │  │ Performance  │              │
│  │ Checks       │  │ Detection    │  │ Metrics      │              │
│  │  (Every 30s) │  │  (Real-time) │  │  (Stream)    │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
└─────────┼─────────────────┼─────────────────┼──────────────────────┘
          │                 │                 │
          └─────────────────┼─────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    ANALYSIS LAYER                                   │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  AI Anomaly Detection (Claude/GPT + Statistical Models)    │    │
│  │  ├─ Pattern Recognition - "This looks like..."             │    │
│  │  ├─ Root Cause Analysis - "Because X failed, Y broke"      │    │
│  │  └─ Impact Assessment - "Affects 12% of users"             │    │
│  └────────────────────────┬───────────────────────────────────┘    │
└───────────────────────────┼─────────────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    HEALING LAYER                                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │ Automatic    │  │ Circuit      │  │ Fallback     │              │
│  │ Remediation  │  │ Breaker      │  │ Strategies   │              │
│  │  (90% cases) │  │  (Protect)   │  │  (Degrade)   │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
└─────────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    HUMAN ESCALATION                                 │
│  Novel issues → Alert → Human intervention → Learn → Automate       │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📋 PREREQUISITES

### **Required**
- [ ] Prefect/Orchestrator with failure handling
- [ ] Datadog/New Relic for monitoring
- [ ] Redis for state management
- [ ] Circuit breaker library (pybreaker)
- [ ] Chaos engineering tool (Chaos Monkey)

### **Optional**
- [ ] PagerDuty for escalation
- [ ] AI model access (Claude/GPT-4)
- [ ] Load balancer with health checks

### **Setup Time**
- **Phase 1 (Basic):** 4-6 hours
- **Phase 2 (Advanced):** 12-16 hours
- **Phase 3 (Chaos):** 8-10 hours

---

## 🚀 PHASE 1: ERROR DETECTION & RECOVERY

### **Step 1.1: Health Check System**

#### **1.1.1 Create Health Monitor**

```python
# health_monitor.py
from dataclasses import dataclass
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import asyncio
import aiohttp
import redis
import json

@dataclass
class HealthStatus:
    service: str
    status: str  # 'healthy', 'degraded', 'unhealthy'
    latency_ms: float
    last_check: datetime
    error_count: int
    metadata: Dict

class HealthMonitor:
    """Monitor health of all services."""
    
    def __init__(self):
        self.redis = redis.Redis(host='localhost', port=6379, db=0)
        self.checks: Dict[str, callable] = {}
        self.thresholds = {
            'response_time_ms': 2000,  # 2 seconds
            'error_rate': 0.05,  # 5%
            'cpu_percent': 80,
            'memory_percent': 85
        }
    
    def register_check(self, name: str, check_func: callable):
        """Register a health check."""
        self.checks[name] = check_func
    
    async def run_all_checks(self) -> Dict[str, HealthStatus]:
        """Run all registered health checks."""
        results = {}
        
        async with aiohttp.ClientSession() as session:
            tasks = [
                self._run_check(name, func, session)
                for name, func in self.checks.items()
            ]
            check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for name, result in zip(self.checks.keys(), check_results):
            if isinstance(result, Exception):
                results[name] = HealthStatus(
                    service=name,
                    status='unhealthy',
                    latency_ms=0,
                    last_check=datetime.utcnow(),
                    error_count=1,
                    metadata={'error': str(result)}
                )
            else:
                results[name] = result
            
            # Store in Redis for trending
            self._store_metric(name, results[name])
        
        return results
    
    async def _run_check(
        self, 
        name: str, 
        check_func: callable, 
        session: aiohttp.ClientSession
    ) -> HealthStatus:
        """Run a single health check."""
        start_time = datetime.utcnow()
        
        try:
            result = await asyncio.wait_for(
                check_func(session),
                timeout=10.0
            )
            
            latency = (datetime.utcnow() - start_time).total_seconds() * 1000
            
            return HealthStatus(
                service=name,
                status='healthy' if result else 'degraded',
                latency_ms=latency,
                last_check=datetime.utcnow(),
                error_count=0,
                metadata={}
            )
            
        except asyncio.TimeoutError:
            return HealthStatus(
                service=name,
                status='unhealthy',
                latency_ms=10000,
                last_check=datetime.utcnow(),
                error_count=1,
                metadata={'error': 'Timeout'}
            )
        except Exception as e:
            return HealthStatus(
                service=name,
                status='unhealthy',
                latency_ms=0,
                last_check=datetime.utcnow(),
                error_count=1,
                metadata={'error': str(e)}
            )
    
    def _store_metric(self, service: str, status: HealthStatus):
        """Store health metric in Redis for trending."""
        key = f"health:{service}:{datetime.utcnow().strftime('%Y%m%d%H%M')}"
        self.redis.setex(
            key,
            86400,  # 24 hour TTL
            json.dumps({
                'status': status.status,
                'latency_ms': status.latency_ms,
                'timestamp': status.last_check.isoformat()
            })
        )
    
    async def check_service_health(self, service_name: str) -> HealthStatus:
        """Check specific service health."""
        if service_name in self.checks:
            async with aiohttp.ClientSession() as session:
                return await self._run_check(
                    service_name, 
                    self.checks[service_name], 
                    session
                )
        return None

# Usage: Register health checks
monitor = HealthMonitor()

# Supabase health check
async def check_supabase(session):
    async with session.get(
        f"{SUPABASE_URL}/rest/v1/",
        headers={"apikey": SUPABASE_KEY}
    ) as response:
        return response.status == 200

monitor.register_check('supabase', check_supabase)

# API health check
async def check_api(session):
    async with session.get("https://api.khmerlyricsmastery.com/health") as response:
        return response.status == 200

monitor.register_check('api', check_api)

# Run checks every 30 seconds
async def health_check_loop():
    while True:
        results = await monitor.run_all_checks()
        
        for service, status in results.items():
            if status.status != 'healthy':
                print(f"⚠️  {service}: {status.status} - {status.metadata}")
        
        await asyncio.sleep(30)

# Start monitoring
asyncio.run(health_check_loop())
```

#### **1.1.2 Anomaly Detection**

```python
# anomaly_detector.py
import numpy as np
from scipy import stats
from typing import List, Dict, Tuple
from datetime import datetime, timedelta

class AnomalyDetector:
    """Detect anomalies in system metrics."""
    
    def __init__(self, window_size: int = 60):
        self.window_size = window_size  # Lookback window in minutes
        self.baselines: Dict[str, Dict] = {}
    
    def learn_baseline(self, metric_name: str, historical_data: List[float]):
        """Learn normal behavior from historical data."""
        if len(historical_data) < 30:
            return
        
        # Calculate statistics
        mean = np.mean(historical_data)
        std = np.std(historical_data)
        
        # Use percentiles for non-normal distributions
        p5 = np.percentile(historical_data, 5)
        p95 = np.percentile(historical_data, 95)
        
        self.baselines[metric_name] = {
            'mean': mean,
            'std': std,
            'p5': p5,
            'p95': p95,
            'z_threshold': 3.0,  # Standard deviations
            'learned_at': datetime.utcnow()
        }
    
    def detect_anomaly(
        self, 
        metric_name: str, 
        value: float
    ) -> Tuple[bool, float, str]:
        """Detect if value is anomalous."""
        if metric_name not in self.baselines:
            return False, 0.0, "no_baseline"
        
        baseline = self.baselines[metric_name]
        
        # Method 1: Z-score for normal distributions
        if baseline['std'] > 0:
            z_score = abs(value - baseline['mean']) / baseline['std']
            if z_score > baseline['z_threshold']:
                return True, z_score, "z_score"
        
        # Method 2: Percentile-based for skewed distributions
        if value < baseline['p5'] or value > baseline['p95']:
            return True, 0.0, "percentile"
        
        return False, 0.0, "normal"
    
    def detect_pattern(
        self, 
        metric_name: str, 
        recent_values: List[float]
    ) -> Dict:
        """Detect patterns in recent data."""
        if len(recent_values) < 10:
            return {}
        
        patterns = {}
        
        # Trend detection
        x = np.arange(len(recent_values))
        slope, intercept, r_value, p_value, std_err = stats.linregress(x, recent_values)
        
        if r_value > 0.8 and slope > 0:
            patterns['trend'] = 'increasing'
            patterns['trend_strength'] = r_value
        elif r_value > 0.8 and slope < 0:
            patterns['trend'] = 'decreasing'
            patterns['trend_strength'] = r_value
        
        # Spike detection
        diff = np.diff(recent_values)
        if np.max(np.abs(diff)) > 3 * np.std(diff[:-1]):
            patterns['spike_detected'] = True
            patterns['spike_magnitude'] = np.max(np.abs(diff))
        
        # Seasonality check (if enough data)
        if len(recent_values) >= 60:
            # Simple autocorrelation
            autocorr = np.correlate(
                recent_values - np.mean(recent_values),
                recent_values - np.mean(recent_values),
                mode='full'
            )
            autocorr = autocorr[len(autocorr)//2:]
            
            # Check for daily pattern (assuming minute-level data)
            if len(autocorr) > 1440:  # 24 hours
                daily_peak = autocorr[1440]
                if daily_peak > 0.5:
                    patterns['seasonality'] = 'daily'
        
        return patterns

# Integration with health monitor
class PredictiveHealthMonitor(HealthMonitor):
    """Health monitor with predictive capabilities."""
    
    def __init__(self):
        super().__init__()
        self.anomaly_detector = AnomalyDetector()
        self.metric_history: Dict[str, List[float]] = {}
    
    def record_metric(self, metric_name: str, value: float):
        """Record metric and check for anomalies."""
        if metric_name not in self.metric_history:
            self.metric_history[metric_name] = []
        
        self.metric_history[metric_name].append(value)
        
        # Keep only last 24 hours (assuming 1-minute intervals)
        if len(self.metric_history[metric_name]) > 1440:
            self.metric_history[metric_name] = self.metric_history[metric_name][-1440:]
        
        # Learn baseline after 1 hour of data
        if len(self.metric_history[metric_name]) == 60:
            self.anomaly_detector.learn_baseline(
                metric_name,
                self.metric_history[metric_name]
            )
        
        # Detect anomalies
        if len(self.metric_history[metric_name]) > 60:
            is_anomaly, score, method = self.anomaly_detector.detect_anomaly(
                metric_name,
                value
            )
            
            if is_anomaly:
                return {
                    'anomaly_detected': True,
                    'metric': metric_name,
                    'value': value,
                    'score': score,
                    'method': method,
                    'baseline': self.anomaly_detector.baselines.get(metric_name)
                }
        
        return None
```

### **Step 1.2: Automatic Recovery**

#### **1.2.1 Self-Healing Actions**

```python
# self_healing.py
from typing import Dict, List, Optional, Callable
from dataclasses import dataclass
import asyncio
import time
from enum import Enum

class RecoveryAction(Enum):
    RESTART = "restart"
    CLEAR_CACHE = "clear_cache"
    SWITCH_PROVIDER = "switch_provider"
    SCALE_UP = "scale_up"
    ROLLBACK = "rollback"
    ALERT_HUMAN = "alert_human"

@dataclass
class HealingRule:
    """Rule for automatic healing."""
    condition: str  # e.g., "supabase.status == 'unhealthy'"
    action: RecoveryAction
    max_attempts: int = 3
    backoff_seconds: int = 30
    requires_approval: bool = False

class SelfHealingEngine:
    """Engine for automatic system recovery."""
    
    def __init__(self, health_monitor: HealthMonitor):
        self.health_monitor = health_monitor
        self.rules: List[HealingRule] = []
        self.attempts: Dict[str, int] = {}
        self.action_handlers: Dict[RecoveryAction, Callable] = {
            RecoveryAction.RESTART: self._restart_service,
            RecoveryAction.CLEAR_CACHE: self._clear_cache,
            RecoveryAction.SWITCH_PROVIDER: self._switch_provider,
            RecoveryAction.SCALE_UP: self._scale_up,
            RecoveryAction.ROLLBACK: self._rollback_deployment,
            RecoveryAction.ALERT_HUMAN: self._alert_human
        }
    
    def add_rule(self, rule: HealingRule):
        """Add a healing rule."""
        self.rules.append(rule)
    
    async def evaluate_and_heal(self, health_status: Dict[str, HealthStatus]):
        """Evaluate health and apply healing actions."""
        for rule in self.rules:
            if self._evaluate_condition(rule.condition, health_status):
                rule_id = f"{rule.condition}:{rule.action.value}"
                
                # Check attempt limit
                if self.attempts.get(rule_id, 0) >= rule.max_attempts:
                    print(f"Max attempts reached for {rule_id}, escalating...")
                    await self._escalate(rule, health_status)
                    continue
                
                # Execute healing action
                print(f"🔧 Executing {rule.action.value} for condition: {rule.condition}")
                
                handler = self.action_handlers.get(rule.action)
                if handler:
                    success = await handler(rule, health_status)
                    
                    if success:
                        self.attempts[rule_id] = 0
                        print(f"✅ Healing action successful: {rule.action.value}")
                    else:
                        self.attempts[rule_id] = self.attempts.get(rule_id, 0) + 1
                        print(f"❌ Healing action failed: {rule.action.value}")
                        
                        # Wait before retry
                        await asyncio.sleep(rule.backoff_seconds)
    
    def _evaluate_condition(
        self, 
        condition: str, 
        health_status: Dict[str, HealthStatus]
    ) -> bool:
        """Evaluate healing rule condition."""
        # Simple condition parser
        # Example: "supabase.status == 'unhealthy'"
        
        try:
            # Extract service and field
            parts = condition.split('.')
            service = parts[0]
            field_check = '.'.join(parts[1:])
            
            if service not in health_status:
                return False
            
            status = health_status[service]
            
            # Evaluate
            if '==' in field_check:
                field, value = field_check.split('==')
                field = field.strip()
                value = value.strip().strip("'\"")
                
                actual_value = getattr(status, field, None)
                return str(actual_value) == value
            
            elif '!=' in field_check:
                field, value = field_check.split('!=')
                field = field.strip()
                value = value.strip().strip("'\"")
                
                actual_value = getattr(status, field, None)
                return str(actual_value) != value
            
            elif '>' in field_check:
                field, value = field_check.split('>')
                field = field.strip()
                value = float(value.strip())
                
                actual_value = getattr(status, field, 0)
                return float(actual_value) > value
            
        except Exception as e:
            print(f"Error evaluating condition '{condition}': {e}")
            return False
        
        return False
    
    async def _restart_service(
        self, 
        rule: HealingRule, 
        health_status: Dict
    ) -> bool:
        """Restart a service."""
        # Extract service from condition
        service = rule.condition.split('.')[0]
        
        try:
            # Use systemd or docker-compose
            import subprocess
            result = subprocess.run(
                ['docker-compose', 'restart', service],
                capture_output=True,
                text=True,
                timeout=60
            )
            
            if result.returncode == 0:
                # Wait and verify
                await asyncio.sleep(10)
                new_status = await self.health_monitor.check_service_health(service)
                return new_status and new_status.status == 'healthy'
            
            return False
            
        except Exception as e:
            print(f"Restart failed: {e}")
            return False
    
    async def _clear_cache(
        self, 
        rule: HealingRule, 
        health_status: Dict
    ) -> bool:
        """Clear Redis cache."""
        try:
            self.health_monitor.redis.flushall()
            return True
        except Exception as e:
            print(f"Cache clear failed: {e}")
            return False
    
    async def _switch_provider(
        self, 
        rule: HealingRule, 
        health_status: Dict
    ) -> bool:
        """Switch to backup provider."""
        # Example: Switch from OpenAI to Anthropic
        service = rule.condition.split('.')[0]
        
        # Update configuration
        if service == 'openai':
            os.environ['AI_PROVIDER'] = 'anthropic'
            print("Switched AI provider: OpenAI -> Anthropic")
            return True
        
        return False
    
    async def _scale_up(
        self, 
        rule: HealingRule, 
        health_status: Dict
    ) -> bool:
        """Scale up resources."""
        # Implement auto-scaling logic
        # This is cloud-provider specific
        print("Scaling up resources...")
        return True
    
    async def _rollback_deployment(
        self, 
        rule: HealingRule, 
        health_status: Dict
    ) -> bool:
        """Rollback to previous version."""
        try:
            import subprocess
            result = subprocess.run(
                ['git', 'log', '--oneline', '-n', '10'],
                capture_output=True,
                text=True
            )
            
            # Get previous commit
            commits = result.stdout.strip().split('\n')
            if len(commits) > 1:
                previous_commit = commits[1].split()[0]
                
                # Rollback
                subprocess.run(
                    ['git', 'checkout', previous_commit],
                    check=True
                )
                
                print(f"Rolled back to {previous_commit}")
                return True
            
            return False
            
        except Exception as e:
            print(f"Rollback failed: {e}")
            return False
    
    async def _alert_human(
        self, 
        rule: HealingRule, 
        health_status: Dict
    ) -> bool:
        """Alert human operator."""
        # Send notification
        await self._send_alert(rule, health_status)
        return True
    
    async def _send_alert(self, rule: HealingRule, health_status: Dict):
        """Send alert to human."""
        message = f"""
🚨 **Self-Healing Escalation Required**

Condition: {rule.condition}
Action Required: {rule.action.value}
Attempts: {self.attempts.get(f"{rule.condition}:{rule.action.value}", 0)}

Current Status:
"""
        for service, status in health_status.items():
            message += f"- {service}: {status.status}\n"
        
        # Send to Slack/PagerDuty
        print(message)
    
    async def _escalate(self, rule: HealingRule, health_status: Dict):
        """Escalate to human after max attempts."""
        await self._alert_human(rule, health_status)

# Usage: Configure healing rules
engine = SelfHealingEngine(monitor)

# Rule 1: Restart if Supabase is unhealthy
engine.add_rule(HealingRule(
    condition="supabase.status == 'unhealthy'",
    action=RecoveryAction.RESTART,
    max_attempts=3,
    backoff_seconds=30
))

# Rule 2: Clear cache if API latency > 2 seconds
engine.add_rule(HealingRule(
    condition="api.latency_ms > 2000",
    action=RecoveryAction.CLEAR_CACHE,
    max_attempts=2,
    backoff_seconds=10
))

# Rule 3: Switch AI provider if OpenAI fails
engine.add_rule(HealingRule(
    condition="openai.status != 'healthy'",
    action=RecoveryAction.SWITCH_PROVIDER,
    max_attempts=1
))

# Rule 4: Scale up if high error rate
engine.add_rule(HealingRule(
    condition="api.error_count > 10",
    action=RecoveryAction.SCALE_UP,
    requires_approval=True
))

# Rule 5: Rollback if critical failure
engine.add_rule(HealingRule(
    condition="critical_services.status == 'unhealthy'",
    action=RecoveryAction.ROLLBACK,
    max_attempts=1
))

# Main healing loop
async def healing_loop():
    while True:
        health = await monitor.run_all_checks()
        await engine.evaluate_and_heal(health)
        await asyncio.sleep(30)

# Start healing
asyncio.run(healing_loop())
```

### **Step 1.3: Circuit Breaker Pattern**

```python
# circuit_breaker.py
from pybreaker import CircuitBreaker
from functools import wraps
import time
from typing import Optional
import asyncio

# Configure circuit breakers for external services
breakers = {
    'supabase': CircuitBreaker(
        fail_max=5,  # Open after 5 failures
        reset_timeout=60,  # Try again after 60 seconds
        expected_exception=Exception
    ),
    'openai': CircuitBreaker(
        fail_max=3,
        reset_timeout=30,
        expected_exception=Exception
    ),
    'stripe': CircuitBreaker(
        fail_max=3,
        reset_timeout=60,
        expected_exception=Exception
    ),
    'anthropic': CircuitBreaker(
        fail_max=3,
        reset_timeout=30,
        expected_exception=Exception
    )
}

def with_circuit_breaker(service_name: str, fallback=None):
    """Decorator to add circuit breaker to function."""
    def decorator(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            breaker = breakers.get(service_name)
            
            if not breaker:
                return await func(*args, **kwargs)
            
            try:
                return await breaker(func)(*args, **kwargs)
            except Exception as e:
                print(f"Circuit breaker open for {service_name}: {e}")
                
                if fallback:
                    return await fallback(*args, **kwargs)
                raise
        
        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            breaker = breakers.get(service_name)
            
            if not breaker:
                return func(*args, **kwargs)
            
            try:
                return breaker(func)(*args, **kwargs)
            except Exception as e:
                print(f"Circuit breaker open for {service_name}: {e}")
                
                if fallback:
                    return fallback(*args, **kwargs)
                raise
        
        return async_wrapper if asyncio.iscoroutinefunction(func) else sync_wrapper
    return decorator

# Usage example
@with_circuit_breaker('openai', fallback=use_anthropic)
async def generate_with_openai(prompt: str):
    """Generate text with OpenAI, with circuit breaker."""
    response = await openai_client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

async def use_anthropic(prompt: str):
    """Fallback to Anthropic if OpenAI fails."""
    print("Falling back to Anthropic...")
    response = await anthropic_client.messages.create(
        model="claude-3-7-sonnet-20241022",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text

# Circuit breaker state monitoring
def get_circuit_state(service_name: str) -> str:
    """Get current state of circuit breaker."""
    breaker = breakers.get(service_name)
    if not breaker:
        return 'unknown'
    
    from pybreaker import STATE_CLOSED, STATE_OPEN, STATE_HALF_OPEN
    
    if breaker.current_state == STATE_CLOSED:
        return 'closed'  # Normal operation
    elif breaker.current_state == STATE_OPEN:
        return 'open'  # Failing fast
    else:
        return 'half_open'  # Testing if recovered

# Add to health monitor
async def check_circuit_breakers(session) -> bool:
    """Health check for circuit breakers."""
    states = {name: get_circuit_state(name) for name in breakers.keys()}
    
    # Healthy if all are closed or half-open
    return all(state in ['closed', 'half_open'] for state in states.values())

monitor.register_check('circuit_breakers', check_circuit_breakers)
```

---

## 🔮 PHASE 2: PREDICTIVE HEALING

### **Step 2.1: AI-Powered Prediction**

```python
# predictive_healing.py
import numpy as np
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib
from typing import List, Dict, Tuple
import pandas as pd

class PredictiveHealer:
    """Predict failures before they happen."""
    
    def __init__(self):
        self.failure_predictor = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        self.anomaly_detector = IsolationForest(
            contamination=0.1,
            random_state=42
        )
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_names = [
            'cpu_percent',
            'memory_percent',
            'disk_io_wait',
            'network_latency',
            'error_rate_5m',
            'request_rate',
            'queue_depth',
            'response_time_p95',
            'active_connections',
            'cache_hit_rate'
        ]
    
    def train(self, historical_data: pd.DataFrame):
        """Train prediction models on historical data."""
        # Features: system metrics
        X = historical_data[self.feature_names]
        
        # Target: did failure occur in next 5 minutes?
        y = historical_data['failure_in_next_5m']
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        # Train models
        self.failure_predictor.fit(X_scaled, y)
        self.anomaly_detector.fit(X_scaled)
        
        self.is_trained = True
        
        # Save models
        joblib.dump(self.failure_predictor, 'models/failure_predictor.pkl')
        joblib.dump(self.anomaly_detector, 'models/anomaly_detector.pkl')
        joblib.dump(self.scaler, 'models/scaler.pkl')
    
    def predict_failure(
        self, 
        current_metrics: Dict[str, float]
    ) -> Tuple[bool, float, List[str]]:
        """Predict if failure is imminent."""
        if not self.is_trained:
            return False, 0.0, []
        
        # Prepare features
        features = np.array([[current_metrics.get(f, 0) for f in self.feature_names]])
        features_scaled = self.scaler.transform(features)
        
        # Predict failure probability
        failure_prob = self.failure_predictor.predict_proba(features_scaled)[0][1]
        
        # Check for anomalies
        is_anomaly = self.anomaly_detector.predict(features_scaled)[0] == -1
        
        # Determine risk factors
        risk_factors = []
        
        if current_metrics.get('cpu_percent', 0) > 85:
            risk_factors.append('high_cpu')
        if current_metrics.get('memory_percent', 0) > 90:
            risk_factors.append('high_memory')
        if current_metrics.get('error_rate_5m', 0) > 0.05:
            risk_factors.append('high_error_rate')
        if current_metrics.get('response_time_p95', 0) > 2000:
            risk_factors.append('slow_response')
        if current_metrics.get('queue_depth', 0) > 100:
            risk_factors.append('queue_backlog')
        
        # Combine predictions
        will_fail = failure_prob > 0.7 or (is_anomaly and failure_prob > 0.5)
        
        return will_fail, failure_prob, risk_factors
    
    def recommend_action(
        self, 
        failure_prob: float,
        risk_factors: List[str]
    ) -> str:
        """Recommend preventive action."""
        if failure_prob > 0.9:
            return "immediate_action_required"
        elif failure_prob > 0.7:
            return "prepare_for_intervention"
        elif 'high_cpu' in risk_factors:
            return "scale_up_cpu"
        elif 'high_memory' in risk_factors:
            return "scale_up_memory"
        elif 'high_error_rate' in risk_factors:
            return "investigate_errors"
        elif 'slow_response' in risk_factors:
            return "optimize_queries"
        else:
            return "monitor_closely"

# Usage in monitoring loop
async def predictive_monitoring_loop():
    predictor = PredictiveHealer()
    
    # Load pre-trained model
    try:
        predictor.failure_predictor = joblib.load('models/failure_predictor.pkl')
        predictor.anomaly_detector = joblib.load('models/anomaly_detector.pkl')
        predictor.scaler = joblib.load('models/scaler.pkl')
        predictor.is_trained = True
    except FileNotFoundError:
        print("No trained model found. Run training first.")
        return
    
    while True:
        # Collect current metrics
        metrics = await collect_system_metrics()
        
        # Predict failure
        will_fail, prob, factors = predictor.predict_failure(metrics)
        
        if will_fail:
            print(f"⚠️  Failure predicted (probability: {prob:.2%})")
            print(f"Risk factors: {factors}")
            
            # Take preventive action
            action = predictor.recommend_action(prob, factors)
            await execute_preventive_action(action, factors)
        
        await asyncio.sleep(60)  # Check every minute

async def collect_system_metrics() -> Dict[str, float]:
    """Collect current system metrics."""
    import psutil
    
    return {
        'cpu_percent': psutil.cpu_percent(interval=1),
        'memory_percent': psutil.virtual_memory().percent,
        'disk_io_wait': psutil.disk_io_counters().read_time if psutil.disk_io_counters() else 0,
        'network_latency': await measure_latency(),
        'error_rate_5m': get_error_rate(minutes=5),
        'request_rate': get_request_rate(),
        'queue_depth': get_queue_depth(),
        'response_time_p95': get_response_time_percentile(95),
        'active_connections': get_active_connections(),
        'cache_hit_rate': get_cache_hit_rate()
    }

async def execute_preventive_action(action: str, factors: List[str]):
    """Execute preventive action based on prediction."""
    if action == "scale_up_cpu":
        print("Preventive action: Scaling up CPU resources")
        # Trigger auto-scaling
        
    elif action == "scale_up_memory":
        print("Preventive action: Scaling up memory")
        # Trigger auto-scaling
        
    elif action == "clear_cache":
        print("Preventive action: Clearing cache")
        redis_client.flushall()
        
    elif action == "investigate_errors":
        print("Preventive action: Analyzing error patterns")
        # Alert with context
        await send_alert(f"High error rate predicted. Factors: {factors}")
        
    elif action == "immediate_action_required":
        print("🚨 Critical: Immediate action required!")
        # Page on-call engineer
        await page_on_call(f"Critical failure predicted with {factors}")
```

---

## 💥 PHASE 3: CHAOS ENGINEERING

### **Step 3.1: Chaos Testing**

```python
# chaos_engineering.py
import random
import asyncio
from typing import List, Dict
from dataclasses import dataclass
import docker
import subprocess

@dataclass
class ChaosExperiment:
    """Definition of a chaos experiment."""
    name: str
    description: str
    target_service: str
    failure_type: str
    duration_seconds: int
    expected_recovery_time: int

class ChaosEngineer:
    """Deliberately inject failures to test resilience."""
    
    def __init__(self):
        self.experiments: List[ChaosExperiment] = []
        self.docker_client = docker.from_env()
        self.is_running = False
    
    def register_experiment(self, experiment: ChaosExperiment):
        """Register a chaos experiment."""
        self.experiments.append(experiment)
    
    async def run_experiment(self, experiment: ChaosExperiment):
        """Execute a single chaos experiment."""
        print(f"🔥 Starting chaos experiment: {experiment.name}")
        print(f"   Target: {experiment.target_service}")
        print(f"   Failure: {experiment.failure_type}")
        print(f"   Duration: {experiment.duration_seconds}s")
        
        # Pre-experiment health check
        health_before = await self._check_health()
        
        try:
            # Inject failure
            await self._inject_failure(experiment)
            
            # Monitor system response
            start_time = time.time()
            recovery_detected = False
            
            while time.time() - start_time < experiment.duration_seconds:
                health = await self._check_health()
                
                # Check if service recovered
                if health.get(experiment.target_service) == 'healthy':
                    recovery_time = time.time() - start_time
                    recovery_detected = True
                    print(f"✅ Service recovered in {recovery_time:.1f}s")
                    break
                
                await asyncio.sleep(1)
            
            # Evaluate results
            if not recovery_detected:
                print(f"❌ Service did not recover within {experiment.duration_seconds}s")
                await self._automatic_recovery(experiment)
            
            # Post-experiment validation
            health_after = await self._check_health()
            
            return {
                'experiment': experiment.name,
                'success': recovery_detected,
                'recovery_time': recovery_time if recovery_detected else None,
                'health_before': health_before,
                'health_after': health_after
            }
            
        except Exception as e:
            print(f"Experiment failed: {e}")
            await self._automatic_recovery(experiment)
            raise
    
    async def _inject_failure(self, experiment: ChaosExperiment):
        """Inject specific type of failure."""
        
        if experiment.failure_type == 'container_stop':
            # Stop Docker container
            try:
                container = self.docker_client.containers.get(experiment.target_service)
                container.stop(timeout=5)
                print(f"Stopped container: {experiment.target_service}")
            except Exception as e:
                print(f"Failed to stop container: {e}")
        
        elif experiment.failure_type == 'network_partition':
            # Simulate network partition
            subprocess.run([
                'docker', 'network', 'disconnect',
                'bridge', experiment.target_service
            ])
            print(f"Disconnected {experiment.target_service} from network")
        
        elif experiment.failure_type == 'cpu_stress':
            # Stress CPU
            subprocess.Popen([
                'docker', 'exec', experiment.target_service,
                'stress', '--cpu', '4', '--timeout', str(experiment.duration_seconds)
            ])
            print(f"Started CPU stress on {experiment.target_service}")
        
        elif experiment.failure_type == 'memory_pressure':
            # Consume memory
            subprocess.Popen([
                'docker', 'exec', experiment.target_service,
                'stress', '--vm', '2', '--vm-bytes', '512M',
                '--timeout', str(experiment.duration_seconds)
            ])
            print(f"Started memory pressure on {experiment.target_service}")
        
        elif experiment.failure_type == 'latency_injection':
            # Add network latency
            subprocess.run([
                'docker', 'exec', experiment.target_service,
                'tc', 'qdisc', 'add', 'dev', 'eth0', 'root', 'netem',
                'delay', '1000ms', '100ms'
            ])
            print(f"Injected latency into {experiment.target_service}")
        
        elif experiment.failure_type == 'database_slowdown':
            # Slow down database queries
            # This would require specific database hooks
            print(f"Simulating database slowdown for {experiment.target_service}")
        
        else:
            raise ValueError(f"Unknown failure type: {experiment.failure_type}")
    
    async def _automatic_recovery(self, experiment: ChaosExperiment):
        """Automatically recover from experiment."""
        print("Initiating automatic recovery...")
        
        if experiment.failure_type == 'container_stop':
            try:
                container = self.docker_client.containers.get(experiment.target_service)
                container.start()
                print(f"Restarted container: {experiment.target_service}")
            except:
                # Container might not exist, recreate
                subprocess.run(['docker-compose', 'up', '-d', experiment.target_service])
        
        elif experiment.failure_type == 'network_partition':
            subprocess.run([
                'docker', 'network', 'connect',
                'bridge', experiment.target_service
            ])
            print(f"Reconnected {experiment.target_service} to network")
        
        elif experiment.failure_type == 'latency_injection':
            subprocess.run([
                'docker', 'exec', experiment.target_service,
                'tc', 'qdisc', 'del', 'dev', 'eth0', 'root'
            ])
            print(f"Removed latency injection from {experiment.target_service}")
        
        # Wait for recovery
        await asyncio.sleep(5)
    
    async def _check_health(self) -> Dict[str, str]:
        """Check health of all services."""
        # Use existing health monitor
        return await monitor.run_all_checks()
    
    async def run_random_experiment(self):
        """Run a randomly selected experiment."""
        if not self.experiments:
            print("No experiments registered")
            return
        
        experiment = random.choice(self.experiments)
        return await self.run_experiment(experiment)
    
    async def run_all_experiments(self):
        """Run all registered experiments."""
        results = []
        
        for experiment in self.experiments:
            result = await self.run_experiment(experiment)
            results.append(result)
            
            # Wait between experiments
            await asyncio.sleep(30)
        
        return results

# Register chaos experiments
chaos = ChaosEngineer()

chaos.register_experiment(ChaosExperiment(
    name="supabase_failure",
    description="Test database failover",
    target_service="supabase-db",
    failure_type="container_stop",
    duration_seconds=60,
    expected_recovery_time=30
))

chaos.register_experiment(ChaosExperiment(
    name="api_cpu_stress",
    description="Test API autoscaling under load",
    target_service="api",
    failure_type="cpu_stress",
    duration_seconds=120,
    expected_recovery_time=60
))

chaos.register_experiment(ChaosExperiment(
    name="network_latency",
    description="Test system behavior under network delay",
    target_service="api",
    failure_type="latency_injection",
    duration_seconds=90,
    expected_recovery_time=10
))

# Schedule chaos experiments (run weekly in staging)
async def chaos_schedule():
    """Run chaos experiments on schedule."""
    while True:
        # Wait for weekend
        now = datetime.now()
        if now.weekday() == 5 and now.hour == 2:  # Saturday 2 AM
            print("🎲 Running scheduled chaos experiments...")
            await chaos.run_all_experiments()
            
            # Wait a week
            await asyncio.sleep(7 * 24 * 3600)
        else:
            await asyncio.sleep(3600)  # Check every hour
```

---

## 📊 MONITORING DASHBOARD

### **Key Metrics to Track**

```yaml
# healing_metrics.yaml
reliability:
  mttr_seconds: < 300  # Mean time to recovery
  mtbf_hours: > 720    # Mean time between failures
  uptime_percent: > 99.9
  
healing:
  auto_recovery_rate: > 90  # % of issues auto-resolved
  false_positive_rate: < 2  # % of unnecessary interventions
  prediction_accuracy: > 85  # % of predicted failures that occurred
  
performance:
  detection_time_ms: < 1000  # Time to detect issue
  healing_time_ms: < 5000    # Time to apply fix
  prediction_horizon_min: 5  # How far ahead we predict
  
circuit_breakers:
  open_circuits: 0  # Should always be 0 in steady state
  half_open_circuits: <= 2  # Testing recovery
  fallback_activations: track  # Monitor for patterns
```

---

## 🎓 BEST PRACTICES

### **Design Principles**

1. **Fail Fast, Recover Faster**
   - Detect issues in < 1 second
   - Apply fixes in < 5 minutes
   - Never wait for human intervention on known issues

2. **Graceful Degradation**
   - Core functionality always works
   - Nice-to-have features can fail
   - Always have a fallback

3. **Observability First**
   - Every healing action is logged
   - All decisions are explainable
   - Humans can understand why system acted

4. **Learn from Failure**
   - Every incident improves the system
   - Capture failure patterns
   - Retrain models regularly

### **Common Patterns**

```python
# Pattern 1: Retry with exponential backoff
async def with_retry(func, max_attempts=3):
    for attempt in range(max_attempts):
        try:
            return await func()
        except Exception as e:
            if attempt == max_attempts - 1:
                raise
            wait_time = 2 ** attempt
            print(f"Attempt {attempt + 1} failed, waiting {wait_time}s...")
            await asyncio.sleep(wait_time)

# Pattern 2: Fallback chain
async def with_fallbacks(primary, fallbacks: list):
    for func in [primary] + fallbacks:
        try:
            return await func()
        except Exception as e:
            print(f"{func.__name__} failed: {e}")
            continue
    raise Exception("All fallbacks failed")

# Pattern 3: Timeout wrapper
async def with_timeout(func, timeout_seconds: int):
    try:
        return await asyncio.wait_for(func(), timeout=timeout_seconds)
    except asyncio.TimeoutError:
        raise Exception(f"Operation timed out after {timeout_seconds}s")
```

---

## 🚀 QUICK START

### **1. Install Dependencies**
```bash
pip install pybreaker scikit-learn aiohttp redis
```

### **2. Start Health Monitor**
```python
# Start monitoring in background
python -c "import asyncio; asyncio.run(healing_loop())"
```

### **3. Test Circuit Breaker**
```python
# Simulate OpenAI failure
# Circuit should open after 3 failures
for i in range(5):
    try:
        result = await generate_with_openai("test")
    except Exception as e:
        print(f"Call {i+1} failed: {e}")
```

### **4. Run Chaos Experiment**
```python
# Run one experiment
result = await chaos.run_experiment(chaos.experiments[0])
print(f"Recovery time: {result['recovery_time']}s")
```

---

**Your system will now heal itself. Sleep better. 🌙**
