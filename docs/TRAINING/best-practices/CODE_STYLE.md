# Code Style Guidelines

> **Writing consistent, maintainable code**  
> **Status:** Enforced via ESLint/Prettier

---

## TypeScript/JavaScript

### Naming
```typescript
// Variables: camelCase
const userName = 'john';

// Functions: camelCase
function calculateTotal() { }

// Classes: PascalCase
class UserService { }

// Constants: UPPER_SNAKE_CASE
const MAX_RETRIES = 3;

// Private: leading underscore
private _internalMethod() { }
```

### Formatting
- Indent: 2 spaces
- Max line length: 100
- Semicolons: required
- Quotes: single
- Trailing commas: always

### Comments
```typescript
/**
 * Calculate tax for an order
 * @param amount - Order amount in cents
 * @param taxRate - Tax rate (e.g., 0.08 for 8%)
 * @returns Tax amount in cents
 * @throws Error if amount is negative
 */
function calculateTax(amount: number, taxRate: number): number {
  // Validate input
  if (amount < 0) {
    throw new Error('Amount cannot be negative');
  }
  
  return Math.round(amount * taxRate);
}
```

---

## Python (for data pipelines)

### Naming
```python
# Variables: snake_case
user_name = 'john'

# Functions: snake_case
def calculate_total():
    pass

# Classes: PascalCase
class UserService:
    pass

# Constants: UPPER_SNAKE_CASE
MAX_RETRIES = 3

# Private: leading underscore
def _internal_method():
    pass
```

### Type Hints
```python
from typing import Optional, List, Dict

def process_song(
    song_id: int,
    title: str,
    metadata: Optional[Dict[str, str]] = None
) -> bool:
    """Process a song and return success status."""
    pass
```

---

## SQL

### Formatting
```sql
-- Use uppercase for keywords
SELECT 
    id,
    name,
    created_at
FROM users
WHERE status = 'active'
    AND created_at > NOW() - INTERVAL '30 days'
ORDER BY created_at DESC
LIMIT 100;

-- Use lowercase for identifiers
CREATE INDEX idx_users_status ON users(status);
```

---

## Git

### Commit Messages
```
type(scope): subject

body (optional)

footer (optional)
```

Types:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `style:` Formatting
- `refactor:` Code restructuring
- `test:` Tests
- `chore:` Maintenance

Examples:
```
feat(api): add song search endpoint

fix(auth): resolve JWT expiration bug
docs(readme): update deployment instructions
```

### Branch Naming
```
feature/song-search
bugfix/jwt-expiration
hotfix/database-connection
docs/api-documentation
```

---

## Testing

### Test Structure
```typescript
describe('SongService', () => {
  describe('createSong', () => {
    it('should create a new song with valid data', async () => {
      // Arrange
      const songData = { title: 'Test', artist: 'Artist' };
      
      // Act
      const result = await songService.createSong(songData);
      
      // Assert
      expect(result.title).toBe('Test');
      expect(result.id).toBeDefined();
    });
    
    it('should throw error for invalid data', async () => {
      // Test error case
    });
  });
});
```

---

## Configuration Files

### Environment Variables
```bash
# Use descriptive names
DATABASE_URL=postgresql://...
NOTION_API_KEY=secret_xxx

# Group related vars
# Stripe
STRIPE_SECRET_KEY=sk_live_xxx
STRIPE_WEBHOOK_SECRET=whsec_xxx
STRIPE_PUBLISHABLE_KEY=pk_live_xxx
```

---

## Enforcement

ESLint and Prettier are configured. Run before commit:

```bash
npm run lint      # Check for issues
npm run lint:fix  # Fix auto-fixable issues
npm run format    # Format with Prettier
```

Pre-commit hooks automatically run these checks.
