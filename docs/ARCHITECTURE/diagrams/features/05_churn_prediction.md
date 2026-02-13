# Churn Prediction Engine

## Description
Machine learning system that predicts which users are at risk of churning and triggers personalized retention interventions.

## Diagram

```mermaid
flowchart TB
    subgraph BehavioralData["📊 Behavioral Data"]
        BD1["Engagement Metrics"]
        BD2["Learning Progress"]
        BD3["Social Signals"]
        BD4["Support Interactions"]
        BD5["Billing Events"]
    end

    subgraph Features["🔧 Feature Engineering"]
        F1["Recency<br/>Days since last session"]
        F2["Frequency<br/>Sessions per week"]
        F3["Monetary<br/>Subscription value"]
        F4["Engagement<br/>Feature adoption"]
        F5["Sentiment<br/>Support ticket tone"]
        F6["Progress<br/>Learning velocity"]
    end

    subgraph Models["🤖 Prediction Models"]
        M1["XGBoost Classifier"]
        M2["Deep Learning LSTM"]
        M3["Survival Analysis"]
        M4["Ensemble Model"]
    end

    subgraph RiskScoring["📈 Risk Scoring"]
        RS1["Low Risk: 0-30%"]
        RS2["Medium Risk: 30-60%"]
        RS3["High Risk: 60-80%"]
        RS4["Critical Risk: 80-100%"]
    end

    subgraph Interventions["🎯 Interventions"]
        I1["Low: Nurture Campaign"]
        I2["Medium: Personal Outreach"]
        I3["High: Retention Offer"]
        I4["Critical: Human Intervention"]
    end

    subgraph FeedbackLoop["🔄 Feedback Loop"]
        FL1["Track Success"]
        FL2["Retrain Model"]
        FL3["Optimize Interventions"]
    end

    BehavioralData --> Features
    Features --> Models
    Models --> RiskScoring
    RiskScoring --> Interventions
    Interventions --> FeedbackLoop
    FeedbackLoop --> Models
```

## Behavioral Data Sources

### Engagement Metrics
- Session frequency
- Time in app
- Features used
- Content consumed

### Learning Progress
- Songs completed
- Phoneme accuracy
- Streak days
- Level progression

### Social Signals
- Sharing activity
- Community participation
- Friend invites
- Content ratings

### Support Interactions
- Ticket frequency
- Issue severity
- Resolution time
- Sentiment analysis

### Billing Events
- Payment failures
- Plan downgrades
- Cancellation attempts
- Refund requests

## Feature Engineering (RFM + α)

### Recency (R)
- Days since last login
- Days since last practice
- Days since last content view

### Frequency (F)
- Sessions per week
- Practices per week
- Features used per session

### Monetary (M)
- Subscription tier value
- Lifetime value (LTV)
- Revenue per month

### Engagement (E)
- Feature adoption rate
- Content completion rate
- Tutorial progress

### Sentiment (S)
- Support ticket sentiment (NLP)
- App review sentiment
- Social media mentions

### Progress (P)
- Learning velocity
- Skill improvement
- Achievement unlocks

## Prediction Models

### XGBoost Classifier
- Gradient boosted trees
- Feature importance
- Fast inference

### Deep Learning LSTM
- Sequential pattern recognition
- Time-series behavior
- Long-term dependencies

### Survival Analysis
- Time-to-churn prediction
- Censoring handling
- Risk curves

### Ensemble Model
- Weighted combination
- Reduced variance
- Higher accuracy

## Risk Scoring

| Risk Level | Score | Action |
|------------|-------|--------|
| Low | 0-30% | Automated nurture |
| Medium | 30-60% | Personal outreach |
| High | 60-80% | Retention offer |
| Critical | 80-100% | Human intervention |

## Interventions

### Low Risk: Nurture Campaign
- Educational content
- Tips and tricks
- Success stories
- Automated emails

### Medium Risk: Personal Outreach
- Personalized message
- Usage recommendations
- Feature highlights
- In-app notifications

### High Risk: Retention Offer
- Discount code
- Free month offer
- Plan upgrade deal
- Exclusive content

### Critical Risk: Human Intervention
- Customer success call
- Personal email from founder
- Custom solution offer
- Exit interview

## Feedback Loop

1. **Track Success**: Did user stay?
2. **Retrain Model**: Update with new data
3. **Optimize Interventions**: What worked best?

## Example Prediction

```python
user_features = {
    'recency_days': 5,
    'frequency_weekly': 2,
    'monetary_ltv': 120,
    'engagement_score': 0.6,
    'sentiment': 'neutral',
    'progress_velocity': 0.4
}

risk_score = model.predict(user_features)
# Returns: 0.72 (High Risk)

# Trigger intervention
intervention = get_intervention('high_risk')
intervention.execute(user_id)
```
