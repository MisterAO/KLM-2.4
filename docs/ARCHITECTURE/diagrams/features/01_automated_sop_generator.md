# Automated SOP Generator

## Description
AI-powered system that automatically generates and updates Standard Operating Procedures from code changes.

## Diagram

```mermaid
flowchart TB
    subgraph CodeChanges["💻 Code Changes"]
        C1["Git Commit"]
        C2["PR Merge"]
        C3["File Modification"]
    end

    subgraph Analysis["🔍 SOP Analysis"]
        A1["Extract Diff"]
        A2["Identify Affected Agents"]
        A3["Analyze Logic Changes"]
        A4["Determine SOP Impact"]
    end

    subgraph Generation["✍️ SOP Generation"]
        G1["Load Existing SOP"]
        G2["Generate Update Diff"]
        G3["Draft New Section"]
        G4["Version Bump"]
    end

    subgraph Review["👤 Human Review"]
        R1["Create PR"]
        R2["Notify Owner"]
        R3["Approve/Reject"]
        R4["Auto-Merge"]
    end

    subgraph Deployment["🚀 Deployment"]
        D1["Update Registry"]
        D2["Notify Team"]
        D3["Archive Old Version"]
    end

    CodeChanges --> Analysis
    Analysis --> Generation
    Generation --> Review
    Review --> Deployment
```

## How It Works

### 1. Detect Code Changes
- Monitor git commits
- Track PR merges
- Watch file modifications

### 2. Analyze Impact
- Extract code diffs
- Identify which agents are affected
- Analyze logic changes
- Determine SOP documentation needs

### 3. Generate Updates
- Load existing SOP document
- Generate diff between old and new
- Draft updated sections
- Automatically bump version numbers

### 4. Human Review
- Create GitHub PR with changes
- Notify SOP owner via Slack
- Owner reviews and approves/rejects
- Auto-merge on approval

### 5. Deploy
- Update SOP registry
- Notify team of changes
- Archive previous version
- Update agent training data

## Benefits

- **90% automation**: Most SOPs auto-generated
- **Always current**: Docs match code
- **Version controlled**: Git history of SOPs
- **Reviewed by humans**: Quality gate
- **Self-documenting**: Code becomes documentation

## Implementation

```python
# Example: Git hook triggers SOP generation
def on_commit(commit_hash):
    changes = extract_changes(commit_hash)
    affected_agents = analyze_impact(changes)
    
    for agent in affected_agents:
        sop = generate_sop_update(agent, changes)
        create_pr(sop, agent.owner)
```
