# AUTOMATED_SOP_GENERATOR.md

## **THE SYSTEM THAT DOCUMENTS ITSELF**

**SOP ID:** AUTO-GEN-001  
**Version:** 1.0.0  
**Classification:** CRITICAL - Prevents Project Explosion  
**Owner:** Project Manager Agent + AI Systems  
**Review Cycle:** Continuous (Self-Updating)

---

## 🎯 PURPOSE

Transform KhmerLyricsMastery from "I hope I documented that" into a **self-documenting, self-improving organism**. This SOP creates an AI system that:

1. **Generates SOPs** from workflow descriptions
2. **Updates SOPs** when code changes
3. **Validates SOPs** against actual implementation
4. **Suggests improvements** based on error patterns

**Why This Matters:**
- You've been "vibe coding" - this captures that vibe as structure
- Prevents knowledge loss when you're in "flow state"
- Creates institutional memory as you scale
- Enables AI agents to understand and execute autonomously

**Success Metrics:**
- 90% of SOPs auto-generated from code
- < 24 hours lag between code change and SOP update
- 100% SOP validation pass rate
- Zero "how does this work again?" moments

---

## 🏗️ ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                  INPUT SOURCES                                  │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐                │
│  │ Git Commits│  │ Code Files │  │ Error Logs │                │
│  │    📦      │  │    💻      │  │    📊      │                │
│  └────────────┘  └────────────┘  └────────────┘                │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              SOP GENERATION ENGINE                              │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  AI Pipeline (Claude 3.7 Sonnet + GPT-4)              │    │
│  │  ├─ Parse code changes                               │    │
│  │  ├─ Extract patterns                                 │    │
│  │  ├─ Generate SOP markdown                            │    │
│  │  └─ Validate against templates                       │    │
│  └────────────────────────────────────────────────────────┘    │
│  ┌────────────────────────────────────────────────────────┐    │
│  │  RAG Knowledge Base                                   │    │
│  │  ├─ Existing SOPs                                    │    │
│  │  ├─ Code patterns                                    │    │
│  │  └─ Best practices                                   │    │
│  └────────────────────────────────────────────────────────┘    │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│              OUTPUT & ACTIONS                                   │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐                │
│  │ New SOPs   │  │ Updated    │  │ Change     │                │
│  │ Created    │  │ SOPs       │  │ Alerts     │                │
│  │    📝      │  │    🔄      │  │    🔔      │                │
│  └────────────┘  └────────────┘  └────────────┘                │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📋 PREREQUISITES

### **Required**
- [ ] OpenAI API key (GPT-4 access)
- [ ] Anthropic API key (Claude 3.7 access)
- [ ] Git repository access
- [ ] Vector database (Pinecone or Supabase pgvector)
- [ ] Prefect/n8n for orchestration

### **Optional**
- [ ] GitHub/GitLab API integration
- [ ] Slack/Discord for notifications
- [ ] Confluence/Notion for publishing

### **Setup Time**
- **Initial Setup:** 3-4 hours
- **Per Workflow:** 5-10 minutes
- **Ongoing:** Fully automated

---

## 🚀 IMPLEMENTATION

### **Step 1: Setup Infrastructure**

#### **1.1 Install Dependencies**

```bash
# Create sop-generator directory
mkdir -p ~/sop-generator
cd ~/sop-generator

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install \
  openai \
  anthropic \
  langchain \
  langchain-openai \
  langchain-anthropic \
  pinecone-client \
  sentence-transformers \
  gitpython \
  pyyaml \
  markdown \
  pydantic \
  prefect

# Save requirements
pip freeze > requirements.txt
```

#### **1.2 Project Structure**

```
sop-generator/
├── config/
│   ├── settings.yaml
│   └── prompts/
│       ├── sop_generation.txt
│       ├── validation.txt
│       └── improvement.txt
├── src/
│   ├── __init__.py
│   ├── parsers/
│   │   ├── __init__.py
│   │   ├── git_parser.py
│   │   ├── code_parser.py
│   │   └── error_parser.py
│   ├── generators/
│   │   ├── __init__.py
│   │   ├── sop_generator.py
│   │   └── template_engine.py
│   ├── validators/
│   │   ├── __init__.py
│   │   ├── sop_validator.py
│   │   └── consistency_checker.py
│   ├── storage/
│   │   ├── __init__.py
│   │   ├── vector_store.py
│   │   └── sop_repository.py
│   └── agents/
│       ├── __init__.py
│       ├── pm_agent.py
│       └── guardian_agent.py
├── workflows/
│   ├── generate_sop.py
│   ├── update_sop.py
│   └── validate_all.py
├── tests/
│   └── test_generators.py
└── main.py
```

#### **1.3 Configuration**

**config/settings.yaml:**
```yaml
project:
  name: "KhmerLyricsMastery"
  repo_path: "/home/user/khmerlyricsmastery"
  sop_output_path: "/home/user/khmerlyricsmastery/sops"
  
ai:
  primary_model: "claude-3-7-sonnet-20241022"
  fallback_model: "gpt-4"
  temperature: 0.3
  max_tokens: 4000
  
embedding:
  model: "sentence-transformers/all-MiniLM-L6-v2"
  vector_store: "pinecone"  # or "supabase"
  
  pinecone:
    api_key: "${PINECONE_API_KEY}"
    environment: "us-east-1"
    index_name: "klm-sops"
    
  supabase:
    url: "${SUPABASE_URL}"
    key: "${SUPABASE_KEY}"
    table: "sop_embeddings"

generation:
  auto_generate_on_commit: true
  validate_before_save: true
  require_human_approval: false  # Set to true for production
  notification_channels:
    - slack
    - telegram
    
templates:
  standard_sections:
    - title
    - purpose
    - prerequisites
    - steps
    - validation
    - troubleshooting
    - version_history
```

### **Step 2: Core Components**

#### **2.1 Git Change Parser**

**src/parsers/git_parser.py:**
```python
"""Parse git commits and diffs to understand code changes."""
import git
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class CodeChange:
    """Represents a single code change."""
    commit_hash: str
    author: str
    date: datetime
    file_path: str
    change_type: str  # 'added', 'modified', 'deleted'
    diff_content: str
    commit_message: str
    affected_functions: List[str]
    complexity_score: float

class GitChangeParser:
    """Parse git repository for significant changes."""
    
    def __init__(self, repo_path: str):
        self.repo = git.Repo(repo_path)
        self.repo_path = Path(repo_path)
        
    def get_recent_changes(self, since_hours: int = 24) -> List[CodeChange]:
        """Get all changes since specified hours ago."""
        changes = []
        
        # Get commits in timeframe
        since = datetime.now() - timedelta(hours=since_hours)
        commits = list(self.repo.iter_commits(
            since=since.strftime('%Y-%m-%d %H:%M:%S')
        ))
        
        for commit in commits:
            # Skip merge commits
            if len(commit.parents) > 1:
                continue
                
            # Get diff
            if commit.parents:
                parent = commit.parents[0]
                diff = parent.diff(commit, create_patch=True)
            else:
                diff = commit.diff(git.NULL_TREE, create_patch=True)
            
            for diff_item in diff:
                if self._is_significant_change(diff_item):
                    change = self._parse_diff(diff_item, commit)
                    if change:
                        changes.append(change)
        
        return changes
    
    def _is_significant_change(self, diff_item) -> bool:
        """Determine if change warrants SOP update."""
        # Skip certain files
        skip_patterns = [
            r'\.pyc$',
            r'__pycache__',
            r'node_modules',
            r'\.git',
            r'\.env',
            r'\.lock$',
            r'Dockerfile',
            r'README'
        ]
        
        path = diff_item.a_path or diff_item.b_path
        
        for pattern in skip_patterns:
            if re.search(pattern, path):
                return False
        
        # Check change size
        if diff_item.line_change_count and diff_item.line_change_count < 5:
            return False
            
        return True
    
    def _parse_diff(self, diff_item, commit) -> Optional[CodeChange]:
        """Parse diff into structured change."""
        file_path = diff_item.b_path or diff_item.a_path
        
        # Extract functions/classes from diff
        affected_functions = self._extract_functions(diff_item.diff.decode('utf-8', errors='ignore'))
        
        # Calculate complexity
        complexity = self._calculate_complexity(diff_item.diff.decode('utf-8', errors='ignore'))
        
        return CodeChange(
            commit_hash=commit.hexsha,
            author=commit.author.name,
            date=datetime.fromtimestamp(commit.committed_date),
            file_path=file_path,
            change_type=self._get_change_type(diff_item),
            diff_content=diff_item.diff.decode('utf-8', errors='ignore'),
            commit_message=commit.message,
            affected_functions=affected_functions,
            complexity_score=complexity
        )
    
    def _extract_functions(self, diff_content: str) -> List[str]:
        """Extract function/class names from diff."""
        functions = []
        
        # Python patterns
        patterns = [
            r'def\s+(\w+)\s*\(',
            r'class\s+(\w+)\s*[\(:]?',
            r'async\s+def\s+(\w+)\s*\('
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, diff_content)
            functions.extend(matches)
        
        return list(set(functions))
    
    def _calculate_complexity(self, diff_content: str) -> float:
        """Calculate complexity score of change."""
        lines = diff_content.split('\n')
        
        # Factors:
        # - Lines changed
        # - Control structures (if, for, while, try)
        # - Function calls
        # - Exception handling
        
        score = len(lines) * 0.1
        
        control_structures = len(re.findall(r'\b(if|for|while|try|except|with)\b', diff_content))
        score += control_structures * 0.5
        
        function_calls = len(re.findall(r'\w+\([^)]*\)', diff_content))
        score += function_calls * 0.1
        
        return min(score, 10.0)  # Cap at 10
    
    def _get_change_type(self, diff_item) -> str:
        """Determine type of change."""
        if diff_item.new_file:
            return 'added'
        elif diff_item.deleted_file:
            return 'deleted'
        else:
            return 'modified'
    
    def detect_workflow_changes(self, changes: List[CodeChange]) -> Dict[str, List[CodeChange]]:
        """Group changes by workflow/pattern."""
        workflows = {}
        
        # Define workflow patterns
        patterns = {
            'audio_processing': r'(audio|sound|music|ffmpeg|pydub)',
            'video_generation': r'(video|render|ffmpeg|moviepy|cover)',
            'payment': r'(stripe|payment|billing|subscription)',
            'authentication': r'(auth|login|session|jwt|oauth)',
            'database': r'(database|query|migration|supabase|sql)',
            'api': r'(api|endpoint|route|fastapi|flask)',
            'deployment': r'(deploy|docker|kubernetes|ci/cd)',
            'monitoring': r'(monitor|log|metric|alert|datadog)'
        }
        
        for change in changes:
            content = f"{change.file_path} {change.commit_message} {change.diff_content}".lower()
            
            for workflow, pattern in patterns.items():
                if re.search(pattern, content):
                    if workflow not in workflows:
                        workflows[workflow] = []
                    workflows[workflow].append(change)
                    break
            else:
                if 'other' not in workflows:
                    workflows['other'] = []
                workflows['other'].append(change)
        
        return workflows
```

#### **2.2 SOP Generator Agent**

**src/generators/sop_generator.py:**
```python
"""AI-powered SOP generation using Claude and GPT-4."""
import os
from typing import Dict, List, Optional
import anthropic
import openai
from jinja2 import Template
import yaml

class SOPGenerator:
    """Generate SOPs from code changes and descriptions."""
    
    def __init__(self):
        self.claude = anthropic.Anthropic(api_key=os.getenv('ANTHROPIC_API_KEY'))
        self.openai = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        # Load prompt templates
        with open('config/prompts/sop_generation.txt', 'r') as f:
            self.generation_prompt = f.read()
            
        with open('config/prompts/validation.txt', 'r') as f:
            self.validation_prompt = f.read()
    
    def generate_from_changes(self, changes: List[CodeChange], existing_sop: Optional[str] = None) -> Dict:
        """Generate SOP from code changes."""
        
        # Build context
        context = self._build_context(changes, existing_sop)
        
        # Generate with Claude (primary)
        claude_response = self._generate_with_claude(context)
        
        # Validate with GPT-4 (secondary check)
        validation = self._validate_with_gpt4(claude_response, context)
        
        if validation['is_valid']:
            return {
                'sop_content': claude_response,
                'metadata': self._extract_metadata(claude_response),
                'validation': validation,
                'confidence': validation['confidence']
            }
        else:
            # Retry with feedback
            improved = self._improve_with_feedback(claude_response, validation['feedback'])
            return {
                'sop_content': improved,
                'metadata': self._extract_metadata(improved),
                'validation': self._validate_with_gpt4(improved, context),
                'confidence': 0.8
            }
    
    def generate_from_description(self, description: str, workflow_type: str) -> Dict:
        """Generate SOP from natural language description."""
        
        prompt = f"""
You are an expert technical writer creating a Standard Operating Procedure (SOP).

WORKFLOW TYPE: {workflow_type}

DESCRIPTION:
{description}

Generate a complete, production-ready SOP following this exact format:

```markdown
# SOP_TITLE.md

## **SOP Tagline**

**SOP ID:** [Generate unique ID based on type]  
**Version:** 1.0.0  
**Classification:** [STANDARD|CRITICAL]  
**Owner:** [Appropriate Agent]  
**Review Cycle:** [Monthly|Quarterly]

---

## 🎯 PURPOSE

[Clear 2-3 sentence description of what this SOP accomplishes]

**Success Metrics:**
- [Specific, measurable metric 1]
- [Specific, measurable metric 2]
- [Specific, measurable metric 3]

---

## 🏗️ ARCHITECTURE

[Include mermaid diagram if applicable]

---

## 📋 PREREQUISITES

### **Required**
- [ ] Prerequisite 1
- [ ] Prerequisite 2
- [ ] Prerequisite 3

### **Estimated Time**
- Setup: X hours
- Execution: Y minutes
- Maintenance: Z hours/month

---

## 🚀 STEP-BY-STEP PROCEDURE

### **Step 1: [Action Name]**

#### **1.1 [Sub-action]**
```bash
# Code/commands here
```

**Validation:**
```bash
# How to verify this step worked
```

### **Step 2: [Action Name]**
...

---

## ⚠️ TROUBLESHOOTING

| Issue | Cause | Solution |
|-------|-------|----------|
| Problem 1 | Why it happens | How to fix |

---

## ✅ VALIDATION CHECKLIST

- [ ] All steps completed
- [ ] All tests passing
- [ ] Documentation updated
- [ ] Team notified

---

## 📝 VERSION HISTORY

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | YYYY-MM-DD | AI Generator | Initial creation |
```

Generate the complete SOP now:
"""
        
        response = self.claude.messages.create(
            model="claude-3-7-sonnet-20241022",
            max_tokens=4000,
            temperature=0.3,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return {
            'sop_content': response.content[0].text,
            'metadata': self._extract_metadata(response.content[0].text),
            'source': 'description'
        }
    
    def _build_context(self, changes: List[CodeChange], existing_sop: Optional[str]) -> str:
        """Build rich context for AI generation."""
        context_parts = []
        
        # Add existing SOP if updating
        if existing_sop:
            context_parts.append(f"EXISTING SOP:\n{existing_sop}\n\n")
            context_parts.append("UPDATE INSTRUCTIONS: Update the above SOP to reflect these changes:\n")
        else:
            context_parts.append("CREATE NEW SOP for the following changes:\n")
        
        # Add change summaries
        for i, change in enumerate(changes, 1):
            context_parts.append(f"\n--- CHANGE {i} ---\n")
            context_parts.append(f"File: {change.file_path}\n")
            context_parts.append(f"Type: {change.change_type}\n")
            context_parts.append(f"Author: {change.author}\n")
            context_parts.append(f"Commit: {change.commit_message}\n")
            context_parts.append(f"Functions: {', '.join(change.affected_functions)}\n")
            context_parts.append(f"Complexity: {change.complexity_score}/10\n")
            context_parts.append(f"Diff:\n{change.diff_content[:2000]}...\n")
        
        return '\n'.join(context_parts)
    
    def _generate_with_claude(self, context: str) -> str:
        """Generate SOP using Claude."""
        
        full_prompt = self.generation_prompt + "\n\n" + context
        
        response = self.claude.messages.create(
            model="claude-3-7-sonnet-20241022",
            max_tokens=4000,
            temperature=0.3,
            messages=[{"role": "user", "content": full_prompt}]
        )
        
        return response.content[0].text
    
    def _validate_with_gpt4(self, sop_content: str, context: str) -> Dict:
        """Validate SOP quality using GPT-4."""
        
        validation_prompt = f"""
Validate this SOP for quality and completeness. Rate 0-10 on each criterion:

SOP CONTENT:
{sop_content[:3000]}

CONTEXT:
{context[:1000]}

CRITERIA:
1. Completeness - All necessary steps included?
2. Clarity - Easy to understand and follow?
3. Accuracy - Technically correct?
4. Formatting - Follows standard template?
5. Validation - Includes verification steps?
6. Troubleshooting - Common issues covered?

Return JSON:
{{
    "is_valid": bool,
    "confidence": float (0-1),
    "scores": {{
        "completeness": int,
        "clarity": int,
        "accuracy": int,
        "formatting": int,
        "validation": int,
        "troubleshooting": int
    }},
    "feedback": "specific improvements needed"
}}
"""
        
        response = self.openai.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": validation_prompt}],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        
        import json
        return json.loads(response.choices[0].message.content)
    
    def _improve_with_feedback(self, sop_content: str, feedback: str) -> str:
        """Improve SOP based on validation feedback."""
        
        improvement_prompt = f"""
Improve this SOP based on the feedback:

CURRENT SOP:
{sop_content}

FEEDBACK:
{feedback}

Return the improved SOP:
"""
        
        response = self.claude.messages.create(
            model="claude-3-7-sonnet-20241022",
            max_tokens=4000,
            temperature=0.3,
            messages=[{"role": "user", "content": improvement_prompt}]
        )
        
        return response.content[0].text
    
    def _extract_metadata(self, sop_content: str) -> Dict:
        """Extract metadata from generated SOP."""
        metadata = {}
        
        # Extract SOP ID
        id_match = re.search(r'\*\*SOP ID:\*\*\s*(.+?)(?:\s+\*\*|$)', sop_content)
        if id_match:
            metadata['sop_id'] = id_match.group(1).strip()
        
        # Extract version
        version_match = re.search(r'\*\*Version:\*\*\s*(.+?)(?:\s+\*\*|$)', sop_content)
        if version_match:
            metadata['version'] = version_match.group(1).strip()
        
        # Extract owner
        owner_match = re.search(r'\*\*Owner:\*\*\s*(.+?)(?:\s+\*\*|$)', sop_content)
        if owner_match:
            metadata['owner'] = owner_match.group(1).strip()
        
        # Extract classification
        class_match = re.search(r'\*\*Classification:\*\*\s*(.+?)(?:\s+\*\*|$)', sop_content)
        if class_match:
            metadata['classification'] = class_match.group(1).strip()
        
        # Extract title
        title_match = re.search(r'^#\s+(.+?)\s*$', sop_content, re.MULTILINE)
        if title_match:
            metadata['title'] = title_match.group(1).strip()
        
        return metadata
```

#### **2.3 Prompt Templates**

**config/prompts/sop_generation.txt:**
```
You are an expert SOP (Standard Operating Procedure) writer for KhmerLyricsMastery, an AI-native cultural platform.

Your task: Generate or update a comprehensive SOP based on code changes.

## SOP STRUCTURE REQUIREMENTS:

Every SOP MUST include:
1. **Header with metadata** (SOP ID, Version, Owner, etc.)
2. **Purpose section** (Why this exists, success metrics)
3. **Architecture diagram** (Mermaid format if applicable)
4. **Prerequisites** (What you need before starting)
5. **Step-by-step procedure** (Numbered, with sub-steps)
6. **Validation steps** (How to verify success)
7. **Troubleshooting table** (Common issues & solutions)
8. **Validation checklist** (Before marking complete)
9. **Version history** (Changes over time)

## WRITING STYLE:

- Be SPECIFIC: Include exact commands, file paths, values
- Be COMPLETE: Don't skip "obvious" steps
- Be VALIDATABLE: Every step needs a verification method
- Use emojis for visual scanning 🎯 🚀 ⚠️ ✅ 📊
- Include estimated times for each step
- Provide copy-paste ready code blocks

## AGENT CONTEXT:

KhmerLyricsMastery uses a 7-agent system:
- Project Manager: Orchestration
- Scout: Research & analysis
- CFO: Financial management
- Linguist: Cultural content
- Producer: Audio/video creation
- Technician: Infrastructure
- Guardian: Security & QA
- Vocal Coach: Language tutoring

Reference the appropriate agent as "owner" based on the workflow type.

## CODE PATTERNS:

When referencing code:
- Show file paths relative to project root
- Include language identifiers in code blocks
- Highlight changed lines with comments
- Provide before/after examples for updates

Now generate the SOP:
```

### **Step 3: Automation Workflows**

#### **3.1 Auto-Generate on Git Commit**

**workflows/generate_sop.py:**
```python
"""Prefect workflow for automatic SOP generation on commits."""
from prefect import flow, task
from prefect.tasks import task_input_hash
from datetime import timedelta
import subprocess

from src.parsers.git_parser import GitChangeParser
from src.generators.sop_generator import SOPGenerator
from src.storage.vector_store import VectorStore
from src.storage.sop_repository import SOPRepository

@task(cache_key_fn=task_input_hash, cache_expiration=timedelta(minutes=10))
def parse_recent_changes(repo_path: str, hours: int = 24):
    """Parse git changes from last N hours."""
    parser = GitChangeParser(repo_path)
    changes = parser.get_recent_changes(hours)
    return changes

@task
def group_changes_by_workflow(changes):
    """Group changes into workflow buckets."""
    parser = GitChangeParser('')
    return parser.detect_workflow_changes(changes)

@task
def generate_or_update_sop(workflow_type: str, changes, existing_sop=None):
    """Generate new SOP or update existing."""
    generator = SOPGenerator()
    
    if existing_sop:
        result = generator.generate_from_changes(changes, existing_sop)
        action = "updated"
    else:
        result = generator.generate_from_changes(changes)
        action = "created"
    
    return {
        'workflow_type': workflow_type,
        'action': action,
        'sop': result
    }

@task
def save_sop_to_repository(sop_result, output_path: str):
    """Save generated SOP to repository."""
    repo = SOPRepository(output_path)
    
    sop_id = sop_result['sop']['metadata'].get('sop_id', f"AUTO-{sop_result['workflow_type'].upper()}")
    
    filepath = repo.save_sop(
        sop_id=sop_id,
        content=sop_result['sop']['sop_content'],
        metadata=sop_result['sop']['metadata']
    )
    
    return filepath

@task
def update_vector_store(sop_content: str, metadata: dict):
    """Update vector store with new SOP."""
    store = VectorStore()
    store.upsert_sop(
        sop_id=metadata['sop_id'],
        content=sop_content,
        metadata=metadata
    )

@task
def notify_team(sop_result: dict, filepath: str):
    """Send notification about SOP changes."""
    import requests
    
    message = f"""
📝 **New SOP Generated**

Workflow: {sop_result['workflow_type']}
Action: {sop_result['action']}
File: {filepath}
Confidence: {sop_result['sop'].get('confidence', 'N/A')}

Review and approve before deployment.
    """
    
    # Send to Slack
    slack_webhook = os.getenv('SLACK_WEBHOOK_URL')
    if slack_webhook:
        requests.post(slack_webhook, json={"text": message})
    
    # Send to Telegram
    telegram_token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    if telegram_token and chat_id:
        requests.post(
            f"https://api.telegram.org/bot{telegram_token}/sendMessage",
            json={"chat_id": chat_id, "text": message}
        )

@flow(name="Auto-Generate SOP on Commit")
def auto_generate_sop_flow(repo_path: str, hours: int = 24):
    """Main flow for automatic SOP generation."""
    
    # Step 1: Parse changes
    changes = parse_recent_changes(repo_path, hours)
    
    if not changes:
        print("No significant changes detected")
        return
    
    # Step 2: Group by workflow
    workflows = group_changes_by_workflow(changes)
    
    # Step 3: Generate/update SOP for each workflow
    for workflow_type, workflow_changes in workflows.items():
        # Check if SOP already exists
        repo = SOPRepository(f"{repo_path}/sops")
        existing_sop = repo.get_sop_by_workflow(workflow_type)
        
        # Generate or update
        result = generate_or_update_sop(workflow_type, workflow_changes, existing_sop)
        
        # Step 4: Save to repository
        output_path = f"{repo_path}/sops/workflows"
        filepath = save_sop_to_repository(result, output_path)
        
        # Step 5: Update vector store
        update_vector_store(result['sop']['sop_content'], result['sop']['metadata'])
        
        # Step 6: Notify team
        notify_team(result, filepath)
        
        print(f"✅ Generated SOP for {workflow_type}: {filepath}")

# Git hook integration
def install_git_hook(repo_path: str):
    """Install post-commit hook for auto-generation."""
    hook_path = f"{repo_path}/.git/hooks/post-commit"
    
    hook_content = """#!/bin/bash
# Auto-generate SOP on commit
cd {}
python3 ~/sop-generator/workflows/generate_sop.py --auto
""".format(repo_path)
    
    with open(hook_path, 'w') as f:
        f.write(hook_content)
    
    os.chmod(hook_path, 0o755)
    print(f"✅ Installed git hook at {hook_path}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', default='.')
    parser.add_argument('--hours', type=int, default=24)
    parser.add_argument('--install-hook', action='store_true')
    args = parser.parse_args()
    
    if args.install_hook:
        install_git_hook(args.repo)
    else:
        auto_generate_sop_flow(args.repo, args.hours)
```

#### **3.2 Interactive SOP Generator CLI**

**src/cli/generate_sop_cli.py:**
```python
"""Interactive CLI for generating SOPs from descriptions."""
import click
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from src.generators.sop_generator import SOPGenerator

console = Console()

@click.command()
@click.option('--workflow', prompt='Workflow type', 
              type=click.Choice(['audio_processing', 'video_generation', 'payment', 
                               'authentication', 'deployment', 'monitoring', 'custom']))
@click.option('--description', prompt='Describe the workflow',
              help='Natural language description of what needs to be documented')
@click.option('--output', '-o', default=None, help='Output file path')
@click.option('--interactive', '-i', is_flag=True, help='Interactive refinement')
def generate_sop(workflow, description, output, interactive):
    """Generate SOP from natural language description."""
    
    console.print(Panel.fit(
        "🤖 [bold blue]AI SOP Generator[/bold blue]\n"
        "Transforming your description into a production-ready SOP...",
        title="KhmerLyricsMastery",
        border_style="blue"
    ))
    
    # Generate SOP
    generator = SOPGenerator()
    
    with console.status("[bold green]Analyzing description..."):
        result = generator.generate_from_description(description, workflow)
    
    # Display result
    console.print("\n[bold green]✅ SOP Generated![/bold green]\n")
    
    if interactive:
        # Interactive refinement loop
        while True:
            console.print(Markdown(result['sop_content']))
            
            feedback = click.prompt(
                "\nEnter feedback for refinement (or 'save' to save, 'exit' to cancel)",
                default="save"
            )
            
            if feedback.lower() == 'save':
                break
            elif feedback.lower() == 'exit':
                console.print("[yellow]Cancelled[/yellow]")
                return
            else:
                with console.status("[bold green]Refining..."):
                    result = generator.refine_sop(result['sop_content'], feedback)
    else:
        console.print(Markdown(result['sop_content']))
    
    # Save to file
    if not output:
        sop_id = result['metadata'].get('sop_id', f'AUTO-{workflow.upper()}')
        output = f"sops/workflows/{sop_id}.md"
    
    with open(output, 'w') as f:
        f.write(result['sop_content'])
    
    console.print(f"\n[bold green]💾 Saved to:[/bold green] {output}")
    console.print(f"[bold blue]SOP ID:[/bold blue] {result['metadata']['sop_id']}")
    console.print(f"[bold blue]Version:[/bold blue] {result['metadata']['version']}")
    console.print(f"[bold blue]Owner:[/bold blue] {result['metadata']['owner']}")

if __name__ == '__main__':
    generate_sop()
```

### **Step 4: Validation & Quality Assurance**

#### **4.1 SOP Validator**

**src/validators/sop_validator.py:**
```python
"""Validate SOPs for completeness and accuracy."""
import re
from typing import List, Dict, Tuple
import markdown
from bs4 import BeautifulSoup

class SOPValidator:
    """Validate SOP structure and content."""
    
    REQUIRED_SECTIONS = [
        ('title', r'^#\s+.+$', 'Title heading'),
        ('purpose', r'##\s+.*(?:PURPOSE|purpose).*', 'Purpose section'),
        ('prerequisites', r'##\s+.*(?:PREREQUISITES|prerequisites).*', 'Prerequisites section'),
        ('steps', r'##\s+.*(?:STEP|step|procedure).*', 'Steps section'),
        ('validation', r'(?:##\s+.*(?:VALIDATION|validation).*|Validation:|Verify:)', 'Validation steps'),
        ('troubleshooting', r'##\s+.*(?:TROUBLESHOOTING|troubleshooting).*', 'Troubleshooting section'),
    ]
    
    def __init__(self):
        self.errors = []
        self.warnings = []
    
    def validate_sop(self, sop_content: str) -> Dict:
        """Comprehensive SOP validation."""
        self.errors = []
        self.warnings = []
        
        checks = [
            self._check_structure,
            self._check_metadata,
            self._check_code_blocks,
            self._check_validation_steps,
            self._check_links,
            self._check_completeness
        ]
        
        for check in checks:
            check(sop_content)
        
        return {
            'is_valid': len(self.errors) == 0,
            'errors': self.errors,
            'warnings': self.warnings,
            'score': self._calculate_score()
        }
    
    def _check_structure(self, content: str):
        """Check required sections exist."""
        for section_name, pattern, description in self.REQUIRED_SECTIONS:
            if not re.search(pattern, content, re.MULTILINE | re.IGNORECASE):
                self.errors.append(f"Missing required section: {description}")
    
    def _check_metadata(self, content: str):
        """Check metadata fields."""
        required_fields = [
            (r'\*\*SOP ID:\*\*\s*(.+?)(?:\s+\*\*|$)', 'SOP ID'),
            (r'\*\*Version:\*\*\s*(.+?)(?:\s+\*\*|$)', 'Version'),
            (r'\*\*Owner:\*\*\s*(.+?)(?:\s+\*\*|$)', 'Owner'),
            (r'\*\*Classification:\*\*\s*(.+?)(?:\s+\*\*|$)', 'Classification'),
        ]
        
        for pattern, field_name in required_fields:
            if not re.search(pattern, content):
                self.errors.append(f"Missing metadata field: {field_name}")
    
    def _check_code_blocks(self, content: str):
        """Check code blocks have language identifiers."""
        code_blocks = re.findall(r'```(\w+)?\n', content)
        
        for block in code_blocks:
            if not block:
                self.warnings.append("Code block missing language identifier")
    
    def _check_validation_steps(self, content: str):
        """Check validation steps are present."""
        # Count validation indicators
        validation_indicators = len(re.findall(
            r'(?:Validation|Verify|Check|Test|Expected).*:', 
            content, 
            re.IGNORECASE
        ))
        
        if validation_indicators < 3:
            self.warnings.append(f"Only {validation_indicators} validation steps found (recommend 3+)")
    
    def _check_links(self, content: str):
        """Check internal links are valid."""
        # Find markdown links
        links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', content)
        
        for text, url in links:
            if url.startswith('./') or url.startswith('../'):
                # Check relative links
                if not self._check_relative_link(url):
                    self.warnings.append(f"Potentially broken link: {url}")
    
    def _check_completeness(self, content: str):
        """Check for common incompleteness issues."""
        
        # Check for placeholder text
        placeholders = ['TODO', 'FIXME', 'XXX', '[Insert', '[Add', '[Describe']
        for placeholder in placeholders:
            if placeholder in content:
                self.errors.append(f"Found placeholder text: {placeholder}")
        
        # Check for empty sections
        if re.search(r'##\s+\w+\s*\n\s*##', content):
            self.warnings.append("Potentially empty section detected")
        
        # Check minimum length
        if len(content) < 1000:
            self.warnings.append("SOP seems short (< 1000 chars)")
    
    def _check_relative_link(self, url: str) -> bool:
        """Check if relative link is valid."""
        # Simplified check - in practice, resolve against repo
        return not url.endswith('.md') or len(url) > 3
    
    def _calculate_score(self) -> float:
        """Calculate quality score."""
        base_score = 100
        base_score -= len(self.errors) * 10
        base_score -= len(self.warnings) * 2
        return max(0, min(100, base_score))
    
    def validate_against_code(self, sop_content: str, code_path: str) -> Dict:
        """Validate SOP accurately reflects code."""
        inconsistencies = []
        
        # Extract commands from SOP
        commands = re.findall(r'```bash\n(.+?)\n```', sop_content, re.DOTALL)
        
        # Check if commands match actual scripts
        # This is simplified - full implementation would parse actual code
        
        return {
            'inconsistencies': inconsistencies,
            'is_accurate': len(inconsistencies) == 0
        }

# CLI for validation
@click.command()
@click.argument('sop_file')
def validate_sop_file(sop_file):
    """Validate an SOP file."""
    with open(sop_file, 'r') as f:
        content = f.read()
    
    validator = SOPValidator()
    result = validator.validate_sop(content)
    
    console = Console()
    
    if result['is_valid']:
        console.print(f"[bold green]✅ SOP is valid (Score: {result['score']}/100)[/bold green]")
    else:
        console.print(f"[bold red]❌ SOP has errors (Score: {result['score']}/100)[/bold red]")
    
    if result['errors']:
        console.print("\n[bold red]Errors:[/bold red]")
        for error in result['errors']:
            console.print(f"  ❌ {error}")
    
    if result['warnings']:
        console.print("\n[bold yellow]Warnings:[/bold yellow]")
        for warning in result['warnings']:
            console.print(f"  ⚠️  {warning}")

if __name__ == '__main__':
    validate_sop_file()
```

---

## 🎯 USAGE EXAMPLES

### **Example 1: Generate from Description**

```bash
# Interactive generation
python -m src.cli.generate_sop_cli

? Workflow type: audio_processing
? Describe the workflow: 
I need to process audio files for the K-Pop cover generator. 
It should take a YouTube URL, extract audio using yt-dlp, 
normalize volume with ffmpeg, separate vocals using Demucs, 
and store in Supabase storage. Handle errors if video is unavailable
or audio extraction fails.

# Output: SOP_02_PRODUCE_AUDIO.md generated automatically
```

### **Example 2: Auto-Generate on Commit**

```bash
# Install git hook
python workflows/generate_sop.py --install-hook

# Make code changes
git add .
git commit -m "feat: Add vocal separation to audio pipeline"

# Automatically generates SOP update with:
# - New vocal separation section
# - Updated code examples
# - New troubleshooting for Demucs failures
# - Version bump
```

### **Example 3: Validate Existing SOP**

```bash
python -m src.validators.sop_validator sops/workflows/SOP_01_INGEST_SONG.md

✅ SOP is valid (Score: 95/100)

Warnings:
  ⚠️  Code block missing language identifier (line 45)
  ⚠️  SOP seems short (< 1000 chars) - consider adding more examples
```

---

## 🔄 INTEGRATION WITH MARS

### **Agent Responsibilities**

**Project Manager Agent:**
- Triggers SOP generation on workflow changes
- Reviews and approves AI-generated SOPs
- Maintains SOP versioning

**Guardian Agent:**
- Validates SOPs for security compliance
- Ensures validation steps are adequate
- Checks for security best practices

**Technician Agent:**
- Validates technical accuracy
- Tests commands in SOPs
- Updates code references

### **Workflow Integration**

```
Code Change Detected
         ↓
┌─────────────────┐
│  Git Hook       │
│  (post-commit)  │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Parse Changes  │
│  (Git Parser)   │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Group by       │
│  Workflow       │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Generate SOP   │
│  (Claude 3.7)   │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Validate       │
│  (GPT-4)        │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Guardian       │
│  Review         │
└────────┬────────┘
         ↓
┌─────────────────┐
│  PM Approval    │
│  (Optional)     │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Commit to      │
│  Repository     │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Update         │
│  Vector Store   │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Notify Team    │
│  (Slack/Telegram)│
└─────────────────┘
```

---

## 📊 SUCCESS METRICS DASHBOARD

### **Track These KPIs**

```yaml
# metrics.yaml
sop_generation:
  automation_rate: 90%  # % of SOPs auto-generated
  generation_time: < 5 min  # Time from commit to SOP
  validation_pass_rate: 95%  # % passing quality checks
  
quality:
  average_score: > 90/100  # Validation score
  error_rate: < 5%  # SOPs with errors
  completeness: > 95%  # Required sections present
  
adoption:
  sop_freshness: < 24 hours  # Max time since update
  team_references: > 10/week  # Times SOPs are consulted
  manual_interventions: < 10%  # % requiring human edit
```

---

## 🎓 BEST PRACTICES

### **For Users**

1. **Write Clear Commit Messages**
   ```bash
   # Good
   git commit -m "feat: Add vocal separation using Demucs
   - Extract vocals from mixed audio
   - Store separate tracks in Supabase
   - Handle Demucs OOM errors with retry"
   
   # Bad
   git commit -m "audio stuff"
   ```

2. **Review Generated SOPs**
   - AI is good, but not perfect
   - Check for domain-specific details
   - Verify all commands work

3. **Provide Feedback**
   - Use interactive mode for complex workflows
   - Refine descriptions for better results

### **For Maintenance**

1. **Keep Prompts Updated**
   - Update templates as patterns emerge
   - Add new workflow types
   - Refine based on error patterns

2. **Monitor Quality**
   - Track validation scores
   - Review failed generations
   - Continuously improve

3. **Version Control**
   - Tag SOP generator versions
   - Rollback if issues
   - A/B test prompt changes

---

## 🚀 NEXT STEPS

### **Immediate Actions**

1. [ ] Install dependencies and setup
2. [ ] Configure API keys in `.env`
3. [ ] Run first test generation
4. [ ] Install git hook
5. [ ] Generate SOP for current workflow

### **This Week**

1. [ ] Train team on usage
2. [ ] Create templates for common patterns
3. [ ] Setup monitoring dashboard
4. [ ] Document custom workflows

### **This Month**

1. [ ] Achieve 90% automation rate
2. [ ] Integrate with CI/CD pipeline
3. [ ] Add support for diagrams (Mermaid)
4. [ ] Build web interface for non-technical users

---

## 🔗 RELATED SOPs

- SOP_01_INGEST_SONG.md - Example auto-generated workflow
- 00_MARS_ARCHITECTURE.md - Agent system overview
- SELF_HEALING_WORKFLOWS.md - Error prediction and recovery
- CI_CD_PIPELINE.md - Automated deployment (triggers this)

---

**Your project will now document itself. You'll never lose another "vibe" again.** 🎯
