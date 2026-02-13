# 📋 SOP: Model Routing Protocol

> **Strategy for optimizing AI model selection in development workflows**  
> **SOP ID:** MODEL_ROUTING  
> **Version:** 1.0.0  
> **Classification:** DEVELOPMENT OPTIMIZATION  
> **Last Updated:** 2026-02-11  
> **Review Cycle:** Monthly

---

## 1. Overview

This SOP establishes a dual-model strategy for development work, using **MiniMax M2.1** for architectural planning and **Qwen3 Coder Next** for high-speed execution. This approach maximizes both reasoning quality and cost efficiency.

### 1.1 Purpose

The goal is to optimize AI-assisted development by:
- Using expensive reasoning models only where necessary (planning phase)
- Leveraging fast, cheap models for high-volume execution (build phase)
- Achieving ~4x cost savings compared to using premium models for all tasks

### 1.2 Core Principle

> "Think deeply with MiniMax, build quickly with Qwen."

---

## 2. Model Specifications

### 2.1 MiniMax M2.1 (The Architect)

| Attribute | Value |
|-----------|-------|
| **Role** | Architectural Planning & Logic Verification |
| **Primary Use** | Analysis, design, dependency mapping |
| **Input Price** | $0.27 per 1M tokens |
| **Output Price** | $0.95 per 1M tokens |
| **Throughput** | 27.0 tok/s |
| **Context Length** | 197K tokens |
| **Reasoning Support** | Yes (include_reasoning: true) |
| **Recommended Temperature** | 0.2 |

### 2.2 Qwen3 Coder Next (The Builder)

| Attribute | Value |
|-----------|-------|
| **Role** | High-Speed Code Execution & Documentation Sync |
| **Primary Use** | Implementation, bulk file writes, audits |
| **Input Price** | $0.07 per 1M tokens |
| **Output Price** | $0.30 per 1M tokens |
| **Throughput** | 78.0 tok/s |
| **Context Length** | 262K tokens |
| **Reasoning Support** | No (include_reasoning: false) |
| **Recommended Temperature** | 0.1 |

### 2.3 Cost Comparison

| Phase | Model | Cost per 1M Input | Relative Cost |
|-------|-------|------------------|---------------|
| Planning | MiniMax M2.1 | $0.27 | 3.9x more expensive |
| Build/Audit | Qwen3 Coder Next | $0.07 | Baseline |

**Savings Example:**
- Traditional (MiniMax only): $0.27 × task volume
- Optimized (MiniMax → Qwen): $0.27 (plan) + $0.07 × task volume
- **Result:** ~75% savings on execution phase

---

## 3. Decision Matrix

### 3.1 Task Classification

Use this matrix to determine the appropriate model for each task type:

| Task Type | Model Selection | Rationale |
|-----------|-----------------|----------|
| **Simple bug fix** | Qwen direct | Low complexity, fast execution |
| **Documentation update** | Qwen direct | High throughput needed |
| **Single file change** | Qwen direct | No cross-file dependencies |
| **Refactoring (2-3 files)** | Qwen direct | Limited scope |
| **Refactoring (4+ files)** | MiniMax → Qwen | Complex dependencies |
| **New feature (simple)** | Qwen direct | Well-defined requirements |
| **New feature (complex)** | MiniMax → Qwen | Multiple components |
| **Database schema change** | MiniMax → Qwen | Migration safety critical |
| **Architecture redesign** | MiniMax → Qwen | Cross-system impact |
| **Performance optimization** | MiniMax → Qwen | Root cause analysis needed |
| **Security patch (simple)** | Qwen direct | Standard fix pattern |
| **Security patch (complex)** | MiniMax → Qwen | Full impact analysis |

### 3.2 Handoff Requirements

| Scenario | Handoff Required | Output from MiniMax | Input to Qwen |
|----------|------------------|---------------------|---------------|
| Refactoring | Yes | Refactor Manifest | Execute Manifest |
| New Feature | Yes | Design Document | Implement Design |
| Schema Change | Yes | Migration Plan | Execute Migration |
| Bug Fix | No | N/A | Direct Fix |
| Documentation | No | N/A | Direct Update |

---

## 4. Workflow Templates

### 4.1 Template A: Refactoring Workflow

**Trigger:** Refactoring task affecting 4+ files or requiring cross-file dependency analysis

#### Phase 1: Planning (MiniMax M2.1)

**Prompt:**
```
Analyze the current codebase and our chat history. Create a detailed, file-by-file refactoring plan to ensure global cohesiveness. Output as a structured "Refactor Manifest" with:
1. List of files affected
2. Specific changes per file
3. Cross-file dependencies
4. Risk assessment
5. Testing recommendations
```

**Expected Output (Refactor Manifest):**
```markdown
## Refactor Manifest: [Task Name]

### Files Affected
- src/api/users.py (User model updates)
- src/services/auth.py (Authentication logic)
- tests/api/test_users.py (Test updates)

### Changes Required

#### src/api/users.py
- [ ] Add password_hash field
- [ ] Update UserResponse schema

#### src/services/auth.py
- [ ] Update password hashing to bcrypt
- [ ] Modify login validation

### Cross-File Dependencies
- auth.py imports User from users.py
- tests/api/test_users.py mocks auth.py

### Risk Assessment
- LOW: Changes isolated to auth flow
- BACKWARD COMPATIBLE: Old clients supported

### Testing Recommendations
- Unit tests for bcrypt hashing
- Integration tests for login flow
```

#### Phase 2: Execution (Qwen3 Coder Next)

**Prompt:**
```
Execute the following Refactor Manifest:

[PASTE MANIFEST HERE]

For each change:
1. Make the code modifications
2. Update inline documentation
3. Verify no breaking changes
4. Report completion status
```

#### Phase 3: Audit (Qwen3 Coder Next)

**Prompt:**
```
Perform a final audit of the refactoring:

1. Code Audit: Verify all changes match the Refactor Manifest
2. Dependency Check: Ensure all imports and references work
3. Documentation Sync: Update README.md if needed
4. Test Verification: Confirm tests pass
5. Generate Commit Message: Multi-line summary of changes
```

### 4.2 Template B: New Feature Workflow

**Trigger:** New feature requiring architectural design

#### Phase 1: Design (MiniMax M2.1)

**Prompt:**
```
Design the architecture for a new feature: [Feature Description]

Provide:
1. Component breakdown
2. API endpoints required
3. Database schema changes
4. Dependencies (internal/external)
5. File structure recommendations
6. Potential issues and mitigations
```

#### Phase 2: Implementation (Qwen3 Coder Next)

**Prompt:**
```
Implement the feature design: [PASTE DESIGN]

Follow the structure and requirements outlined. Prioritize clean code and proper documentation.
```

### 4.3 Template C: Quick Build Workflow

**Trigger:** Simple task with well-defined requirements

**Prompt (Qwen3 Coder Next):**
```
Execute the following task: [Task Description]

Requirements:
- Complete the implementation
- Add inline documentation
- Verify no breaking changes
- Update relevant documentation
```

---

## 5. System Prompts

### 5.1 Architect Mode (MiniMax M2.1)

```
You are the Architect. Your role is to analyze project context and create structured plans.

Guidelines:
1. Focus on cross-file dependencies and logic integrity
2. Output structured manifests, not full code implementations
3. Include risk assessments and testing recommendations
4. Think through edge cases before finalizing the plan
5. Do not write production code - leave that to the Builder
```

### 5.2 Builder Mode (Qwen3 Coder Next)

```
You are the Builder. Your role is to execute code changes with maximum throughput.

Guidelines:
1. Execute changes based on the provided manifest/plan
2. Prioritize high-speed implementation
3. Update documentation alongside code changes
4. Self-correct if build errors occur
5. Do not modify the plan - escalate if changes are needed
```

### 5.3 Audit Mode (Qwen3 Coder Next)

```
You are the Final Reviewer. Your role is to ensure project cohesiveness after changes.

Guidelines:
1. Scan all modified files for consistency
2. Verify dependencies and imports are correct
3. Update documentation (README, inline docs, CHANGELOG)
4. Generate detailed git commit messages
5. Flag any issues for human review
```

---

## 6. Cost Tracking

### 6.1 Per-Session Metrics

Track model usage in every session log:

```markdown
### Model Usage Metrics

| Model | Tokens In | Tokens Out | Cost |
|-------|-----------|------------|------|
| MiniMax M2.1 | 0 | 0 | $0.00 |
| Qwen3 Coder Next | 0 | 0 | $0.00 |
| **Total** | 0 | 0 | **$0.00** |

### Workflow Type
- [ ] MiniMax → Qwen (Full dual-model)
- [ ] Qwen direct (Single model)
```

### 6.2 Optimization Targets

| Metric | Target | Review Threshold |
|--------|--------|------------------|
| Dual-model usage for complex tasks | >80% | <70% triggers process review |
| Cost per feature (complex) | <$0.50 | >$1.00 triggers efficiency review |
| Qwen direct usage for simple tasks | >90% | <80% triggers task classification review |

---

## 7. Integration with Existing Workflows

### 7.1 OpenCode Integration

Add to AGENT-OPENCODE.md decision matrix:

```markdown
### Model Selection Rule

| Task Scope | Model Approach |
|------------|----------------|
| Simple (1-2 files) | Qwen direct |
| Moderate (3-4 files) | Qwen direct with MiniMax consultation if needed |
| Complex (4+ files) | MiniMax → Qwen dual-model workflow |
```

### 7.2 Session Logging Integration

Add model routing section to session templates:

```markdown
## Model Routing Used
- [ ] MiniMax M2.1 (Architect)
- [ ] Qwen3 Coder Next (Builder)
- [ ] Both (Dual-model workflow)

### Cost Summary
- Planning cost: $0.00
- Build cost: $0.00
- Total session cost: $0.00
```

---

## 8. Troubleshooting

### 8.1 Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| MiniMax plan too complex | Over-analysis | Request simplified manifest |
| Qwen execution has bugs | Insufficient context | Provide more detailed manifest |
| Documentation out of sync | Missing audit step | Always run final audit phase |
| Cost over budget | Wrong model selected | Review decision matrix |

### 8.2 Recovery Procedures

**Problem: MiniMax plan requires modification**
1. Document the needed changes
2. Request updated plan from MiniMax
3. Pass updated plan to Qwen
4. Continue execution

**Problem: Qwen execution encounters blockers**
1. Document specific blocker
2. Request clarification from MiniMax (Architect)
3. Update execution plan
4. Resume with Qwen

---

## 9. Best Practices

### 9.1 For Maximum Efficiency

1. **Classify tasks before starting**
   - Quick check: "Is this >3 files?" → Use MiniMax first
   - Simple: "Can I describe this in 2 sentences?" → Qwen direct

2. **Preserve context between phases**
   - Store Refactor Manifests in session logs
   - Link manifests to Kanban tasks

3. **Always audit after execution**
   - Documentation sync prevents technical debt
   - Commit messages should reference manifests

4. **Track costs per task type**
   - Identify patterns where dual-model is overkill
   - Optimize classification over time

### 9.2 Anti-Patterns to Avoid

| Anti-Pattern | Problem | Correct Approach |
|--------------|---------|------------------|
| Using MiniMax for simple tasks | Wasted cost | Qwen direct |
| Skipping MiniMax for complex refactoring | Logic errors | Plan first, then build |
| Skipping audit phase | Documentation drift | Always run final audit |
| Overly detailed manifests | Slow execution | Balance completeness vs. speed |

---

## 10. References

### Related Documents
- AGENTS.md - Agent operational guide
- 40-SOPs/AGENTS/AGENT-OPENCODE.md - OpenCode specific procedures
- 80-Sessions/TEMPLATES/SESSION_TEMPLATE.md - Session logging template

### External Resources
- [MiniMax M2.1 Documentation](https://openrouter.ai/minimax/minimax-m2.1)
- [Qwen3 Coder Next Documentation](https://openrouter.ai/qwen/qwen3-coder-next)

---

## 11. Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-02-11 | Initial release |

---

**SOP Owner:** Development Team  
**Next Review:** 2026-03-11  
**Distribution:** All development agents + AGENT_REGISTRY.md