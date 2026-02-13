# CACHING_STRATEGY.md

## **SPEED WITHOUT COMPROMISE**

**SOP ID:** INF-CACHE-001  
**Version:** 1.0.0  
**Classification:** PERFORMANCE CRITICAL  
**Owner:** Technician Agent  
**Review Cycle:** Quarterly

---

## 🎯 PURPOSE

Implement enterprise-grade caching for KhmerLyricsMastery to achieve:

1. **Sub-100ms Response Times** - For 95th percentile of requests
2. **90% Cache Hit Rate** - Minimize database load
3. **Infinite Scale** - Handle traffic spikes without degradation
4. **Cost Efficiency** - Reduce compute and database costs by 60-80%

**Success Metrics:**
- API response time p50: < 50ms, p95: < 100ms, p99: < 200ms
- Cache hit rate: > 90%
- Database query reduction: > 80%
- Infrastructure cost savings: 60-70%

---

## 🏗️ CACHING ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────────┐
│                    CLIENT LAYER                                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │ Browser      │  │ Mobile App   │  │ CDN          │              │
│  │ Cache        │  │ Cache        │  │ (Cloudflare) │              │
│  │  (Local)     │  │  (Local)     │  │  (Global)    │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
└─────────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    EDGE LAYER                                       │
│  ┌────────────────────────────────────────────────────────────┐    │
│  │  Cloudflare Cache (Static Assets, API Responses)          │    │
│  │  ├─ Static: 30 days                                       │    │
│  │  ├─ API: 5 minutes (configurable per endpoint)            │    │
│  │  └─ Media: 1 year (immutable URLs)                        │    │
│  └────────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │ In-Memory    │  │ Redis        │  │ Database     │              │
│  │ Cache        │  │ Cache        │  │ Query Cache  │              │
│  │ (LRU)        │  │ (Distributed)│  │ (Supabase)   │              │
│  │  100MB/app   │  │  5GB shared  │  │  Auto        │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📋 PREREQUISITES

- [ ] Redis server (local or Upstash)
- [ ] Cloudflare Pro/Business
- [ ] Application framework with caching support
- [ ] Monitoring (Datadog/New Relic)

### **Setup Time**
- **Phase 1 (Basic):** 2-3 hours
- **Phase 2 (Advanced):** 4-6 hours
- **Phase 3 (Enterprise):** 8-10 hours

---

## 🚀 PHASE 1: REDIS CACHE LAYER

### **Step 1.1: Setup Redis**

#### **Option A: Self-Hosted (Development)**
```bash
# Install Redis
docker run -d \
  --name klm-redis \
  -p 6379:6379 \
  redis:7-alpine \
  redis-server \
    --maxmemory 512mb \
    --maxmemory-policy allkeys-lru \
    --appendonly yes \
    --save 60 1000
```

#### **Option B: Upstash (Production)**
```bash
# Sign up at upstash.com
# Create Redis database
# Copy REST URL and token

# Configuration
REDIS_URL=redis://default:password@host.upstash.io:6379
```

#### **Option C: Redis Cluster (Enterprise)**
```bash
# For horizontal scaling
docker-compose up -d redis-cluster
```

### **Step 1.2: Python Cache Client**

```python
# cache_manager.py
import redis
import json
import pickle
import hashlib
from functools import wraps
from typing import Any, Optional, Callable
from datetime import timedelta
import logging

logger = logging.getLogger(__name__)

class CacheManager:
    """Centralized cache management for KLM."""
    
    def __init__(self, redis_url: str = None):
        self.redis = redis.from_url(
            redis_url or os.getenv('REDIS_URL', 'redis://localhost:6379'),
            decode_responses=True,
            socket_connect_timeout=5,
            socket_timeout=5,
            retry_on_timeout=True
        )
        
        # Cache configuration
        self.ttls = {
            'user_session': 3600,  # 1 hour
            'song_data': 86400,    # 24 hours
            'search_results': 300, # 5 minutes
            'api_response': 60,    # 1 minute
            'static_data': 604800, # 1 week
            'computation': 3600,   # 1 hour
        }
    
    def _generate_key(self, prefix: str, identifier: Any) -> str:
        """Generate cache key."""
        if isinstance(identifier, dict):
            # Sort dict for consistent hashing
            identifier_str = json.dumps(identifier, sort_keys=True)
        else:
            identifier_str = str(identifier)
        
        key = f"{prefix}:{hashlib.md5(identifier_str.encode()).hexdigest()}"
        return key
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache."""
        try:
            value = self.redis.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            logger.error(f"Cache get error: {e}")
            return None
    
    def set(
        self, 
        key: str, 
        value: Any, 
        ttl: int = None,
        nx: bool = False  # Only set if not exists
    ) -> bool:
        """Set value in cache."""
        try:
            serialized = json.dumps(value, default=str)
            
            if nx:
                return self.redis.setex(key, ttl or 3600, serialized, nx=True)
            else:
                return self.redis.setex(key, ttl or 3600, serialized)
        except Exception as e:
            logger.error(f"Cache set error: {e}")
            return False
    
    def delete(self, key: str) -> bool:
        """Delete key from cache."""
        try:
            return self.redis.delete(key) > 0
        except Exception as e:
            logger.error(f"Cache delete error: {e}")
            return False
    
    def delete_pattern(self, pattern: str) -> int:
        """Delete all keys matching pattern."""
        try:
            keys = self.redis.keys(pattern)
            if keys:
                return self.redis.delete(*keys)
            return 0
        except Exception as e:
            logger.error(f"Cache delete pattern error: {e}")
            return 0
    
    def get_or_set(
        self, 
        key: str, 
        callback: Callable, 
        ttl: int = None
    ) -> Any:
        """Get from cache or compute and store."""
        cached = self.get(key)
        if cached is not None:
            return cached
        
        # Compute value
        value = callback()
        
        # Store in cache
        self.set(key, value, ttl)
        
        return value
    
    async def get_or_set_async(
        self, 
        key: str, 
        callback: Callable, 
        ttl: int = None
    ) -> Any:
        """Async version of get_or_set."""
        cached = self.get(key)
        if cached is not None:
            return cached
        
        # Compute value
        if asyncio.iscoroutinefunction(callback):
            value = await callback()
        else:
            value = callback()
        
        # Store in cache
        self.set(key, value, ttl)
        
        return value
    
    def increment(self, key: str, amount: int = 1) -> int:
        """Atomically increment value."""
        try:
            return self.redis.incrby(key, amount)
        except Exception as e:
            logger.error(f"Cache increment error: {e}")
            return 0
    
    def expire(self, key: str, ttl: int) -> bool:
        """Set expiration on key."""
        try:
            return self.redis.expire(key, ttl)
        except Exception as e:
            logger.error(f"Cache expire error: {e}")
            return False
    
    def get_stats(self) -> dict:
        """Get cache statistics."""
        try:
            info = self.redis.info()
            return {
                'used_memory_mb': info.get('used_memory', 0) / 1024 / 1024,
                'connected_clients': info.get('connected_clients', 0),
                'total_keys': self.redis.dbsize(),
                'hit_rate': info.get('keyspace_hits', 0) / max(
                    info.get('keyspace_hits', 0) + info.get('keyspace_misses', 1), 1
                ),
                'evicted_keys': info.get('evicted_keys', 0),
                'expired_keys': info.get('expired_keys', 0)
            }
        except Exception as e:
            logger.error(f"Cache stats error: {e}")
            return {}

# Global cache instance
cache = CacheManager()

# Decorator for function caching
def cached(prefix: str, ttl: int = 3600, key_func: Callable = None):
    """Decorator to cache function results."""
    def decorator(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            # Generate cache key
            if key_func:
                cache_key = key_func(*args, **kwargs)
            else:
                # Default: hash args
                key_data = {'args': args, 'kwargs': kwargs}
                cache_key = cache._generate_key(prefix, key_data)
            
            # Try cache first
            cached_value = cache.get(cache_key)
            if cached_value is not None:
                logger.debug(f"Cache hit: {cache_key}")
                return cached_value
            
            # Compute and cache
            logger.debug(f"Cache miss: {cache_key}")
            result = await func(*args, **kwargs)
            cache.set(cache_key, result, ttl)
            return result
        
        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            if key_func:
                cache_key = key_func(*args, **kwargs)
            else:
                key_data = {'args': args, 'kwargs': kwargs}
                cache_key = cache._generate_key(prefix, key_data)
            
            cached_value = cache.get(cache_key)
            if cached_value is not None:
                return cached_value
            
            result = func(*args, **kwargs)
            cache.set(cache_key, result, ttl)
            return result
        
        return async_wrapper if asyncio.iscoroutinefunction(func) else sync_wrapper
    return decorator

# Cache invalidation decorator
def invalidate_cache(pattern: str):
    """Decorator to invalidate cache after function execution."""
    def decorator(func):
        @wraps(func)
        async def async_wrapper(*args, **kwargs):
            result = await func(*args, **kwargs)
            # Invalidate cache
            cache.delete_pattern(pattern)
            return result
        
        @wraps(func)
        def sync_wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            cache.delete_pattern(pattern)
            return result
        
        return async_wrapper if asyncio.iscoroutinefunction(func) else sync_wrapper
    return decorator
```

### **Step 1.3: Application Integration**

```python
# app.py - Flask/FastAPI integration
from cache_manager import cache, cached, invalidate_cache

# Example 1: Cache expensive computations
@cached(prefix="song_lyrics", ttl=86400)
async def get_song_lyrics(song_id: str):
    """Get song lyrics with caching."""
    result = await supabase.table('songs').select('lyrics').eq('id', song_id).execute()
    return result.data[0] if result.data else None

# Example 2: Cache search results
@cached(prefix="search", ttl=300)
async def search_songs(query: str, filters: dict = None):
    """Search songs with result caching."""
    # Expensive search operation
    results = await perform_search(query, filters)
    return results

# Example 3: Cache user sessions
@cached(prefix="user_session", ttl=3600)
async def get_user_session(user_id: str):
    """Get user session data."""
    return await supabase.table('users').select('*').eq('id', user_id).execute()

# Example 4: Invalidate on update
@invalidate_cache("song_*")
async def update_song(song_id: str, data: dict):
    """Update song and invalidate cache."""
    result = await supabase.table('songs').update(data).eq('id', song_id).execute()
    return result

# API endpoint with caching
@app.route('/api/songs/<song_id>')
async def get_song(song_id):
    """Get song with caching."""
    # Try cache
    cached_song = cache.get(f"song:{song_id}")
    if cached_song:
        return jsonify(cached_song)
    
    # Fetch from database
    song = await get_song_lyrics(song_id)
    if song:
        # Cache for 24 hours
        cache.set(f"song:{song_id}", song, ttl=86400)
        return jsonify(song)
    
    return jsonify({"error": "Not found"}), 404
```

### **Step 1.4: Cache Warming**

```python
# cache_warming.py
import asyncio
from typing import List

class CacheWarmer:
    """Pre-populate cache with hot data."""
    
    def __init__(self, cache: CacheManager):
        self.cache = cache
    
    async def warm_song_cache(self, song_ids: List[str]):
        """Pre-load song data into cache."""
        print(f"Warming cache for {len(song_ids)} songs...")
        
        for song_id in song_ids:
            try:
                song = await get_song_lyrics(song_id)
                if song:
                    self.cache.set(f"song:{song_id}", song, ttl=86400)
            except Exception as e:
                logger.error(f"Failed to warm cache for {song_id}: {e}")
        
        print("Cache warming complete")
    
    async def warm_popular_searches(self):
        """Pre-load popular search results."""
        # Get popular queries from analytics
        popular_queries = await get_popular_queries(limit=100)
        
        for query in popular_queries:
            try:
                results = await search_songs(query['query'])
                self.cache.set(
                    f"search:{query['query']}", 
                    results, 
                    ttl=3600
                )
            except Exception as e:
                logger.error(f"Failed to warm search cache: {e}")
    
    async def warm_user_sessions(self, user_ids: List[str]):
        """Pre-load user session data."""
        for user_id in user_ids:
            try:
                session = await get_user_session(user_id)
                self.cache.set(f"user_session:{user_id}", session, ttl=3600)
            except Exception as e:
                logger.error(f"Failed to warm user cache: {e}")

# Run cache warming on startup
async def startup_cache_warm():
    """Warm cache on application startup."""
    warmer = CacheWarmer(cache)
    
    # Warm popular songs
    popular_songs = await get_popular_songs(limit=1000)
    await warmer.warm_song_cache([s['id'] for s in popular_songs])
    
    # Warm popular searches
    await warmer.warm_popular_searches()
    
    print("✅ Cache warming complete")

# Schedule periodic re-warming
async def periodic_cache_warm():
    """Re-warm cache periodically."""
    while True:
        await asyncio.sleep(3600)  # Every hour
        await startup_cache_warm()
```

---

## 🚀 PHASE 2: MULTI-LAYER CACHING

### **Step 2.1: In-Memory LRU Cache**

```python
# lru_cache.py
from functools import lru_cache
from cachetools import TTLCache
import threading

# Thread-safe in-memory cache
memory_cache = TTLCache(maxsize=1000, ttl=300)
cache_lock = threading.RLock()

def memory_cached(maxsize: int = 128, ttl: int = 300):
    """Decorator for in-memory caching."""
    def decorator(func):
        cache = TTLCache(maxsize=maxsize, ttl=ttl)
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Create key from args
            key = str(args) + str(sorted(kwargs.items()))
            
            with cache_lock:
                if key in cache:
                    return cache[key]
            
            result = func(*args, **kwargs)
            
            with cache_lock:
                cache[key] = result
            
            return result
        
        return wrapper
    return decorator

# Usage: Cache database schema
@memory_cached(maxsize=1, ttl=3600)
def get_database_schema():
    """Cache schema in memory (rarely changes)."""
    return fetch_schema_from_db()

# Usage: Cache configuration
@memory_cached(maxsize=10, ttl=600)
def get_config(key: str):
    """Cache configuration values."""
    return fetch_config_from_db(key)
```

### **Step 2.2: CDN Caching (Cloudflare)**

```python
# cdn_cache.py
import requests

class CDNCacheManager:
    """Manage Cloudflare CDN caching."""
    
    def __init__(self, api_token: str, zone_id: str):
        self.api_token = api_token
        self.zone_id = zone_id
        self.base_url = f"https://api.cloudflare.com/client/v4/zones/{zone_id}"
    
    def purge_cache(self, urls: list = None):
        """Purge CDN cache."""
        headers = {
            "Authorization": f"Bearer {self.api_token}",
            "Content-Type": "application/json"
        }
        
        if urls:
            # Purge specific URLs
            data = {"files": urls}
        else:
            # Purge everything
            data = {"purge_everything": True}
        
        response = requests.post(
            f"{self.base_url}/purge_cache",
            headers=headers,
            json=data
        )
        
        return response.json()
    
    def set_cache_rules(self):
        """Configure cache rules via API."""
        headers = {
            "Authorization": f"Bearer {self.api_token}",
            "Content-Type": "application/json"
        }
        
        rules = [
            {
                "action": "set_cache_settings",
                "description": "Cache API responses",
                "expression": "(http.host eq \"api.khmerlyricsmastery.com\")",
                "action_parameters": {
                    "cache": True,
                    "edge_ttl": {"ttl": 300}  # 5 minutes
                }
            },
            {
                "action": "set_cache_settings",
                "description": "Cache static assets",
                "expression": "(http.request.uri.path contains \".css\") or (http.request.uri.path contains \".js\")",
                "action_parameters": {
                    "cache": True,
                    "edge_ttl": {"ttl": 2592000}  # 30 days
                }
            }
        ]
        
        for rule in rules:
            response = requests.post(
                f"{self.base_url}/rulesets/phases/http_request_cache_settings/entrypoint",
                headers=headers,
                json=rule
            )
            
            if response.status_code != 200:
                print(f"Failed to create rule: {response.text}")

# Usage
cdn = CDNCacheManager(
    api_token=os.getenv('CLOUDFLARE_API_TOKEN'),
    zone_id=os.getenv('CLOUDFLARE_ZONE_ID')
)

# Purge after deployment
cdn.purge_cache()
```

### **Step 2.3: Database Query Cache**

```python
# query_cache.py
from functools import wraps
import hashlib

class QueryCache:
    """Cache database queries."""
    
    def __init__(self, cache_manager: CacheManager):
        self.cache = cache_manager
    
    def cached_query(ttl: int = 300):
        """Decorator to cache SQL queries."""
        def decorator(func):
            @wraps(func)
            async def wrapper(*args, **kwargs):
                # Generate cache key from query
                query_key = f"{func.__name__}:{str(args)}:{str(sorted(kwargs.items()))}"
                cache_key = hashlib.md5(query_key.encode()).hexdigest()
                
                # Try cache
                cached = self.cache.get(f"query:{cache_key}")
                if cached:
                    return cached
                
                # Execute query
                result = await func(*args, **kwargs)
                
                # Cache result
                self.cache.set(f"query:{cache_key}", result, ttl)
                
                return result
            return wrapper
        return decorator

# Supabase query caching
class CachedSupabase:
    """Supabase client with caching."""
    
    def __init__(self, supabase_client, cache: CacheManager):
        self.client = supabase_client
        self.cache = cache
    
    async def get_song(self, song_id: str, use_cache: bool = True):
        """Get song with caching."""
        cache_key = f"song:{song_id}"
        
        if use_cache:
            cached = self.cache.get(cache_key)
            if cached:
                return cached
        
        result = await self.client.table('songs').select('*').eq('id', song_id).execute()
        
        if result.data and use_cache:
            self.cache.set(cache_key, result.data[0], ttl=86400)
        
        return result.data[0] if result.data else None
    
    async def update_song(self, song_id: str, data: dict):
        """Update song and invalidate cache."""
        result = await self.client.table('songs').update(data).eq('id', song_id).execute()
        
        # Invalidate cache
        self.cache.delete(f"song:{song_id}")
        self.cache.delete_pattern("songs:list:*")
        
        return result
```

---

## 📊 CACHE MONITORING

### **Metrics to Track**

```python
# cache_metrics.py
from datadog import statsd

class CacheMetrics:
    """Track cache performance metrics."""
    
    def __init__(self):
        self.hits = 0
        self.misses = 0
        self.errors = 0
    
    def record_hit(self, key: str):
        """Record cache hit."""
        self.hits += 1
        statsd.increment('cache.hit', tags=[f"key:{key}"])
    
    def record_miss(self, key: str):
        """Record cache miss."""
        self.misses += 1
        statsd.increment('cache.miss', tags=[f"key:{key}"])
    
    def record_error(self, key: str, error: str):
        """Record cache error."""
        self.errors += 1
        statsd.increment('cache.error', tags=[f"key:{key}", f"error:{error}"])
    
    def get_hit_rate(self) -> float:
        """Calculate cache hit rate."""
        total = self.hits + self.misses
        return self.hits / total if total > 0 else 0
    
    def report(self):
        """Report metrics to Datadog."""
        hit_rate = self.get_hit_rate()
        statsd.gauge('cache.hit_rate', hit_rate)
        statsd.gauge('cache.total_keys', cache.redis.dbsize())
        
        # Report to console
        print(f"Cache Hit Rate: {hit_rate:.2%}")
        print(f"Hits: {self.hits}, Misses: {self.misses}")
        print(f"Errors: {self.errors}")

# Initialize metrics
metrics = CacheMetrics()

# Update cache manager to use metrics
class MonitoredCacheManager(CacheManager):
    """Cache manager with metrics."""
    
    def get(self, key: str) -> Optional[Any]:
        result = super().get(key)
        if result is not None:
            metrics.record_hit(key)
        else:
            metrics.record_miss(key)
        return result
```

---

## 🎯 CACHE STRATEGIES BY USE CASE

### **Strategy Selection Guide**

| Use Case | Cache Layer | TTL | Invalidation |
|----------|------------|-----|--------------|
| User Sessions | Redis | 1 hour | On logout |
| Song Data | Redis + CDN | 24 hours | On update |
| Search Results | Redis | 5 minutes | On data change |
| Static Assets | CDN | 30 days | Filename versioning |
| API Responses | CDN + Redis | 1-5 min | Cache-Control headers |
| Computed Data | Redis | 1 hour | Manual/scheduled |
| Configuration | In-Memory | 10 min | On update |
| Database Schema | In-Memory | 1 hour | On migration |

### **Best Practices**

1. **Cache Invalidation**
   ```python
   # Always invalidate on writes
   @app.route('/api/songs/<song_id>', methods=['PUT'])
   async def update_song(song_id):
       result = await update_in_db(song_id, request.json)
       
       # Invalidate all related caches
       cache.delete(f"song:{song_id}")
       cache.delete_pattern("songs:list:*")
       cache.delete_pattern("search:*")
       
       # Purge CDN
       cdn.purge_cache([f"https://api.khmerlyricsmastery.com/songs/{song_id}"])
       
       return jsonify(result)
   ```

2. **Cache Warming**
   - Pre-load popular data on startup
   - Re-warm periodically
   - Warm after deployments

3. **Graceful Degradation**
   ```python
   async def get_song_with_fallback(song_id):
       try:
           # Try cache first
           song = cache.get(f"song:{song_id}")
           if song:
               return song
           
           # Try database
           song = await fetch_from_db(song_id)
           if song:
               cache.set(f"song:{song_id}", song)
               return song
           
       except Exception as e:
           logger.error(f"Error fetching song: {e}")
           # Return stale cache if available
           return cache.get(f"song:{song_id}:stale")
       
       return None
   ```

4. **Cache Key Design**
   ```python
   # Good: Include version for easy invalidation
   cache_key = f"v2:song:{song_id}:{user_locale}"
   
   # Bad: Will cause issues when schema changes
   cache_key = f"song:{song_id}"
   ```

---

## 🚀 PERFORMANCE TARGETS

### **Expected Improvements**

| Metric | Before | After | Improvement |
|--------|--------|-------|-------------|
| API p95 latency | 800ms | 80ms | **10x** |
| Database queries/sec | 10,000 | 1,000 | **10x** |
| Infrastructure cost | $1000/mo | $300/mo | **70%** |
| Cache hit rate | 0% | 90%+ | **New** |
| Peak capacity | 1000 req/s | 10,000 req/s | **10x** |

---

**Your application is now lightning fast. Users will notice. ⚡**
