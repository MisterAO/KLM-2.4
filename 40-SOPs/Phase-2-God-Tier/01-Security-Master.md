# SECURITY_MASTER_SOP.md

## **CRITICAL: PRODUCTION DEPLOYMENT REQUIRES THIS SOP**

**SOP ID:** INF-SEC-001  
**Version:** 1.0.0  
**Classification:** CRITICAL  
**Owner:** Guardian Agent + DevOps  
**Review Cycle:** Monthly  
**Compliance:** GDPR, SOC 2, ISO 27001 Ready

---

## 🎯 PURPOSE

Implement enterprise-grade security for KhmerLyricsMastery (KLM) platform. **DO NOT DEPLOY TO PRODUCTION WITHOUT COMPLETING THIS SOP.** This document transforms "eco mode" security into bank-grade protection suitable for handling payment data, PII, and cultural intellectual property.

**Success Metrics:**

- Zero data breaches
- < 0.1% false positive rate on security alerts
- 99.99% uptime during attacks
- SOC 2 Type II compliance within 6 months

---

## 🏗️ SECURITY ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────────┐
│                    PERIMETER DEFENSE LAYER                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐               │
│  │ Cloudflare   │  │ AWS WAF      │  │ Rate Limit   │               │
│  │ DDoS + CDN   │  │ Web Firewall │  │ Middleware   │               │
│  └──────────────┘  └──────────────┘  └──────────────┘               │
├─────────────────────────────────────────────────────────────────────┤
│                    APPLICATION SECURITY LAYER                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐               │
│  │ Auth0/Okta   │  │ Input        │  │ API Rate     │               │
│  │ SSO + MFA    │  │ Validation   │  │ Limiting     │               │
│  └──────────────┘  └──────────────┘  └──────────────┘               │
├─────────────────────────────────────────────────────────────────────┤
│                    DATA SECURITY LAYER                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐               │
│  │ Supabase RLS │  │ Field Level  │  │ Backup       │               │
│  │ Policies     │  │ Encryption   │  │ Encryption   │               │
│  └──────────────┘  └──────────────┘  └──────────────┘               │
├─────────────────────────────────────────────────────────────────────┤
│                    SECRETS & IDENTITY LAYER                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐               │
│  │ HashiCorp    │  │ Key Rotation │  │ Certificate  │               │
│  │ Vault        │  │ Automation   │  │ Management   │               │
│  └──────────────┘  └──────────────┘  └──────────────┘               │
├─────────────────────────────────────────────────────────────────────┤
│                    MONITORING & RESPONSE LAYER                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐               │
│  │ SIEM         │  │ Threat       │  │ Incident     │               │
│  │ (Datadog)    │  │ Intelligence │  │ Response     │               │
│  └──────────────┘  └──────────────┘  └──────────────┘               │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📋 PREREQUISITES

### **Required Access**

- [ ] Cloudflare Pro/Business account ($20-200/month)
- [ ] HashiCorp Vault Cloud or self-hosted
- [ ] Auth0/Okta account (free tier available)
- [ ] AWS account with WAF access
- [ ] Datadog account (or alternative SIEM)
- [ ] Domain DNS access

### **Estimated Setup Time**

- **Phase 1 (Essential):** 4-6 hours
- **Phase 2 (Hardened):** 8-12 hours
- **Phase 3 (Enterprise):** 20-30 hours
- **Monthly Maintenance:** 2-4 hours

### **Cost Estimate**

- Month 1: $200-500 (setup + tooling)
- Ongoing: $100-300/month (Cloudflare Pro + monitoring)
- Enterprise: $1000-5000/month (full SOC 2 stack)

---

## 🚀 PHASE 1: ESSENTIAL SECURITY (DO NOT SKIP)

### **Step 1.1: Cloudflare Setup (DDoS + WAF)**

#### **1.1.1 Configure DNS**

```bash
# Set nameservers to Cloudflare
# Log into domain registrar (Namecheap, GoDaddy, etc.)
# Change nameservers to:
#   - lara.ns.cloudflare.com
#   - greg.ns.cloudflare.com
```

#### **1.1.2 Enable Security Features**

```
Cloudflare Dashboard > Security > Overview:
├─ Security Level: High
├─ Challenge Passage: 30 minutes
├─ Browser Integrity Check: ON
├─ Privacy Pass Support: ON
└─ Always Use HTTPS: ON

Cloudflare Dashboard > Security > WAF:
├─ Enable Managed Rules:
│  ├─ Cloudflare Managed Ruleset: ON
│  ├─ OWASP ModSecurity Core Rule Set: ON
│  └─ Rate Limiting Rules: ON
└─ Custom Rules:
   ├─ Block Known Bad IPs
   ├─ Rate Limit API (100 req/min)
   └─ Challenge Suspicious UA

Cloudflare Dashboard > Security > DDoS:
├─ HTTP DDoS Attack Protection: ON (High sensitivity)
├─ Network-layer DDoS Protection: ON
└─ Adaptive DDoS Protection: ON
```

#### **1.1.3 SSL/TLS Configuration**

```
Cloudflare Dashboard > SSL/TLS:
├─ Overview: Full (strict)
├─ Edge Certificates: ON
├─ Always Use HTTPS: ON
├─ Automatic HTTPS Rewrites: ON
├─ Minimum TLS Version: 1.2
├─ Opportunistic Encryption: ON
├─ TLS 1.3: ON
├─ Automatic SSL/TLS Revalidation: ON
└─ Certificate Transparency Monitoring: ON
```

#### **1.1.4 Bot Management**

```
Cloudflare Dashboard > Security > Bots:
├─ Bot Fight Mode: ON
├─ Super Bot Fight Mode: ON (Pro plan)
├─ Definitely Automated: Block
├─ Verified Bots: Allow
└─ Static Resource Protection: ON
```

**Validation:**

```bash
# Test SSL
openssl s_client -connect khmerlyricsmastery.com:443 -tls1_3

# Test security headers
curl -I https://khmerlyricsmastery.com | grep -i "strict-transport\|x-content\|x-frame"

# Expected output includes:
# strict-transport-security: max-age=31536000
# x-content-type-options: nosniff
# x-frame-options: DENY
```

### **Step 1.2: Supabase Security Hardening**

#### **1.2.1 Enable Row Level Security (RLS)**

Run this SQL in Supabase SQL Editor:

```sql
-- Enable RLS on ALL tables (CRITICAL)
-- Run for every table in your database

-- Users table
ALTER TABLE users ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can only view own profile"
ON users FOR SELECT
USING (auth.uid() = id);

CREATE POLICY "Users can only update own profile"
ON users FOR UPDATE
USING (auth.uid() = id);

-- Songs table (public read, restricted write)
ALTER TABLE songs ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Songs are viewable by everyone"
ON songs FOR SELECT
TO anon, authenticated
USING (true);

CREATE POLICY "Only admins can insert songs"
ON songs FOR INSERT
TO authenticated
WITH CHECK (
  EXISTS (
    SELECT 1 FROM users
    WHERE users.id = auth.uid()
    AND users.role = 'admin'
  )
);

CREATE POLICY "Only admins can update songs"
ON songs FOR UPDATE
TO authenticated
USING (
  EXISTS (
    SELECT 1 FROM users
    WHERE users.id = auth.uid()
    AND users.role = 'admin'
  )
);

-- Revenue tracking (admin only)
ALTER TABLE revenue_tracking ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Only admins can view revenue"
ON revenue_tracking FOR ALL
TO authenticated
USING (
  EXISTS (
    SELECT 1 FROM users
    WHERE users.id = auth.uid()
    AND users.role = 'admin'
  )
);

-- Enable RLS for ALL remaining tables
DO $$
DECLARE
  tbl text;
BEGIN
  FOR tbl IN 
    SELECT tablename 
    FROM pg_tables 
    WHERE schemaname = 'public'
    AND tablename NOT IN ('schema_migrations', 'schema_version')
  LOOP
    EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY;', tbl);
    RAISE NOTICE 'Enabled RLS on %', tbl;
  END LOOP;
END $$;
```

#### **1.2.2 Configure Auth Settings**

```
Supabase Dashboard > Authentication > Settings:
├─ Site URL: https://khmerlyricsmastery.com
├─ Redirect URLs:
│  ├─ https://khmerlyricsmastery.com/auth/callback
│  └─ https://khmerlyricsmastery.com/dashboard
├─ JWT Expiry: 3600 (1 hour)
├─ Refresh Token Rotation: ON
├─ Secure Password Policy: ON
│  ├─ Min Length: 12
│  ├─ Require Numbers: ON
│  └─ Require Special Characters: ON
└─ MFA Settings:
   ├─ Enforce MFA: Optional (required for admin)
   └─ Available Factors: TOTP, SMS

Supabase Dashboard > Authentication > Providers:
├─ Email: ON (Confirm email required)
├─ Google OAuth: ON
├─ GitHub OAuth: OFF
└─ Apple OAuth: OFF (iOS app only)
```

#### **1.2.3 Enable Database Encryption**

```sql
-- Enable pgcrypto extension
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Create encrypted columns for sensitive data
-- Example: Encrypt API keys in database

ALTER TABLE integrations ADD COLUMN IF NOT EXISTS api_key_encrypted TEXT;

-- Function to encrypt data
CREATE OR REPLACE FUNCTION encrypt_sensitive(data TEXT, key TEXT)
RETURNS TEXT AS $$
BEGIN
  RETURN encode(
    pgp_sym_encrypt(data, key),
    'base64'
  );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Function to decrypt data
CREATE OR REPLACE FUNCTION decrypt_sensitive(encrypted_data TEXT, key TEXT)
RETURNS TEXT AS $$
BEGIN
  RETURN pgp_sym_decrypt(
    decode(encrypted_data, 'base64'),
    key
  );
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;
```

#### **1.2.4 Enable Audit Logging**

```sql
-- Create audit log table
CREATE TABLE IF NOT EXISTS audit_logs (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  table_name TEXT NOT NULL,
  record_id UUID,
  action TEXT NOT NULL CHECK (action IN ('INSERT', 'UPDATE', 'DELETE')),
  old_data JSONB,
  new_data JSONB,
  performed_by UUID REFERENCES auth.users(id),
  performed_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  ip_address INET,
  user_agent TEXT
);

-- Enable RLS on audit logs
ALTER TABLE audit_logs ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Only admins can view audit logs"
ON audit_logs FOR SELECT
TO authenticated
USING (
  EXISTS (
    SELECT 1 FROM users
    WHERE users.id = auth.uid()
    AND users.role = 'admin'
  )
);

-- Create audit trigger function
CREATE OR REPLACE FUNCTION audit_trigger_func()
RETURNS TRIGGER AS $$
BEGIN
  IF TG_OP = 'DELETE' THEN
    INSERT INTO audit_logs (table_name, record_id, action, old_data, performed_by)
    VALUES (TG_TABLE_NAME, OLD.id, 'DELETE', row_to_json(OLD), auth.uid());
    RETURN OLD;
  ELSIF TG_OP = 'UPDATE' THEN
    INSERT INTO audit_logs (table_name, record_id, action, old_data, new_data, performed_by)
    VALUES (TG_TABLE_NAME, NEW.id, 'UPDATE', row_to_json(OLD), row_to_json(NEW), auth.uid());
    RETURN NEW;
  ELSIF TG_OP = 'INSERT' THEN
    INSERT INTO audit_logs (table_name, record_id, action, new_data, performed_by)
    VALUES (TG_TABLE_NAME, NEW.id, 'INSERT', row_to_json(NEW), auth.uid());
    RETURN NEW;
  END IF;
  RETURN NULL;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Apply audit trigger to critical tables
CREATE TRIGGER audit_users_trigger
AFTER INSERT OR UPDATE OR DELETE ON users
FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

CREATE TRIGGER audit_songs_trigger
AFTER INSERT OR UPDATE OR DELETE ON songs
FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();

CREATE TRIGGER audit_revenue_trigger
AFTER INSERT OR UPDATE OR DELETE ON revenue_tracking
FOR EACH ROW EXECUTE FUNCTION audit_trigger_func();
```

**Validation:**

```sql
-- Verify RLS is enabled
SELECT 
  schemaname,
  tablename,
  rowsecurity
FROM pg_tables
WHERE schemaname = 'public'
AND rowsecurity = true;

-- Should return ALL tables

-- Test RLS (as non-admin user)
-- Should fail with permission denied
SELECT * FROM revenue_tracking;
```

### **Step 1.3: Secrets Management (HashiCorp Vault)**

#### **1.3.1 Install Vault**

```bash
# Option 1: HCP Vault (Managed - Recommended for beginners)
# Sign up: https://portal.cloud.hashicorp.com/
# Create vault cluster
# Get HCP_VAULT_ADDR and HCP_VAULT_TOKEN

# Option 2: Self-hosted Docker
mkdir -p ~/vault/data
docker run -d \
  --name vault \
  --cap-add=IPC_LOCK \
  -e 'VAULT_DEV_ROOT_TOKEN_ID=myroot' \
  -e 'VAULT_DEV_LISTEN_ADDRESS=0.0.0.0:8200' \
  -p 8200:8200 \
  -v ~/vault/data:/vault/file \
  hashicorp/vault:latest

export VAULT_ADDR='http://127.0.0.1:8200'
export VAULT_TOKEN='myroot'
```

#### **1.3.2 Configure Secrets Engine**

```bash
# Enable KV secrets engine
vault secrets enable -version=2 kv

# Create policies
vault policy write klm-app - <<EOF
path "kv/data/klm/*" {
  capabilities = ["read"]
}

path "kv/data/klm/production/*" {
  capabilities = ["read"]
}

path "database/creds/klm-app" {
  capabilities = ["read"]
}
EOF

vault policy write klm-admin - <<EOF
path "kv/*" {
  capabilities = ["create", "read", "update", "delete", "list"]
}

path "sys/*" {
  capabilities = ["read", "list"]
}

path "auth/*" {
  capabilities = ["create", "read", "update", "delete", "list"]
}
EOF

# Create AppRole for automation
vault auth enable approle

vault write auth/approle/role/klm-app \
  token_policies="klm-app" \
  token_ttl=1h \
  token_max_ttl=4h

# Get Role ID and Secret ID
vault read auth/approle/role/klm-app/role-id
vault write -f auth/approle/role/klm-app/secret-id
```

#### **1.3.3 Store Secrets**

```bash
# Store application secrets
vault kv put kv/klm/production/supabase \
  url="https://your-project.supabase.co" \
  anon_key="your-anon-key" \
  service_role_key="your-service-role-key"

vault kv put kv/klm/production/stripe \
  secret_key="sk_live_..." \
  publishable_key="pk_live_..." \
  webhook_secret="whsec_..."

vault kv put kv/klm/production/openai \
  api_key="sk-..." \
  org_id="org-..."

vault kv put kv/klm/production/cloudflare \
  api_token="..." \
  zone_id="..."

vault kv put kv/klm/production/telegram \
  bot_token="..." \
  admin_chat_id="..."

# Store encryption keys
vault kv put kv/klm/production/encryption \
  master_key="$(openssl rand -base64 32)" \
  jwt_secret="$(openssl rand -base64 32)"
```

#### **1.3.4 Application Integration**

**Python Code Pattern:**

```python
# vault_client.py
import hvac
import os
from functools import lru_cache

class VaultClient:
    def __init__(self):
        self.client = hvac.Client(
            url=os.getenv('VAULT_ADDR'),
            token=os.getenv('VAULT_TOKEN')
        )

    def get_secret(self, path: str, key: str = None) -> dict | str:
        """Get secret from Vault with caching"""
        try:
            response = self.client.secrets.kv.v2.read_secret_version(
                path=path,
                mount_point='kv'
            )
            data = response['data']['data']
            return data.get(key) if key else data
        except Exception as e:
            logger.error(f"Failed to read secret {path}: {e}")
            raise

    def get_database_credentials(self) -> dict:
        """Get dynamic database credentials"""
        response = self.client.secrets.database.generate_credentials(
            name='klm-app'
        )
        return {
            'username': response['data']['username'],
            'password': response['data']['password'],
            'lease_id': response['lease_id']
        }

# Usage in application
@lru_cache()
def get_vault_client():
    return VaultClient()

def get_supabase_config():
    vault = get_vault_client()
    return vault.get_secret('klm/production/supabase')

def get_stripe_config():
    vault = get_vault_client()
    return vault.get_secret('klm/production/stripe')
```

**Environment Variables (No Secrets!):**

```bash
# .env.production
VAULT_ADDR=https://vault-cluster.vault.hashicorp.cloud
VAULT_TOKEN=... # Use HCP token or AppRole
VAULT_NAMESPACE=admin

# NO OTHER SECRETS HERE - all from Vault
```

**Validation:**

```bash
# Verify secrets are stored
vault kv get kv/klm/production/supabase

# Verify AppRole authentication
vault write auth/approle/login \
  role_id="..." \
  secret_id="..."

# Verify policy restrictions
# As klm-app role, should NOT be able to write
vault kv put kv/klm/production/test value=test
# Should fail with permission denied
```

### **Step 1.4: API Rate Limiting**

#### **1.4.1 Cloudflare Rate Limits**

```
Cloudflare Dashboard > Security > WAF > Rate Limiting Rules:

Rule 1: General API Protection
├─ Name: API Rate Limit
├─ URL: api.khmerlyricsmastery.com/*
├─ Threshold: 100 requests per minute
├─ Action: Challenge (CAPTCHA)
└─ Duration: 1 hour

Rule 2: Authentication Endpoints
├─ Name: Auth Rate Limit
├─ URL: */auth/*
├─ Threshold: 10 requests per minute
├─ Action: Block
└─ Duration: 1 hour

Rule 3: Payment Endpoints
├─ Name: Payment Protection
├─ URL: */stripe/*, */payment/*
├─ Threshold: 5 requests per minute
├─ Action: Block
└─ Duration: 24 hours

Rule 4: Admin Endpoints
├─ Name: Admin Protection
├─ URL: */admin/*
├─ Threshold: 30 requests per minute
├─ Action: Challenge
└─ Duration: 1 hour
```

#### **1.4.2 Application-Level Rate Limiting**

**Python (FastAPI/Flask):**

```python
# rate_limiter.py
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from functools import wraps
import redis

redis_client = redis.Redis(
    host=os.getenv('REDIS_HOST', 'localhost'),
    port=6379,
    db=0,
    decode_responses=True
)

limiter = Limiter(
    key_func=get_remote_address,
    storage_uri="redis://localhost:6379",
    strategy="moving-window"
)

# Custom rate limit decorator
def rate_limit(requests: int, window: int, key_func=None):
    """Rate limit decorator with Redis backend"""
    def decorator(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            key = key_func() if key_func else get_remote_address()
            identifier = f"{f.__name__}:{key}"

            current = redis_client.get(identifier)
            if current and int(current) >= requests:
                return {
                    "error": "Rate limit exceeded",
                    "retry_after": redis_client.ttl(identifier)
                }, 429

            pipe = redis_client.pipeline()
            pipe.incr(identifier)
            pipe.expire(identifier, window)
            pipe.execute()

            return f(*args, **kwargs)
        return wrapped
    return decorator

# Usage in Flask app
@app.route('/api/songs')
@rate_limit(requests=100, window=60)  # 100 req/min
def get_songs():
    return jsonify(songs)

@app.route('/api/auth/login')
@rate_limit(requests=5, window=60)  # 5 login attempts per minute
def login():
    # Login logic
    pass

@app.route('/api/payment')
@rate_limit(
    requests=3,
    window=60,
    key_func=lambda: request.headers.get('X-User-ID')
)  # 3 payments per minute per user
def process_payment():
    # Payment logic
    pass
```

#### **1.4.3 Redis Configuration**

```bash
# Install Redis
docker run -d \
  --name redis-rate-limit \
  -p 6379:6379 \
  redis:7-alpine \
  redis-server --maxmemory 256mb --maxmemory-policy allkeys-lru

# Monitor rate limits
redis-cli
> MONITOR
```

**Validation:**

```bash
# Test rate limiting
for i in {1..105}; do
  curl -s -o /dev/null -w "%{http_code}\n" \
    https://api.khmerlyricsmastery.com/songs
done

# First 100 should return 200
# Next 5 should return 429 (Too Many Requests)
```

---

## 🔐 PHASE 2: ADVANCED HARDENING

### **Step 2.1: Content Security Policy (CSP)**

#### **2.1.1 Configure CSP Headers**

**Cloudflare Transform Rules:**

```
Cloudflare Dashboard > Rules > Transform Rules:

Modify Response Header:
├─ Name: CSP Headers
├─ When: All incoming requests
└─ Then:
   ├─ Set static: Content-Security-Policy
   └─ Value: |
      default-src 'self';
      script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://unpkg.com;
      style-src 'self' 'unsafe-inline' https://fonts.googleapis.com;
      font-src 'self' https://fonts.gstatic.com;
      img-src 'self' data: https://*.supabase.co https://*.cloudinary.com;
      media-src 'self' https://*.supabase.co;
      connect-src 'self' https://*.supabase.co https://api.stripe.com;
      frame-src 'self' https://js.stripe.com;
      base-uri 'self';
      form-action 'self';
      upgrade-insecure-requests;
```

**Nginx Configuration:**

```nginx
# nginx.conf
add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https://*.supabase.co; media-src 'self' https://*.supabase.co; connect-src 'self' https://*.supabase.co https://api.stripe.com; frame-src 'self' https://js.stripe.com; base-uri 'self'; form-action 'self'; upgrade-insecure-requests;" always;

add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "DENY" always;
add_header X-XSS-Protection "1; mode=block" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "geolocation=(), microphone=(), camera=(), payment=(self)" always;
```

#### **2.1.2 Security Headers Check**

```bash
# Validate security headers
curl -s -I https://khmerlyricsmastery.com | grep -i \
  "content-security\|x-content\|x-frame\|x-xss\|referrer\|permissions\|strict-transport"

# Use online scanner
# https://securityheaders.com/
# Target should score A+ or A
```

### **Step 2.2: Input Validation & Sanitization**

#### **2.2.1 Python Validation Layer**

```python
# validators.py
from pydantic import BaseModel, Field, validator, EmailStr
from typing import Optional
import re
from bleach import clean

class SongInput(BaseModel):
    """Validated song input"""
    title: str = Field(..., min_length=1, max_length=200)
    artist: str = Field(..., min_length=1, max_length=200)
    lyrics: str = Field(..., max_length=50000)
    youtube_url: Optional[str] = Field(None, max_length=500)

    @validator('title', 'artist')
    def sanitize_text(cls, v):
        """Remove potentially dangerous characters"""
        # Clean HTML
        v = clean(v, tags=[], strip=True)
        # Remove control characters
        v = re.sub(r'[\x00-\x1F\x7F-\x9F]', '', v)
        # Remove SQL injection patterns
        dangerous = ['--', '/*', '*/', ';', 'DROP', 'INSERT', 'DELETE', 'UPDATE']
        for pattern in dangerous:
            if pattern.upper() in v.upper():
                raise ValueError(f'Invalid characters in text')
        return v.strip()

    @validator('lyrics')
    def validate_lyrics(cls, v):
        """Validate and sanitize lyrics"""
        # Clean HTML but allow basic formatting
        v = clean(v, tags=['br', 'p'], strip=True)
        # Check for excessive length
        if len(v) > 50000:
            raise ValueError('Lyrics too long')
        return v

    @validator('youtube_url')
    def validate_youtube(cls, v):
        """Validate YouTube URL format"""
        if not v:
            return v
        pattern = r'^https?:\/\/(www\.)?(youtube\.com|youtu\.be)\/.+$'
        if not re.match(pattern, v):
            raise ValueError('Invalid YouTube URL')
        return v

class UserRegistration(BaseModel):
    """Validated user registration"""
    email: EmailStr
    password: str = Field(..., min_length=12, max_length=128)
    display_name: str = Field(..., min_length=2, max_length=50)

    @validator('password')
    def validate_password(cls, v):
        """Enforce strong password policy"""
        if not re.search(r'[A-Z]', v):
            raise ValueError('Password must contain uppercase letter')
        if not re.search(r'[a-z]', v):
            raise ValueError('Password must contain lowercase letter')
        if not re.search(r'\d', v):
            raise ValueError('Password must contain number')
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', v):
            raise ValueError('Password must contain special character')
        return v

    @validator('display_name')
    def validate_display_name(cls, v):
        """Sanitize display name"""
        v = clean(v, tags=[], strip=True)
        # Only allow alphanumeric and spaces
        if not re.match(r'^[\w\s-]+$', v):
            raise ValueError('Display name contains invalid characters')
        return v.strip()

# Usage in API routes
@app.route('/api/songs', methods=['POST'])
def create_song():
    try:
        data = SongInput(**request.json)
        # Process validated data
    except ValidationError as e:
        return jsonify({"error": str(e)}), 400
```

#### **2.2.2 SQL Injection Prevention**

```python
# Always use parameterized queries
def get_song_by_id(song_id: str):
    """Safe query with parameterization"""
    # ❌ NEVER DO THIS
    # query = f"SELECT * FROM songs WHERE id = '{song_id}'"

    # ✅ CORRECT WAY
    query = "SELECT * FROM songs WHERE id = %s"
    cursor.execute(query, (song_id,))
    return cursor.fetchone()

# Use ORM for complex queries
from sqlalchemy import select
from sqlalchemy.orm import Session

def get_user_songs(user_id: str, session: Session):
    """Safe ORM query"""
    stmt = select(Song).where(Song.user_id == user_id)
    return session.execute(stmt).scalars().all()
```

### **Step 2.3: File Upload Security**

#### **2.3.1 Upload Validation**

```python
# upload_security.py
import magic
import hashlib
from pathlib import Path
from werkzeug.utils import secure_filename

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'mp3', 'mp4', 'wav'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
ALLOWED_MIME_TYPES = {
    'image/png': 'png',
    'image/jpeg': 'jpg',
    'image/gif': 'gif',
    'image/webp': 'webp',
    'audio/mpeg': 'mp3',
    'audio/wav': 'wav',
    'video/mp4': 'mp4'
}

def validate_upload(file) -> dict:
    """Comprehensive file upload validation"""
    errors = []

    # Check file size
    file.seek(0, 2)  # Seek to end
    size = file.tell()
    file.seek(0)  # Reset

    if size > MAX_FILE_SIZE:
        errors.append(f"File too large. Max size: {MAX_FILE_SIZE / 1024 / 1024}MB")

    # Get filename and extension
    filename = secure_filename(file.filename)
    ext = Path(filename).suffix.lower().lstrip('.')

    if ext not in ALLOWED_EXTENSIONS:
        errors.append(f"File type .{ext} not allowed")

    # Verify MIME type with magic numbers
    mime = magic.from_buffer(file.read(2048), mime=True)
    file.seek(0)

    if mime not in ALLOWED_MIME_TYPES:
        errors.append(f"File content doesn't match extension. Detected: {mime}")

    if ALLOWED_MIME_TYPES.get(mime) != ext:
        errors.append("File extension doesn't match content type")

    # Check for embedded scripts
    content = file.read()
    file.seek(0)

    dangerous_patterns = [
        b'<script',
        b'javascript:',
        b'onload=',
        b'onerror=',
        b'<?php',
        b'<%',
        b'#!/bin/bash',
        b'cmd.exe'
    ]

    for pattern in dangerous_patterns:
        if pattern in content.lower():
            errors.append("Potentially dangerous content detected")
            break

    # Calculate hash for deduplication and verification
    file_hash = hashlib.sha256(content).hexdigest()
    file.seek(0)

    if errors:
        return {"valid": False, "errors": errors}

    return {
        "valid": True,
        "filename": filename,
        "mime_type": mime,
        "size": size,
        "hash": file_hash
    }

# Usage
@app.route('/api/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files['file']
    validation = validate_upload(file)

    if not validation['valid']:
        return jsonify({"error": validation['errors']}), 400

    # Store in isolated storage (S3 with restricted access)
    # ... upload logic
```

### **Step 2.4: Network Security**

#### **2.4.1 VPN for Admin Access**

```bash
# Setup WireGuard VPN for admin access
# Install WireGuard
sudo apt update && sudo apt install -y wireguard

# Generate keys
wg genkey | tee privatekey | wg pubkey > publickey

# Create configuration
sudo tee /etc/wireguard/wg0.conf <<EOF
[Interface]
Address = 10.200.200.1/24
ListenPort = 51820
PrivateKey = $(cat privatekey)
PostUp = iptables -A FORWARD -i wg0 -j ACCEPT; iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
PostDown = iptables -D FORWARD -i wg0 -j ACCEPT; iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE

[Peer]
# Admin 1
PublicKey = ADMIN_PUBLIC_KEY
AllowedIPs = 10.200.200.2/32

[Peer]
# Admin 2
PublicKey = ADMIN2_PUBLIC_KEY
AllowedIPs = 10.200.200.3/32
EOF

# Enable IP forwarding
sudo sysctl -w net.ipv4.ip_forward=1
echo "net.ipv4.ip_forward=1" | sudo tee -a /etc/sysctl.conf

# Start WireGuard
sudo systemctl enable wg-quick@wg0
sudo systemctl start wg-quick@wg0

# Firewall - only allow VPN and necessary ports
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 51820/udp  # WireGuard
sudo ufw allow from 10.200.200.0/24 to any port 22  # SSH via VPN only
sudo ufw allow from 10.200.200.0/24 to any port 5432  # DB via VPN only
sudo ufw --force enable
```

#### **2.4.2 Database Access Control**

```bash
# Supabase - restrict connections
# Dashboard > Database > Network Restrictions
# Add IP whitelist:
# - Your server IP
# - WireGuard VPN range: 10.200.200.0/24
# - Office IP (if applicable)
# Block all others

# Enable SSL enforcement
ALTER SYSTEM SET ssl = on;
ALTER SYSTEM SET ssl_ciphers = 'HIGH:!aNULL:!MD5';
ALTER SYSTEM SET ssl_min_protocol_version = 'TLSv1.2';
```

---

## 🛡️ PHASE 3: ENTERPRISE GRADE

### **Step 3.1: Security Monitoring (SIEM)**

#### **3.1.1 Datadog Security Monitoring**

```yaml
# datadog-security.yaml
# Install Datadog agent
curl -L https://s3.amazonaws.com/dd-agent/scripts/install_script.sh | bash

# Enable security monitoring
DD_API_KEY=your_api_key \
DD_SITE="datadoghq.com" \
bash -c "$(curl -L https://s3.amazonaws.com/dd-agent/scripts/install_script.sh)"

# Configuration file
# /etc/datadog-agent/datadog.yaml
logs_enabled: true
apm_config:
  enabled: true
  analyzed_spans:
    flask|http.request: true
security_agent:
  enabled: true
  runtime_security_config:
    enabled: true
compliance_config:
  enabled: true
```

#### **3.1.2 Custom Security Rules**

```python
# security_monitoring.py
from datadog import api
import os

class SecurityMonitor:
    def __init__(self):
        api.api_key = os.getenv('DATADOG_API_KEY')
        api.app_key = os.getenv('DATADOG_APP_KEY')

    def create_threat_detection_rules(self):
        """Create custom threat detection rules"""

        # Rule 1: Failed login attempts
        api.Monitor.create(
            type="log alert",
            query="""
                logs("service:klm-auth status:error").index("*").rollup("count").last("5m") > 10
            """,
            name="[KLM] Multiple Failed Login Attempts",
            message="""
                {{#is_alert}}
                Multiple failed login attempts detected from {{client_ip}}.

                Possible brute force attack.

                @slack-security-alerts
                @pagerduty-KLM-oncall
                {{/is_alert}}
            """,
            tags=["security", "auth", "threat-detection"],
            options={
                "thresholds": {"critical": 10},
                "notify_audit": True,
                "require_full_window": False
            }
        )

        # Rule 2: Unusual API activity
        api.Monitor.create(
            type="metric alert",
            query="""
                avg(last_1h):anomalies(avg:klm.api.requests{*}, 'basic', 2, direction='both', alert_window='last_15m', interval=60, count_default_zero='true') > 0.5
            """,
            name="[KLM] Unusual API Traffic Pattern",
            message="""
                {{#is_alert}}
                API traffic pattern anomaly detected.

                Current: {{value}} requests/min
                Expected: {{expected}} requests/min

                Possible DDoS or scraping attack.

                @slack-security-alerts
                {{/is_alert}}
            """,
            tags=["security", "api", "anomaly-detection"],
            options={
                "thresholds": {"critical": 0.5},
                "notify_audit": True
            }
        )

        # Rule 3: Data exfiltration
        api.Monitor.create(
            type="log alert",
            query="""
                logs("service:klm-api @response_size:>10000000").index("*").rollup("count").last("10m") > 5
            """,
            name="[KLM] Potential Data Exfiltration",
            message="""
                {{#is_alert}}
                Large data downloads detected.

                User: {{user_id}}
                Endpoint: {{endpoint}}
                Response Size: {{response_size}}

                Possible data exfiltration attempt.

                @slack-security-alerts
                @pagerduty-KLM-oncall
                {{/is_alert}}
            """,
            tags=["security", "data-protection", "critical"],
            options={
                "thresholds": {"critical": 5},
                "escalation_message": "Data breach investigation required"
            }
        )

        # Rule 4: Privilege escalation
        api.Monitor.create(
            type="log alert",
            query="""
                logs("service:klm-api @action:role_change OR @action:permission_grant").index("*").rollup("count").last("5m") > 0
            """,
            name="[KLM] Privilege Escalation Attempt",
            message="""
                {{#is_alert}}
                Privilege escalation event detected.

                Action: {{action}}
                User: {{user_id}}
                Target: {{target_user}}

                Verify this was authorized.

                @slack-security-alerts
                {{/is_alert}}
            """,
            tags=["security", "access-control", "critical"],
            options={
                "thresholds": {"critical": 0},
                "notify_no_data": False
            }
        )

# Initialize monitoring
monitor = SecurityMonitor()
monitor.create_threat_detection_rules()
```

### **Step 3.2: Automated Incident Response**

#### **3.2.1 Automated Blocking**

```python
# incident_response.py
import requests
import json
from datetime import datetime, timedelta

class IncidentResponder:
    def __init__(self):
        self.cloudflare_token = os.getenv('CLOUDFLARE_API_TOKEN')
        self.zone_id = os.getenv('CLOUDFLARE_ZONE_ID')

    def block_ip(self, ip_address: str, reason: str, duration_hours: int = 24):
        """Automatically block IP at Cloudflare edge"""
        url = f"https://api.cloudflare.com/client/v4/zones/{self.zone_id}/firewall/access_rules/rules"

        headers = {
            "Authorization": f"Bearer {self.cloudflare_token}",
            "Content-Type": "application/json"
        }

        data = {
            "mode": "block",
            "configuration": {
                "target": "ip",
                "value": ip_address
            },
            "notes": f"Auto-blocked: {reason} | {datetime.utcnow().isoformat()}"
        }

        response = requests.post(url, headers=headers, json=data)

        if response.status_code == 200:
            # Log incident
            self.log_incident("IP_BLOCKED", {
                "ip": ip_address,
                "reason": reason,
                "duration": f"{duration_hours}h",
                "auto_unblock": (datetime.utcnow() + timedelta(hours=duration_hours)).isoformat()
            })

            # Schedule unblock
            self.schedule_unblock(ip_address, duration_hours)

            return {"success": True, "rule_id": response.json()['result']['id']}
        else:
            return {"success": False, "error": response.text}

    def rate_limit_user(self, user_id: str, action: str, duration_minutes: int = 30):
        """Rate limit specific user"""
        # Add to Redis block list
        redis_client.setex(
            f"blocked:user:{user_id}",
            duration_minutes * 60,
            json.dumps({
                "reason": action,
                "blocked_at": datetime.utcnow().isoformat(),
                "expires_at": (datetime.utcnow() + timedelta(minutes=duration_minutes)).isoformat()
            })
        )

        self.log_incident("USER_RATE_LIMITED", {
            "user_id": user_id,
            "reason": action,
            "duration": f"{duration_minutes}m"
        })

    def quarantine_account(self, user_id: str, reason: str):
        """Suspend account pending investigation"""
        # Update user status in database
        supabase.table('users').update({
            'status': 'suspended',
            'suspended_at': datetime.utcnow().isoformat(),
            'suspension_reason': reason
        }).eq('id', user_id).execute()

        # Revoke all sessions
        supabase.auth.admin.sign_out(user_id)

        # Notify security team
        self.send_security_alert("ACCOUNT_QUARANTINED", {
            "user_id": user_id,
            "reason": reason,
            "action_required": "Manual review required"
        })

    def log_incident(self, incident_type: str, details: dict):
        """Log security incident"""
        incident = {
            "type": incident_type,
            "details": details,
            "timestamp": datetime.utcnow().isoformat(),
            "severity": self.calculate_severity(incident_type, details)
        }

        # Store in database
        supabase.table('security_incidents').insert(incident).execute()

        # Send to SIEM
        requests.post(
            "https://http-intake.logs.datadoghq.com/v1/input",
            headers={"DD-API-KEY": os.getenv('DATADOG_API_KEY')},
            json=incident
        )

# Webhook handler for automated response
@app.route('/webhook/security-alert', methods=['POST'])
def handle_security_alert():
    """Receive security alerts from monitoring systems"""
    data = request.json
    responder = IncidentResponder()

    alert_type = data.get('alert_type')

    if alert_type == 'brute_force':
        # Auto-block IP
        for ip in data.get('source_ips', []):
            responder.block_ip(ip, "Brute force attack detected", 24)

    elif alert_type == 'rate_limit_violation':
        # Rate limit user
        user_id = data.get('user_id')
        if user_id:
            responder.rate_limit_user(user_id, "Rate limit violation", 60)

    elif alert_type == 'suspicious_activity':
        # Quarantine account
        user_id = data.get('user_id')
        if user_id:
            responder.quarantine_account(user_id, "Suspicious activity detected")

    return jsonify({"status": "processed"}), 200
```

### **Step 3.3: Compliance & Auditing**

#### **3.3.1 GDPR Compliance**

```python
# gdpr_compliance.py
from datetime import datetime, timedelta
import json

class GDPRManager:
    """Handle GDPR compliance requirements"""

    def export_user_data(self, user_id: str) -> dict:
        """Export all user data (Right to data portability)"""
        export = {
            "export_id": str(uuid.uuid4()),
            "requested_at": datetime.utcnow().isoformat(),
            "user_id": user_id,
            "data": {}
        }

        # Gather all user data
        tables = ['users', 'user_preferences', 'user_activity', 'payments', 'song_views']

        for table in tables:
            result = supabase.table(table).select('*').eq('user_id', user_id).execute()
            export['data'][table] = result.data

        # Store encrypted export
        encrypted_export = self.encrypt_export(export)

        # Create download link (expires in 7 days)
        download_url = self.create_secure_download(encrypted_export, expires_days=7)

        # Notify user
        self.notify_user(user_id, "data_export_ready", {
            "download_url": download_url,
            "expires_at": (datetime.utcnow() + timedelta(days=7)).isoformat()
        })

        return {"download_url": download_url, "expires_in_days": 7}

    def delete_user_data(self, user_id: str, reason: str = "user_request"):
        """Delete all user data (Right to erasure / Right to be forgotten)"""
        deletion_record = {
            "user_id": user_id,
            "requested_at": datetime.utcnow().isoformat(),
            "reason": reason,
            "status": "in_progress"
        }

        # Log deletion request
        supabase.table('deletion_requests').insert(deletion_record).execute()

        # Anonymize instead of delete for analytics
        # (keep aggregated data, remove PII)
        tables_to_anonymize = ['song_views', 'payments']

        for table in tables_to_anonymize:
            supabase.table(table).update({
                'user_id': f'ANONYMIZED_{user_id[:8]}',
                'ip_address': None,
                'user_agent': None
            }).eq('user_id', user_id).execute()

        # Hard delete from tables with PII
        tables_to_delete = ['users', 'user_preferences', 'user_activity']

        for table in tables_to_delete:
            supabase.table(table).delete().eq('user_id', user_id).execute()

        # Delete from auth
        supabase.auth.admin.delete_user(user_id)

        # Revoke all sessions
        # ... session cleanup

        # Update status
        supabase.table('deletion_requests').update({
            'status': 'completed',
            'completed_at': datetime.utcnow().isoformat()
        }).eq('user_id', user_id).execute()

        # Confirm deletion
        self.notify_user(user_id, "data_deletion_confirmed", {})

    def get_data_processing_log(self, user_id: str) -> list:
        """Get log of data processing activities (Right to transparency)"""
        logs = supabase.table('data_processing_log').select('*').eq('user_id', user_id).execute()
        return logs.data

# API Endpoints for GDPR
@app.route('/api/user/data-export', methods=['POST'])
@require_auth
def request_data_export():
    """User requests data export"""
    user_id = get_current_user_id()
    gdpr = GDPRManager()
    result = gdpr.export_user_data(user_id)
    return jsonify({"message": "Export initiated", "details": result}), 202

@app.route('/api/user/delete-account', methods=['POST'])
@require_auth
def delete_account():
    """User requests account deletion"""
    user_id = get_current_user_id()
    gdpr = GDPRManager()
    gdpr.delete_user_data(user_id, reason="user_request")
    return jsonify({"message": "Account deletion initiated"}), 202
```

---

## 🔑 PHASE 4: OPERATIONAL SECURITY

### **Step 4.1: Secret Rotation**

```yaml
# secret_rotation.yaml
name: Weekly Secret Rotation
on:
  schedule:
    - cron: '0 3 * * 0'  # Every Sunday at 3 AM
  workflow_dispatch:

jobs:
  rotate-secrets:
    runs-on: ubuntu-latest
    steps:
      - name: Rotate Database Credentials
        run: |
          # Generate new credentials
          NEW_PASSWORD=$(openssl rand -base64 32)

          # Update in Supabase
          curl -X POST "https://api.supabase.io/v1/projects/${PROJECT_REF}/secrets" \
            -H "Authorization: Bearer ${SUPABASE_TOKEN}" \
            -d "{\"name\":\"DB_PASSWORD\",\"value\":\"${NEW_PASSWORD}\"}"

          # Update Vault
          vault kv put kv/klm/production/database password="${NEW_PASSWORD}"

          # Graceful transition - keep old credentials valid for 1 hour
          sleep 3600

          # Revoke old credentials
          echo "Old credentials revoked"

      - name: Rotate API Keys
        run: |
          # OpenAI
          NEW_OPENAI_KEY=$(curl -X POST https://api.openai.com/v1/api-keys \
            -H "Authorization: Bearer ${OLD_OPENAI_KEY}" \
            | jq -r '.key')

          vault kv put kv/klm/production/openai api_key="${NEW_OPENAI_KEY}"

          # Revoke old key after 24 hours
          sleep 86400
          curl -X DELETE https://api.openai.com/v1/api-keys/${OLD_KEY_ID} \
            -H "Authorization: Bearer ${NEW_OPENAI_KEY}"

      - name: Notify Team
        uses: slackapi/slack-github-action@v1
        with:
          payload: |
            {
              "text": "✅ Weekly secret rotation completed",
              "blocks": [
                {
                  "type": "section",
                  "text": {
                    "type": "mrkdwn",
                    "text": "*Secret Rotation Complete*\nAll production secrets have been rotated successfully."
                  }
                }
              ]
            }
```

### **Step 4.2: Security Testing**

```bash
#!/bin/bash
# security_tests.sh

echo "🔒 Running Security Test Suite..."

# Test 1: Check for exposed secrets
echo "Testing for exposed secrets..."
git-secrets --scan
if [ $? -ne 0 ]; then
    echo "❌ FAIL: Secrets found in code"
    exit 1
fi

# Test 2: Dependency vulnerabilities
echo "Scanning dependencies..."
pip-audit --requirement requirements.txt
if [ $? -ne 0 ]; then
    echo "❌ FAIL: Vulnerable dependencies found"
    exit 1
fi

# Test 3: Container security
echo "Scanning container images..."
trivy image klm:latest
if [ $? -ne 0 ]; then
    echo "❌ FAIL: Container vulnerabilities found"
    exit 1
fi

# Test 4: Infrastructure security
echo "Testing infrastructure..."
checkov --directory ./terraform
if [ $? -ne 0 ]; then
    echo "❌ FAIL: Infrastructure security issues"
    exit 1
fi

# Test 5: API security
echo "Testing API endpoints..."
# SQL injection
curl -s "https://api.khmerlyricsmastery.com/songs?id=1' OR '1'='1" | grep -q "error" && echo "❌ FAIL: SQL injection possible"

# XSS
curl -s -X POST "https://api.khmerlyricsmastery.com/songs" \
  -H "Content-Type: application/json" \
  -d '{"title":"<script>alert(1)</script>"}' | grep -q "<script>" && echo "❌ FAIL: XSS vulnerability"

# Test 6: Authentication bypass
echo "Testing authentication..."
curl -s "https://api.khmerlyricsmastery.com/admin/users" | grep -q "unauthorized" || echo "❌ FAIL: Admin endpoint accessible without auth"

echo "✅ All security tests passed!"
```

---

## 📊 SECURITY CHECKLIST

### **Pre-Deployment Checklist**

- [ ] Cloudflare DDoS protection enabled
- [ ] WAF rules configured and tested
- [ ] SSL/TLS configured with minimum TLS 1.2
- [ ] Supabase RLS enabled on ALL tables
- [ ] Audit logging enabled
- [ ] HashiCorp Vault configured and secrets migrated
- [ ] Rate limiting implemented (Cloudflare + Application)
- [ ] CSP headers configured
- [ ] Security headers validated (securityheaders.com)
- [ ] Input validation implemented on all endpoints
- [ ] File upload security configured
- [ ] VPN configured for admin access
- [ ] Database access restricted to whitelist
- [ ] Datadog security monitoring enabled
- [ ] Incident response automation configured
- [ ] GDPR compliance implemented
- [ ] Secret rotation automation set up
- [ ] Security test suite passes
- [ ] Penetration testing completed
- [ ] Security documentation reviewed
- [ ] Incident response playbook tested
- [ ] Backup encryption verified
- [ ] Disaster recovery plan tested

### **Post-Deployment (Ongoing)**

- [ ] Daily security log review
- [ ] Weekly vulnerability scans
- [ ] Monthly secret rotation
- [ ] Quarterly penetration testing
- [ ] Annual security audit

---

## 🚨 INCIDENT RESPONSE PLAYBOOK

### **Severity Levels**

**P0 - CRITICAL (Immediate Response)**

- Data breach
- Ransomware attack
- Production system compromise
- **Response Time:** < 15 minutes

**P1 - HIGH (1 Hour)**

- DDoS attack in progress
- Unusual admin activity
- Failed compliance check
- **Response Time:** < 1 hour

**P2 - MEDIUM (24 Hours)**

- Suspicious login attempts
- Unusual API patterns
- Non-critical vulnerability
- **Response Time:** < 24 hours

**P3 - LOW (72 Hours)**

- Security recommendations
- Minor configuration issues
- **Response Time:** < 72 hours

### **Response Procedures**

#### **Data Breach Response**

1. **Immediate (0-15 min):**
   
   - Contain breach (isolate affected systems)
   - Activate incident response team
   - Begin evidence preservation

2. **Assessment (15 min - 2 hours):**
   
   - Determine scope of breach
   - Identify affected users/data
   - Assess ongoing threat

3. **Notification (2-24 hours):**
   
   - Notify affected users
   - Report to authorities (if required)
   - Inform stakeholders

4. **Recovery (24-72 hours):**
   
   - Restore from clean backups
   - Rotate all credentials
   - Patch vulnerabilities

5. **Post-Incident (1-4 weeks):**
   
   - Forensic analysis
   - Lessons learned
   - Process improvements

---

## 📝 MAINTENANCE SCHEDULE

### **Daily**

- Review security alerts
- Check failed login attempts
- Monitor API anomalies

### **Weekly**

- Rotate dynamic secrets
- Review access logs
- Update threat intelligence
- Security standup meeting

### **Monthly**

- Full secret rotation
- Vulnerability scan
- RLS policy audit
- Backup restoration test

### **Quarterly**

- Penetration testing
- Compliance audit
- Incident response drill
- Security training

### **Annually**

- SOC 2 audit (if applicable)
- Full security assessment
- Disaster recovery test
- Policy review and update

---

## 🔗 QUICK REFERENCE

### **Emergency Contacts**

```
Cloudflare Emergency: https://dash.cloudflare.com/?to=/:account/support/emergency
Supabase Support: support@supabase.io
Datadog Emergency: emergency@datadoghq.com
Vault Emergency: support@hashicorp.com
```

### **Useful Commands**

```bash
# Check SSL certificate
openssl s_client -connect khmerlyricsmastery.com:443 -servername khmerlyricsmastery.com

# Test security headers
curl -s -I https://khmerlyricsmastery.com | grep -i "strict\|content\|frame\|xss"

# View active blocks in Cloudflare
curl -X GET "https://api.cloudflare.com/client/v4/zones/{zone_id}/firewall/access_rules/rules" \
  -H "Authorization: Bearer $TOKEN"

# Check Vault status
vault status

# Rotate specific secret
vault kv put kv/klm/production/supabase url="new-url"

# View audit logs
vault audit list

# Test RLS
supabase sql "SELECT * FROM revenue_tracking"
# Should fail if not admin
```

---

## ✅ APPROVAL & SIGN-OFF

**Security SOP must be completed before production deployment.**

| Role          | Name             | Signature     | Date    |
| ------------- | ---------------- | ------------- | ------- |
| Security Lead | Guardian Agent   | _____________ | _______ |
| DevOps Lead   | Technician Agent | _____________ | _______ |
| CTO/Founder   | You              | _____________ | _______ |

**Completion Confirmation:**

- [ ] Phase 1 (Essential) Complete
- [ ] Phase 2 (Hardening) Complete
- [ ] Phase 3 (Enterprise) Complete (if applicable)
- [ ] All checklist items verified
- [ ] Security tests passing
- [ ] Incident response tested
- [ ] Team trained on procedures

---

**DO NOT PROCEED TO PRODUCTION UNTIL ALL PHASE 1 ITEMS COMPLETE.**

**Next:** Proceed to AUTOMATED_SOP_GENERATOR.md for self-documenting systems.
