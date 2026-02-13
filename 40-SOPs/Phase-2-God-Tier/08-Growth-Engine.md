# GROWTH_ENGINE.md

## **GROWTH THAT COMPOUNDS**

**SOP ID:** ROAD-GROWTH-001  
**Version:** 1.0.0  
**Classification:** STRATEGIC  
**Owner:** CFO Agent + Project Manager  
**Review Cycle:** Weekly

---

## 🎯 PURPOSE

Build growth engine for sustainable user acquisition and retention.

**Success Metrics:**
- User growth: 10% week-over-week
- Viral coefficient: > 0.3
- CAC: < $5 per user
- LTV: > $50 per user
- NPS: > 50

---

## 🚀 PHASE 1: ANALYTICS FOUNDATION

### **Step 1.1: Event Tracking**

```javascript
// analytics.js
class KLMTracker {
  constructor() {
    this.events = [];
    this.sessionId = this.generateSessionId();
  }
  
  track(event, properties = {}) {
    const eventData = {
      event,
      properties: {
        ...properties,
        timestamp: new Date().toISOString(),
        session_id: this.sessionId,
        user_id: this.getUserId(),
        path: window.location.pathname,
        referrer: document.referrer
      }
    };
    
    // Send to analytics
    this.sendToAnalytics(eventData);
    
    // Track key metrics
    if (['signup', 'purchase', 'share'].includes(event)) {
      this.trackConversion(event, properties);
    }
  }
  
  trackPageView() {
    this.track('page_view', {
      title: document.title,
      url: window.location.href
    });
  }
  
  trackConversion(event, properties) {
    // Calculate conversion value
    const value = this.calculateValue(event, properties);
    
    // Send to revenue tracking
    fetch('/api/analytics/conversion', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({event, value, properties})
    });
  }
}

// Initialize
tracker = new KLMTracker();
```

### **Step 1.2: Key Metrics Dashboard**

```python
# growth_metrics.py
from dataclasses import dataclass
from datetime import datetime, timedelta

@dataclass
class GrowthMetrics:
    """Track key growth metrics."""
    
    # Acquisition
    daily_active_users: int
    weekly_active_users: int
    monthly_active_users: int
    new_signups: int
    
    # Engagement
    avg_session_duration: float
    songs_per_session: float
    return_rate_7d: float
    return_rate_30d: float
    
    # Revenue
    daily_revenue: float
    arpu: float  # Average revenue per user
    mrr: float   # Monthly recurring revenue
    
    # Virality
    viral_coefficient: float
    referral_rate: float
    share_rate: float
    
    def calculate_growth_rate(self, previous: 'GrowthMetrics') -> dict:
        """Calculate growth rates."""
        return {
            'user_growth': (self.daily_active_users - previous.daily_active_users) / previous.daily_active_users * 100,
            'revenue_growth': (self.daily_revenue - previous.daily_revenue) / previous.daily_revenue * 100,
            'engagement_growth': (self.songs_per_session - previous.songs_per_session) / previous.songs_per_session * 100
        }
    
    def is_healthy(self) -> bool:
        """Check if metrics indicate healthy growth."""
        return (
            self.return_rate_7d > 0.3 and      # 30% return within 7 days
            self.songs_per_session > 2 and     # Users listen to 2+ songs
            self.viral_coefficient > 0.1       # Positive viral growth
        )

class MetricsCollector:
    """Collect and aggregate metrics."""
    
    def __init__(self, supabase_client):
        self.supabase = supabase_client
    
    async def get_daily_metrics(self, date: datetime = None) -> GrowthMetrics:
        """Get metrics for specific date."""
        date = date or datetime.now()
        
        # Query analytics
        dau = await self.get_dau(date)
        wau = await self.get_wau(date)
        mau = await self.get_mau(date)
        revenue = await self.get_daily_revenue(date)
        
        return GrowthMetrics(
            daily_active_users=dau,
            weekly_active_users=wau,
            monthly_active_users=mau,
            new_signups=await self.get_new_signups(date),
            avg_session_duration=await self.get_avg_session_duration(date),
            songs_per_session=await self.get_songs_per_session(date),
            return_rate_7d=await self.get_return_rate(date, 7),
            return_rate_30d=await self.get_return_rate(date, 30),
            daily_revenue=revenue,
            arpu=revenue / max(dau, 1),
            mrr=await self.get_mrr(date),
            viral_coefficient=await self.get_viral_coefficient(date),
            referral_rate=await self.get_referral_rate(date),
            share_rate=await self.get_share_rate(date)
        )
```

---

## 🚀 PHASE 2: VIRAL LOOPS

### **Step 2.1: Referral Program**

```python
# referral_system.py
import uuid
import hashlib

class ReferralSystem:
    """Track and reward referrals."""
    
    def __init__(self, supabase_client):
        self.supabase = supabase_client
    
    def generate_referral_code(self, user_id: str) -> str:
        """Generate unique referral code."""
        # Hash user_id to create code
        code = hashlib.md5(f"{user_id}{uuid.uuid4()}".encode()).hexdigest()[:8]
        return code.upper()
    
    async def create_referral(self, referrer_id: str) -> dict:
        """Create referral code for user."""
        code = self.generate_referral_code(referrer_id)
        
        await self.supabase.table('referrals').insert({
            'referrer_id': referrer_id,
            'code': code,
            'created_at': datetime.utcnow().isoformat(),
            'signups': 0,
            'conversions': 0
        }).execute()
        
        return {'code': code, 'url': f'https://khmerlyricsmastery.com/?ref={code}'}
    
    async def track_signup(self, referral_code: str, new_user_id: str):
        """Track signup from referral."""
        # Get referrer
        referral = await self.supabase.table('referrals').select('*').eq('code', referral_code).execute()
        
        if referral.data:
            referrer_id = referral.data[0]['referrer_id']
            
            # Record signup
            await self.supabase.table('referral_signups').insert({
                'referral_code': referral_code,
                'referrer_id': referrer_id,
                'referred_user_id': new_user_id,
                'signed_up_at': datetime.utcnow().isoformat()
            }).execute()
            
            # Update referral stats
            await self.supabase.table('referrals').update({
                'signups': referral.data[0]['signups'] + 1
            }).eq('code', referral_code).execute()
            
            # Award points for signup
            await self.award_points(referrer_id, 'referral_signup', 10)
    
    async def track_conversion(self, user_id: str):
        """Track when referred user converts (pays)."""
        # Find referral record
        signup = await self.supabase.table('referral_signups').select('*').eq('referred_user_id', user_id).execute()
        
        if signup.data:
            referrer_id = signup.data[0]['referrer_id']
            
            # Update conversion count
            await self.supabase.table('referrals').update({
                'conversions': supabase.rpc('increment', {'row_id': signup.data[0]['referral_code']})
            }).eq('code', signup.data[0]['referral_code']).execute()
            
            # Award points for conversion
            await self.award_points(referrer_id, 'referral_conversion', 100)
            
            # If referrer gets 5 conversions, give bonus
            await self.check_referral_milestone(referrer_id)
    
    async def calculate_viral_coefficient(self, days: int = 30) -> float:
        """Calculate viral coefficient (k-factor)."""
        # k = i * c
        # i = invitations per user
        # c = conversion rate
        
        start_date = datetime.now() - timedelta(days=days)
        
        # Get total users in period
        total_users = await self.supabase.table('users').select('count').gte('created_at', start_date).execute()
        
        # Get total referrals
        referrals = await self.supabase.table('referral_signups').select('count').gte('signed_up_at', start_date).execute()
        
        if total_users.data[0]['count'] == 0:
            return 0.0
        
        invitations_per_user = referrals.data[0]['count'] / total_users.data[0]['count']
        
        # Get conversion rate
        conversions = await self.supabase.table('referrals').select('conversions').gte('created_at', start_date).execute()
        total_signups = await self.supabase.table('referrals').select('signups').gte('created_at', start_date).execute()
        
        if total_signups.data[0]['signups'] == 0:
            conversion_rate = 0
        else:
            conversion_rate = conversions.data[0]['conversions'] / total_signups.data[0]['signups']
        
        return invitations_per_user * conversion_rate
```

### **Step 2.2: Sharing Features**

```javascript
// share.js
class ShareManager {
  async shareSong(songId, platform) {
    const song = await this.getSong(songId);
    
    const shareData = {
      title: `${song.title} - ${song.artist}`,
      text: `Check out this Khmer song! 🎵`,
      url: `https://khmerlyricsmastery.com/songs/${songId}?ref=${this.getUserRefCode()}`
    };
    
    if (navigator.share) {
      await navigator.share(shareData);
    } else {
      // Fallback to specific platform
      await this.shareToPlatform(platform, shareData);
    }
    
    // Track share
    this.track('song_shared', {song_id: songId, platform});
    
    // Award points
    await this.awardPoints('share_song', 5);
  }
  
  async sharePlaylist(playlistId) {
    const playlist = await this.getPlaylist(playlistId);
    
    // Generate shareable image
    const image = await this.generatePlaylistImage(playlist);
    
    const shareData = {
      title: `Playlist: ${playlist.name}`,
      text: `Listen to these amazing Khmer songs! 🇰🇭`,
      url: `https://khmerlyricsmastery.com/playlists/${playlistId}?ref=${this.getUserRefCode()}`,
      files: [image]
    };
    
    await navigator.share(shareData);
    this.track('playlist_shared', {playlist_id: playlistId});
  }
}
```

---

## 🚀 PHASE 3: ENGAGEMENT LOOPS

### **Step 3.1: Streaks & Gamification**

```python
# gamification.py
from datetime import datetime, timedelta

class GamificationEngine:
    """Engagement through gamification."""
    
    def __init__(self, supabase_client):
        self.supabase = supabase_client
    
    async def check_in(self, user_id: str) -> dict:
        """Record daily check-in."""
        today = datetime.now().date()
        
        # Get user's streak
        user = await self.supabase.table('users').select('streak_days, last_checkin').eq('id', user_id).execute()
        
        if not user.data:
            return {'error': 'User not found'}
        
        last_checkin = user.data[0]['last_checkin']
        current_streak = user.data[0]['streak_days']
        
        # Calculate new streak
        if last_checkin:
            last_date = datetime.fromisoformat(last_checkin).date()
            days_since = (today - last_date).days
            
            if days_since == 0:
                # Already checked in today
                return {'message': 'Already checked in today', 'streak': current_streak}
            elif days_since == 1:
                # Continue streak
                new_streak = current_streak + 1
            else:
                # Streak broken
                new_streak = 1
        else:
            new_streak = 1
        
        # Update user
        await self.supabase.table('users').update({
            'streak_days': new_streak,
            'last_checkin': today.isoformat()
        }).eq('id', user_id).execute()
        
        # Award points
        points = self.calculate_streak_points(new_streak)
        await self.award_points(user_id, 'daily_checkin', points)
        
        # Check achievements
        await self.check_achievements(user_id)
        
        return {
            'streak': new_streak,
            'points_earned': points,
            'message': f'🔥 {new_streak} day streak!'
        }
    
    def calculate_streak_points(self, streak_days: int) -> int:
        """Calculate points based on streak length."""
        base = 10
        
        # Multipliers
        if streak_days >= 30:
            return base * 5  # 50 points
        elif streak_days >= 14:
            return base * 3  # 30 points
        elif streak_days >= 7:
            return base * 2  # 20 points
        else:
            return base
    
    async def check_achievements(self, user_id: str):
        """Check and award achievements."""
        # Get user stats
        stats = await self.get_user_stats(user_id)
        
        achievements = [
            {'id': 'first_song', 'condition': stats['songs_listened'] >= 1, 'points': 10},
            {'id': 'song_explorer', 'condition': stats['songs_listened'] >= 100, 'points': 100},
            {'id': 'khmer_master', 'condition': stats['songs_listened'] >= 1000, 'points': 1000},
            {'id': 'playlist_creator', 'condition': stats['playlists_created'] >= 1, 'points': 50},
            {'id': 'social_butterfly', 'condition': stats['songs_shared'] >= 10, 'points': 100},
            {'id': 'streak_master', 'condition': stats['streak_days'] >= 30, 'points': 500},
        ]
        
        for achievement in achievements:
            if achievement['condition']:
                await self.award_achievement(user_id, achievement)
    
    async def award_achievement(self, user_id: str, achievement: dict):
        """Award achievement to user."""
        # Check if already awarded
        existing = await self.supabase.table('user_achievements').select('*').eq('user_id', user_id).eq('achievement_id', achievement['id']).execute()
        
        if not existing.data:
            # Award new achievement
            await self.supabase.table('user_achievements').insert({
                'user_id': user_id,
                'achievement_id': achievement['id'],
                'awarded_at': datetime.utcnow().isoformat(),
                'points': achievement['points']
            }).execute()
            
            # Award points
            await self.award_points(user_id, f'achievement_{achievement["id"]}', achievement['points'])
            
            # Send notification
            await self.notify_achievement(user_id, achievement)
```

---

## 🚀 PHASE 4: GROWTH EXPERIMENTS

```python
# experiments.py
import random
import hashlib

class ExperimentEngine:
    """A/B testing for growth."""
    
    def __init__(self, supabase_client):
        self.supabase = supabase_client
        self.experiments = {}
    
    def create_experiment(self, name: str, variants: list, weights: list = None):
        """Create new experiment."""
        if weights is None:
            weights = [1.0 / len(variants)] * len(variants)
        
        self.experiments[name] = {
            'variants': variants,
            'weights': weights
        }
    
    def get_variant(self, user_id: str, experiment_name: str) -> str:
        """Get variant for user (consistent)."""
        if experiment_name not in self.experiments:
            return 'control'
        
        exp = self.experiments[experiment_name]
        
        # Deterministic assignment based on user_id
        hash_val = int(hashlib.md5(f"{user_id}{experiment_name}".encode()).hexdigest(), 16)
        normalized = hash_val % 1000 / 1000.0
        
        cumulative = 0
        for variant, weight in zip(exp['variants'], exp['weights']):
            cumulative += weight
            if normalized <= cumulative:
                return variant
        
        return exp['variants'][-1]
    
    async def track_event(self, user_id: str, experiment: str, variant: str, event: str, value: float = 1.0):
        """Track experiment event."""
        await self.supabase.table('experiment_events').insert({
            'user_id': user_id,
            'experiment': experiment,
            'variant': variant,
            'event': event,
            'value': value,
            'timestamp': datetime.utcnow().isoformat()
        }).execute()
    
    async def get_experiment_results(self, experiment: str) -> dict:
        """Get experiment results."""
        # Aggregate results
        results = await self.supabase.table('experiment_events').select('*').eq('experiment', experiment).execute()
        
        # Calculate metrics per variant
        variant_metrics = {}
        for row in results.data:
            variant = row['variant']
            if variant not in variant_metrics:
                variant_metrics[variant] = {'events': 0, 'values': []}
            
            variant_metrics[variant]['events'] += 1
            variant_metrics[variant]['values'].append(row['value'])
        
        return variant_metrics

# Example experiments
experiments = ExperimentEngine(supabase)

# Experiment 1: Pricing page variants
experiments.create_experiment(
    'pricing_page',
    variants=['control', 'emphasize_yearly', 'social_proof'],
    weights=[0.34, 0.33, 0.33]
)

# Experiment 2: Onboarding flow
experiments.create_experiment(
    'onboarding',
    variants=['short', 'detailed', 'gamified'],
    weights=[0.34, 0.33, 0.33]
)
```

---

## 📊 GROWTH DASHBOARD

### **Key Metrics to Track Daily**

```yaml
daily_metrics:
  acquisition:
    - new_signups
    - traffic_sources
    - cac_by_channel
    
  activation:
    - first_song_rate
    - onboarding_completion
    - time_to_first_value
    
  retention:
    - d1_retention
    - d7_retention
    - d30_retention
    - churn_rate
    
  revenue:
    - daily_revenue
    - arpu
    - conversion_rate
    - ltv
    
  referral:
    - viral_coefficient
    - referral_signups
    - share_rate
```

---

**Growth compounds. Start small, measure everything, optimize continuously.** 🚀
