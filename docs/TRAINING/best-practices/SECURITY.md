# Security Best Practices

> **Keeping the system and data secure**  
> **Status:** Mandatory

---

## Authentication

### Passwords
- Minimum 12 characters
- Require uppercase, lowercase, number, symbol
- Use bcrypt with cost factor 12+
- Never store in plain text
- Never log passwords

### JWT Tokens
```typescript
// Secure configuration
const jwtConfig = {
  expiresIn: '15m',      // Short expiration
  issuer: 'aokhmer-api',
  audience: 'aokhmer-web'
};

// Store in httpOnly cookie
res.cookie('token', token, {
  httpOnly: true,
  secure: true,          // HTTPS only
  sameSite: 'strict',
  maxAge: 15 * 60 * 1000
});
```

---

## Authorization

### Role-Based Access Control
```typescript
enum Role {
  USER = 'user',
  ADMIN = 'admin',
  SUPER_ADMIN = 'super_admin'
}

const permissions = {
  [Role.USER]: ['read:songs', 'create:playlists'],
  [Role.ADMIN]: ['read:*', 'write:*', 'delete:songs'],
  [Role.SUPER_ADMIN]: ['*']
};
```

### Check Permissions
```typescript
function requirePermission(permission: string) {
  return (req: Request, res: Response, next: NextFunction) => {
    if (!req.user?.permissions?.includes(permission)) {
      return res.status(403).json({ error: 'Forbidden' });
    }
    next();
  };
}

// Use in routes
router.delete('/songs/:id', 
  authenticate, 
  requirePermission('delete:songs'),
  deleteSong
);
```

---

## Data Protection

### Encryption at Rest
```typescript
// Encrypt sensitive data
import crypto from 'crypto';

const algorithm = 'aes-256-gcm';

function encrypt(text: string, key: string): string {
  const iv = crypto.randomBytes(16);
  const cipher = crypto.createCipher(algorithm, key);
  // ... implementation
}
```

### Encryption in Transit
- Always use HTTPS in production
- TLS 1.2 minimum
- HSTS headers enabled
- Certificate pinning for mobile apps

---

## API Security

### Rate Limiting
```typescript
import rateLimit from 'express-rate-limit';

const apiLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,  // 15 minutes
  max: 100,                   // Limit each IP
  standardHeaders: true,
  legacyHeaders: false,
});

app.use('/api/', apiLimiter);
```

### Input Validation
```typescript
import { z } from 'zod';

const songSchema = z.object({
  title: z.string().min(1).max(200),
  artist: z.string().min(1).max(100),
  year: z.number().int().min(1900).max(2026)
});

// Validate all inputs
const result = songSchema.safeParse(req.body);
if (!result.success) {
  return res.status(400).json({ errors: result.error.errors });
}
```

### SQL Injection Prevention
```typescript
// ❌ Never do this
const query = `SELECT * FROM songs WHERE id = '${req.params.id}'`;

// ✅ Use parameterized queries
const query = 'SELECT * FROM songs WHERE id = $1';
const result = await db.query(query, [req.params.id]);
```

---

## Secrets Management

### Environment Variables
```bash
# .env.example - Safe to commit
DATABASE_URL=
JWT_SECRET=
STRIPE_SECRET_KEY=

# .env - NEVER COMMIT
DATABASE_URL=postgresql://...
JWT_SECRET=super-secret-key
```

### Secret Rotation
- API keys: Quarterly
- Database passwords: Every 6 months
- JWT secrets: Every 3 months
- Emergency rotation: Immediate on breach

---

## Dependency Security

### Regular Audits
```bash
# Check for vulnerabilities
npm audit

# Fix automatically
npm audit fix

# Check specific severity
npm audit --audit-level=high
```

### Keep Dependencies Updated
```bash
# Check outdated packages
npm outdated

# Update minor versions
npm update

# Review major version changes carefully
```

---

## Logging

### What to Log
```typescript
// ✅ Good - Security events
logger.info('User login attempt', {
  userId: user.id,
  ip: req.ip,
  success: true,
  userAgent: req.headers['user-agent']
});

// ❌ Bad - Sensitive data
logger.info('User login', { password: user.password });  // NEVER
```

### What NOT to Log
- Passwords
- API keys
- Credit card numbers
- JWT tokens
- Personal data (PII)

---

## Security Headers

### Required Headers
```typescript
import helmet from 'helmet';

app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      styleSrc: ["'self'", "'unsafe-inline'"],
      scriptSrc: ["'self'"],
      imgSrc: ["'self'", "data:", "https:"],
    },
  },
  hsts: {
    maxAge: 31536000,
    includeSubDomains: true,
    preload: true,
  },
}));
```

---

## Incident Response

### Security Breach Checklist
1. [ ] Isolate affected systems
2. [ ] Preserve logs
3. [ ] Rotate all secrets
4. [ ] Notify stakeholders
5. [ ] Document timeline
6. [ ] Post-incident review

### Emergency Contacts
- Security Lead: security@khmerlyricsmastery.com
- On-call: PagerDuty
- Legal: legal@khmerlyricsmastery.com

---

## Security Checklist

### For Every PR
- [ ] No secrets in code
- [ ] Input validated
- [ ] SQL queries parameterized
- [ ] Authentication checks added
- [ ] Rate limiting considered
- [ ] Dependencies scanned

### Monthly Review
- [ ] Access review completed
- [ ] Secrets rotated if needed
- [ ] Security patches applied
- [ ] Logs reviewed for anomalies
- [ ] Penetration test results reviewed

---

## Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Security Checklist](https://github.com/OWASP/CheatSheetSeries)
- [Node.js Security](https://nodejs.org/en/docs/security/)
- [Snyk Vulnerability DB](https://snyk.io/vuln)
