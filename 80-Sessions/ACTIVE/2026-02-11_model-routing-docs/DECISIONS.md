# Key Decisions: 2026-02-11_model-routing-docs

## Decision 1: Documentation Strategy

**Decision:** Create standalone SOP instead of inline AGENTS.md modifications

**Rationale:**
- Allows detailed documentation without bloating AGENTS.md
- Easier to version and maintain
- Can reference from multiple agent SOPs

**Outcome:**
- AGENTS.md: High-level summary only
- MODEL_ROUTING.md: Comprehensive SOP with templates, prompts, troubleshooting

---

## Decision 2: Workflow Templates

**Decision:** Create three distinct workflow templates

**Templates Defined:**
1. Template A: Refactoring Workflow (MiniMax → Qwen)
2. Template B: New Feature Workflow (MiniMax → Qwen)
3. Template C: Quick Build Workflow (Qwen direct)

**Rationale:**
- Clear guidance for different task types
- Reduces decision overhead during execution
- Standardizes handoff between models

---

## Decision 3: Cost Tracking Integration

**Decision:** Add model usage metrics to session logging

**Implementation:**
- Per-session token and cost tracking table
- Optimization targets for dual-model usage rate

**Rationale:**
- Enables continuous improvement
- Identifies inefficiencies in model selection
