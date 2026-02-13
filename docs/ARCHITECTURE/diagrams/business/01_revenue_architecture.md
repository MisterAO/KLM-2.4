# Revenue Architecture

## Description
Business model showing revenue streams, subscription tiers, and growth engine.

## Diagram

```mermaid
flowchart TB
    subgraph RevenueStreams["💰 Revenue Streams"]
        RS1["Subscriptions 70%"]
        RS2["Merchandise 15%"]
        RS3["Music Sales 10%"]
        RS4["B2B Education 5%"]
    end

    subgraph SubscriptionTiers["📋 Subscription Tiers"]
        ST1["Free - 5 songs/month"]
        ST2["Learner $9.99/month"]
        ST3["Family $19.99/month"]
        ST4["Pro $49.99/month"]
    end

    subgraph GeographicPricing["🌍 Geographic Pricing"]
        GP1["Tier 1: US/CA/UK $9.99"]
        GP2["Tier 2: KR/SG $7.99"]
        GP3["Tier 3: KH/TH/VN $3.99"]
        GP4["Tier 4: IN/BD $2.49"]
    end

    subgraph UnitEconomics["📊 Unit Economics"]
        UE1["CAC: $15"]
        UE2["LTV: $180"]
        UE3["LTV/CAC: 12x"]
        UE4["Gross Margin: 75%"]
    end

    subgraph GrowthEngine["🚀 Growth Engine"]
        GE1["Viral Loop"]
        GE2["Content SEO"]
        GE3["AOKhmer Originals"]
        GE4["School Partnerships"]
    end

    RevenueStreams --> SubscriptionTiers
    SubscriptionTiers --> GeographicPricing
    GeographicPricing --> UnitEconomics
    UnitEconomics --> GrowthEngine
```

## Revenue Streams

- **Subscriptions (70%)**: Monthly recurring revenue
- **Merchandise (15%)**: T-shirts, stickers, study materials
- **Music Sales (10%)**: AI-generated song sales
- **B2B Education (5%)**: School licenses

## Subscription Tiers

| Tier | Price | Features |
|------|-------|----------|
| Free | $0 | 5 songs/month, basic feedback |
| Learner | $9.99 | Unlimited, full Vocal Coach |
| Family | $19.99 | 5 profiles, Kids Mode |
| Pro | $49.99 | API access, tutor features |

## Geographic Pricing (PPP)

Adjusted by purchasing power parity for global accessibility.
