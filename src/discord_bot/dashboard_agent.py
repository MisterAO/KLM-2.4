"""
KLM V2 Dashboard Agent - Command Hub & Server Builder
AGT-010 - The Dashboard Agent serves as the main coordination hub
"""

import os
import json
import asyncio
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, List
from dataclasses import dataclass, asdict


@dataclass
class AgentFeedback:
    """Feedback entry for agent responses"""

    feedback_id: str
    agent_name: str
    user_id: str
    original_message: str
    agent_response: str
    rating: int  # 1-5
    feedback_text: Optional[str]
    timestamp: str
    tags: List[str]


@dataclass
class TaskAssignment:
    """Task assignment record"""

    task_id: str
    agent_name: str
    task_description: str
    assigned_by: str
    status: str  # pending, in_progress, completed, failed
    created_at: str
    completed_at: Optional[str]
    result: Optional[str]


class DashboardAgent:
    """
    Dashboard Agent (AGT-010) - Command Hub for KLM V2

    Responsibilities:
    - Server building assistance
    - Agent coordination and task routing
    - Feedback collection and analysis
    - Metrics tracking and reporting
    - Dashboard command processing
    """

    AGENT_ID = "AGT-010"
    NAME = "Dashboard"
    ROLE = "Command Hub & Server Builder"

    def __init__(self, project_root: Optional[Path] = None):
        self.project_root = project_root or Path(__file__).parent.parent.parent
        self.data_dir = self.project_root / "90-Project-Board" / "DASHBOARD_DATA"
        self.data_dir.mkdir(parents=True, exist_ok=True)

        # Data files
        self.feedback_file = self.data_dir / "agent_feedback.json"
        self.tasks_file = self.data_dir / "task_assignments.json"
        self.metrics_file = self.data_dir / "metrics.json"
        self.server_configs_file = self.data_dir / "server_configs.json"

        # Initialize data stores
        self._init_data_files()

        # Agent registry
        self.agent_registry = {
            "opencode": {
                "id": "AGT-002",
                "role": "Lead Engineer",
                "emoji": "💻",
                "status": "active",
            },
            "molt": {
                "id": "AGT-001",
                "role": "Production Manager",
                "emoji": "🎵",
                "status": "active",
            },
            "creative": {
                "id": "AGT-009",
                "role": "Creative Director",
                "emoji": "🎨",
                "status": "active",
            },
            "bizdev": {
                "id": "AGT-008",
                "role": "Business Manager",
                "emoji": "📈",
                "status": "active",
            },
            "historian": {
                "id": "AGT-005",
                "role": "Documentation",
                "emoji": "📚",
                "status": "active",
            },
            "dashboard": {
                "id": "AGT-010",
                "role": "Command Hub",
                "emoji": "🎛️",
                "status": "active",
            },
        }

    def _init_data_files(self):
        """Initialize JSON data files if they don't exist"""
        files_defaults = {
            self.feedback_file: [],
            self.tasks_file: [],
            self.metrics_file: {
                "total_interactions": 0,
                "feedback_count": 0,
                "avg_rating": 0.0,
            },
            self.server_configs_file: {},
        }

        for file_path, default_data in files_defaults.items():
            if not file_path.exists():
                with open(file_path, "w") as f:
                    json.dump(default_data, f, indent=2)

    # ============ SERVER BUILDING ASSISTANCE ============

    def get_server_build_guide(self) -> str:
        """Return comprehensive Discord server building guide"""
        return """🎛️ **KLM V2 Discord Server Building Guide**

**Phase 1: Basic Setup**
1. Create server categories:
   - 📋 INFORMATION (rules, announcements, welcome)
   - 💬 GENERAL CHAT (general, introductions, off-topic)
   - 🤖 AGENT HQ (dedicated agent channels)
   - 🛠️ DEVELOPMENT (dev-chat, code-reviews)
   - 📊 PROJECT MANAGEMENT (kanban, sprint-planning)

2. Set up essential channels:
   - #👋-welcome (auto-role, bot welcome)
   - #📜-rules (server guidelines)
   - #📢-announcements (admin only)
   - #💬-general (open chat)
   - #🔗-handoffs (agent coordination)
   - #🎫-support (user requests)

**Phase 2: Agent Channels**
Create dedicated channels for each agent:
- #💻-opencode (Lead Engineer)
- #🎵-molt (Production Manager)  
- #🎨-creative (Creative Director)
- #📈-bizdev (Business Manager)
- #📚-historian (Documentation)
- #🎛️-dashboard (Command Hub)

**Phase 3: Role Configuration**
Create these roles:
- 🤖 Agent Bots (for bot accounts)
- 👑 Admin (full permissions)
- 🛠️ Developer (code access)
- 🎵 Content Creator (music/art)
- 📊 Manager (project oversight)
- 👁️ Observer (read-only)

**Phase 4: Bot Integration**
1. Invite the KLM V2 bot to your server
2. Set up webhook integrations
3. Configure permissions per channel
4. Test agent commands: `!dashboard status`

**Phase 5: Feedback System**
- Enable reactions for quick feedback
- Set up #⭐-feedback channel
- Configure feedback webhooks

Use `!dashboard setup [phase]` for detailed phase instructions!"""

    def get_phase_details(self, phase: int) -> str:
        """Get detailed instructions for a specific setup phase"""
        phases = {
            1: self._get_phase_1_details(),
            2: self._get_phase_2_details(),
            3: self._get_phase_3_details(),
            4: self._get_phase_4_details(),
            5: self._get_phase_5_details(),
        }
        return phases.get(phase, "Invalid phase. Use phases 1-5.")

    def _get_phase_1_details(self) -> str:
        return """**Phase 1: Basic Server Structure**

**Categories to Create:**
```
📋 INFORMATION
  ├─ #👋-welcome
  ├─ #📜-rules  
  ├─ #📢-announcements
  └─ #📌-resources

💬 GENERAL CHAT
  ├─ #💬-general
  ├─ #🎉-introductions
  └─ #😄-off-topic

🤖 AGENT HQ
  ├─ #🔗-handoffs
  ├─ #🎫-agent-requests
  └─ #💡-agent-ideas
```

**Permission Setup:**
1. @everyone - Read only in INFO, Write in GENERAL
2. Create 'Verified' role for full access
3. Lock announcements to Admin only
4. Set slow mode in general (5s)

**Commands:**
- `!dashboard channels` - List recommended channels
- `!dashboard roles` - List recommended roles
- `!dashboard perms` - Permission templates"""

    def _get_phase_2_details(self) -> str:
        return """**Phase 2: Agent Channel Setup**

**Create These Channels:**
```
🤖 AGENT HQ
  ├─ #💻-opencode (Code help, reviews)
  ├─ #🎵-molt (Content pipeline)
  ├─ #🎨-creative (Art, music, prompts)
  ├─ #📈-bizdev (Business, finance)
  ├─ #📚-historian (Docs, knowledge)
  └─ #🎛️-dashboard (Commands, metrics)
```

**Channel Configuration:**
- Enable threads in all agent channels
- Set slow mode (10s) to prevent spam
- Disable @everyone for bots
- Add channel descriptions

**Agent Command Prefixes:**
- `!opencode [question]` - Engineering
- `!molt [request]` - Production
- `!creative [idea]` - Creative
- `!bizdev [question]` - Business
- `!historian [topic]` - Documentation
- `!dashboard [command]` - Hub

**Next:** `!dashboard setup 3` for roles"""

    def _get_phase_3_details(self) -> str:
        return """**Phase 3: Role Configuration**

**Create These Roles (in order):**

1. **🤖 Agent Bots** (top, no color)
   - Required for bot functionality
   - Admin permissions in bot channels

2. **👑 Admin** (red)
   - Manage server, channels, roles
   - All permissions

3. **🛠️ Developer** (blue)
   - Manage messages, threads
   - Read all channels
   - Write in dev channels

4. **🎵 Content Creator** (purple)
   - Attach files, embed links
   - Write in creative channels
   - Use external emojis

5. **📊 Manager** (green)
   - Manage messages
   - View audit log
   - Mention @here

6. **👁️ Observer** (gray)
   - Read-only access
   - View channels only

**Permission Templates:**
- `!dashboard role-template admin`
- `!dashboard role-template dev`
- `!dashboard role-template creator`

**Next:** `!dashboard setup 4` for bot integration"""

    def _get_phase_4_details(self) -> str:
        return """**Phase 4: Bot Integration**

**Step 1: Invite Bot**
1. Go to Discord Developer Portal
2. Create application → Bot
3. Get token (save securely!)
4. Generate OAuth2 URL:
   - Scopes: bot, applications.commands
   - Permissions: Send Messages, Read History, etc.
5. Invite to your server

**Step 2: Configure Environment**
Create `.env` file:
```
DISCORD_TOKEN=your_token_here
DISCORD_GUILD_ID=your_server_id
OPENROUTER_API_KEY=your_key
```

**Step 3: Channel Permissions**
Grant bot these permissions per channel:
- ✓ View Channel
- ✓ Send Messages
- ✓ Read Message History
- ✓ Use Application Commands
- ✓ Add Reactions

**Step 4: Test Commands**
```
!dashboard status
!opencode ping
!agents
!help
```

**Step 5: Webhooks (Optional)**
- Create webhooks for external integrations
- Configure for GitHub, PostHog, etc.

**Next:** `!dashboard setup 5` for feedback system"""

    def _get_phase_5_details(self) -> str:
        return """**Phase 5: Feedback System Setup**

**Create Feedback Channels:**
```
📊 FEEDBACK & METRICS
  ├─ #⭐-feedback (response ratings)
  ├─ #📈-metrics (usage stats)
  ├─ #🐛-bug-reports
  └─ #💡-suggestions
```

**Quick Feedback System:**
- Add reactions to agent responses:
  - 👍 = Good (5 stars)
  - 😐 = Okay (3 stars)
  - 👎 = Bad (1 star)

**Detailed Feedback:**
```
!dashboard feedback [agent] [rating] [comment]
Example:
!dashboard feedback opencode 5 "Great code review!"
```

**Metrics Dashboard:**
```
!dashboard metrics
!dashboard agent-stats [agent]
!dashboard feedback-summary
```

**Auto-Tracking:**
- All agent interactions logged
- Ratings aggregated weekly
- Top performers highlighted

**Feedback Loop:**
1. User rates agent response
2. Dashboard tracks rating
3. Weekly reports generated
4. Agents improve based on feedback

✅ **Setup Complete!** 
Use `!dashboard help` for all commands."""

    # ============ AGENT COORDINATION ============

    def get_agent_status(self) -> str:
        """Get current status of all agents"""
        status_lines = ["**🎛️ Agent Status Dashboard**\n"]

        for name, info in self.agent_registry.items():
            emoji = info.get("emoji", "🤖")
            role = info.get("role", "Unknown")
            status = info.get("status", "offline")
            status_emoji = "🟢" if status == "active" else "🔴"

            status_lines.append(
                f"{status_emoji} {emoji} **{name.title()}** ({info['id']})\n"
                f"   └─ Role: {role}\n"
            )

        # Add quick stats
        total_tasks = len(self._load_tasks())
        total_feedback = len(self._load_feedback())
        status_lines.append(
            f"\n📊 **Stats:** {total_tasks} tasks | {total_feedback} feedback entries"
        )

        return "\n".join(status_lines)

    def assign_task(self, agent_name: str, task: str, assigned_by: str) -> str:
        """Assign a task to an agent"""
        if agent_name.lower() not in self.agent_registry:
            return f"❌ Unknown agent: {agent_name}. Available: {', '.join(self.agent_registry.keys())}"

        task_id = f"TASK-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

        assignment = TaskAssignment(
            task_id=task_id,
            agent_name=agent_name.lower(),
            task_description=task,
            assigned_by=assigned_by,
            status="pending",
            created_at=datetime.now().isoformat(),
            completed_at=None,
            result=None,
        )

        tasks = self._load_tasks()
        tasks.append(asdict(assignment))
        self._save_tasks(tasks)

        agent_emoji = self.agent_registry[agent_name.lower()].get("emoji", "🤖")

        return (
            f"✅ **Task Assigned**\n"
            f"🆔 ID: `{task_id}`\n"
            f"🎯 Agent: {agent_emoji} {agent_name.title()}\n"
            f"📝 Task: {task}\n"
            f"👤 By: {assigned_by}\n\n"
            f"The agent will be notified. Use `!dashboard task {task_id}` to check status."
        )

    def get_task_status(self, task_id: str) -> str:
        """Get status of a specific task"""
        tasks = self._load_tasks()

        for task in tasks:
            if task.get("task_id") == task_id:
                agent_name = task.get("agent_name", "unknown")
                agent_emoji = self.agent_registry.get(agent_name, {}).get("emoji", "🤖")

                status = task.get("status", "unknown")
                status_emoji = {
                    "pending": "⏳",
                    "in_progress": "🔄",
                    "completed": "✅",
                    "failed": "❌",
                }.get(status, "❓")

                return (
                    f"**{status_emoji} Task Status: {task_id}**\n\n"
                    f"🎯 Agent: {agent_emoji} {agent_name.title()}\n"
                    f"📝 Task: {task.get('task_description', 'N/A')}\n"
                    f"📊 Status: {status.title()}\n"
                    f"👤 Assigned by: {task.get('assigned_by', 'Unknown')}\n"
                    f"🕐 Created: {task.get('created_at', 'Unknown')[:10]}\n"
                    f"✅ Completed: {task.get('completed_at', 'Not yet')[:10] if task.get('completed_at') else 'Not yet'}\n"
                    f"📄 Result: {task.get('result', 'Pending...')[:200] if task.get('result') else 'Pending...'}"
                )

        return f"❌ Task not found: `{task_id}`. Check the ID and try again."

    def list_tasks(self, status_filter: Optional[str] = None) -> str:
        """List all tasks, optionally filtered by status"""
        tasks = self._load_tasks()

        if status_filter:
            tasks = [t for t in tasks if t.get("status") == status_filter.lower()]

        if not tasks:
            return "📋 No tasks found." + (
                f" (filter: {status_filter})" if status_filter else ""
            )

        lines = [f"**📋 Task List** ({len(tasks)} total)\n"]

        for task in tasks[-10:]:  # Show last 10
            agent_name = task.get("agent_name", "unknown")
            agent_emoji = self.agent_registry.get(agent_name, {}).get("emoji", "🤖")
            status = task.get("status", "unknown")
            status_emoji = {
                "pending": "⏳",
                "in_progress": "🔄",
                "completed": "✅",
                "failed": "❌",
            }.get(status, "❓")

            lines.append(
                f"{status_emoji} `{task.get('task_id', 'N/A')}` | "
                f"{agent_emoji} {agent_name.title()} | "
                f"{task.get('task_description', 'N/A')[:30]}..."
            )

        lines.append(f"\n💡 Use `!dashboard task [ID]` for details")
        return "\n".join(lines)

    # ============ FEEDBACK SYSTEM ============

    def submit_feedback(
        self,
        agent_name: str,
        user_id: str,
        original_message: str,
        agent_response: str,
        rating: int,
        feedback_text: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> str:
        """Submit feedback for an agent response"""
        if agent_name.lower() not in self.agent_registry:
            return f"❌ Unknown agent: {agent_name}"

        if not 1 <= rating <= 5:
            return "❌ Rating must be 1-5"

        feedback_id = f"FB-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

        feedback = AgentFeedback(
            feedback_id=feedback_id,
            agent_name=agent_name.lower(),
            user_id=user_id,
            original_message=original_message[:500],
            agent_response=agent_response[:500],
            rating=rating,
            feedback_text=feedback_text,
            timestamp=datetime.now().isoformat(),
            tags=tags or [],
        )

        feedbacks = self._load_feedback()
        feedbacks.append(asdict(feedback))
        self._save_feedback(feedbacks)

        # Update metrics
        self._update_metrics()

        # Determine emoji based on rating
        rating_emoji = "⭐" * rating

        return (
            f"✅ **Feedback Recorded**\n"
            f"🆔 ID: `{feedback_id}`\n"
            f"🤖 Agent: {agent_name.title()}\n"
            f"⭐ Rating: {rating_emoji} ({rating}/5)\n"
            f"💬 Comment: {feedback_text or 'None'}\n\n"
            f"Thank you! Your feedback helps improve our agents."
        )

    def get_feedback_summary(self, agent_name: Optional[str] = None) -> str:
        """Get feedback summary, optionally for a specific agent"""
        feedbacks = self._load_feedback()

        if agent_name:
            feedbacks = [
                f for f in feedbacks if f.get("agent_name") == agent_name.lower()
            ]
            if not feedbacks:
                return f"📊 No feedback found for {agent_name}"

        if not feedbacks:
            return "📊 No feedback recorded yet."

        # Calculate stats
        total = len(feedbacks)
        avg_rating = sum(f.get("rating", 0) for f in feedbacks) / total

        rating_counts = {i: 0 for i in range(1, 6)}
        for f in feedbacks:
            rating_counts[f.get("rating", 0)] = (
                rating_counts.get(f.get("rating", 0), 0) + 1
            )

        lines = ["**📊 Feedback Summary**\n"]

        if agent_name:
            agent_emoji = self.agent_registry.get(agent_name.lower(), {}).get(
                "emoji", "🤖"
            )
            lines[0] = f"**📊 Feedback Summary: {agent_emoji} {agent_name.title()}**\n"

        lines.extend(
            [
                f"📈 Total Feedback: {total}",
                f"⭐ Average Rating: {avg_rating:.2f}/5.0",
                "",
                "**Rating Distribution:**",
                f"⭐⭐⭐⭐⭐ (5): {rating_counts[5]} ({rating_counts[5] / total * 100:.1f}%)",
                f"⭐⭐⭐⭐ (4): {rating_counts[4]} ({rating_counts[4] / total * 100:.1f}%)",
                f"⭐⭐⭐ (3): {rating_counts[3]} ({rating_counts[3] / total * 100:.1f}%)",
                f"⭐⭐ (2): {rating_counts[2]} ({rating_counts[2] / total * 100:.1f}%)",
                f"⭐ (1): {rating_counts[1]} ({rating_counts[1] / total * 100:.1f}%)",
            ]
        )

        # Recent feedback
        lines.append("\n**Recent Feedback:**")
        for f in feedbacks[-5:]:
            rating_str = "⭐" * f.get("rating", 0)
            agent = f.get("agent_name", "unknown").title()
            comment = f.get("feedback_text", "No comment")[:50]
            lines.append(f"{rating_str} | {agent} | {comment}...")

        return "\n".join(lines)

    def get_agent_stats(self, agent_name: str) -> str:
        """Get detailed stats for a specific agent"""
        if agent_name.lower() not in self.agent_registry:
            return f"❌ Unknown agent: {agent_name}"

        agent_info = self.agent_registry[agent_name.lower()]
        feedbacks = [
            f
            for f in self._load_feedback()
            if f.get("agent_name") == agent_name.lower()
        ]
        tasks = [
            t for t in self._load_tasks() if t.get("agent_name") == agent_name.lower()
        ]

        # Calculate metrics
        total_feedback = len(feedbacks)
        avg_rating = (
            sum(f.get("rating", 0) for f in feedbacks) / total_feedback
            if total_feedback > 0
            else 0
        )

        completed_tasks = len([t for t in tasks if t.get("status") == "completed"])
        pending_tasks = len([t for t in tasks if t.get("status") == "pending"])

        return (
            f"**{agent_info.get('emoji', '🤖')} {agent_name.title()} Stats**\n"
            f"🆔 ID: {agent_info['id']}\n"
            f"🎯 Role: {agent_info['role']}\n"
            f"📊 Status: {agent_info['status'].title()}\n\n"
            f"**Feedback:**\n"
            f"📈 Total: {total_feedback}\n"
            f"⭐ Avg Rating: {avg_rating:.2f}/5.0\n\n"
            f"**Tasks:**\n"
            f"📋 Total: {len(tasks)}\n"
            f"✅ Completed: {completed_tasks}\n"
            f"⏳ Pending: {pending_tasks}\n\n"
            f"💡 Use `!dashboard feedback-summary {agent_name}` for rating details"
        )

    # ============ METRICS & ANALYTICS ============

    def get_metrics(self) -> str:
        """Get overall system metrics"""
        metrics = self._load_metrics()
        feedbacks = self._load_feedback()
        tasks = self._load_tasks()

        total_interactions = metrics.get("total_interactions", 0)
        feedback_count = len(feedbacks)

        # Calculate average rating
        if feedbacks:
            avg_rating = sum(f.get("rating", 0) for f in feedbacks) / len(feedbacks)
        else:
            avg_rating = 0

        # Task stats
        completed = len([t for t in tasks if t.get("status") == "completed"])
        pending = len([t for t in tasks if t.get("status") == "pending"])
        in_progress = len([t for t in tasks if t.get("status") == "in_progress"])

        return (
            f"**📊 KLM V2 Dashboard Metrics**\n\n"
            f"**System Overview:**\n"
            f"🤖 Active Agents: {len(self.agent_registry)}\n"
            f"💬 Total Interactions: {total_interactions}\n"
            f"⭐ Feedback Received: {feedback_count}\n"
            f"📊 Average Rating: {avg_rating:.2f}/5.0\n\n"
            f"**Task Status:**\n"
            f"📋 Total Tasks: {len(tasks)}\n"
            f"✅ Completed: {completed}\n"
            f"🔄 In Progress: {in_progress}\n"
            f"⏳ Pending: {pending}\n\n"
            f"💡 Use `!dashboard agent-stats [name]` for individual agent metrics"
        )

    # ============ MARS INTEGRATION ============

    def get_mars_status(self) -> str:
        """Get MARS system status"""
        try:
            from mars import CHROMADB_AVAILABLE, SelfImprovementEngine

            # Check learning stats
            try:
                engine = SelfImprovementEngine()
                patterns = len(engine.patterns)
                suggestions = len(engine.suggestions)
            except:
                patterns = "N/A"
                suggestions = "N/A"

            return (
                f"**🪐 MARS System Status**\n\n"
                f"**System Components:**\n"
                f"  🧠 Memory: {'ChromaDB' if CHROMADB_AVAILABLE else 'Lightweight (NumPy)'}\n"
                f"  🔒 Guardian: AGT-003 (Quality & Security)\n"
                f"  🎪 Orchestrator: Task coordination\n"
                f"  📈 Self-Improvement: Pattern learning\n\n"
                f"**Learning Stats:**\n"
                f"  📊 Patterns Learned: {patterns}\n"
                f"  💡 Suggestions: {suggestions}\n\n"
                f"**Score Dimensions:**\n"
                f"  • Code Quality (25%)\n"
                f"  • Security (25%)\n"
                f"  • Architecture (20%)\n"
                f"  • Correctness (20%)\n"
                f"  • Efficiency (10%)\n\n"
                f"**Thresholds:**\n"
                f"  ✅ 0.90+ = Production Ready\n"
                f"  ⚠️ 0.70-0.89 = Minor Fixes\n"
                f"  🔧 0.50-0.69 = Major Revisions\n"
                f"  ❌ <0.50 = Reject\n\n"
                f"💡 Use `!mars` for detailed MARS status"
            )
        except Exception as e:
            return f"MARS status unavailable: {e}"

    def get_mars_score_info(self) -> str:
        """Get MARS Score dimensions and thresholds"""
        return """**📊 MARS Score System (0.0 - 1.0)**

| Dimension | Weight | Description |
|-----------|--------|-------------|
| Code Quality | 25% | Style, tests, error handling, docs |
| Security | 25% | Secrets, injection, auth, validation |
| Architecture | 20% | Patterns, scalability, maintainability |
| Correctness | 20% | Solves problem, edge cases, tested |
| Efficiency | 10% | Time/space complexity, caching |

**Thresholds:**
- **0.90+** ✅ Production Ready
- **0.70-0.89** ⚠️ Minor Fixes Needed
- **0.50-0.69** 🔧 Major Revisions Needed
- **<0.50** ❌ Rejected

**Usage:**
- `!critique [code]` - Get Guardian review
- `!mars_score` - View this info

MARS Score is calculated by Guardian Agent (AGT-003) during code reviews."""

    # ============ UTILITY METHODS ============

    def _load_tasks(self) -> List[Dict]:
        """Load tasks from file"""
        try:
            with open(self.tasks_file, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_tasks(self, tasks: List[Dict]):
        """Save tasks to file"""
        with open(self.tasks_file, "w") as f:
            json.dump(tasks, f, indent=2)

    def _load_feedback(self) -> List[Dict]:
        """Load feedback from file"""
        try:
            with open(self.feedback_file, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def _save_feedback(self, feedbacks: List[Dict]):
        """Save feedback to file"""
        with open(self.feedback_file, "w") as f:
            json.dump(feedbacks, f, indent=2)

    def _load_metrics(self) -> Dict:
        """Load metrics from file"""
        try:
            with open(self.metrics_file, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {"total_interactions": 0, "feedback_count": 0, "avg_rating": 0.0}

    def _save_metrics(self, metrics: Dict):
        """Save metrics to file"""
        with open(self.metrics_file, "w") as f:
            json.dump(metrics, f, indent=2)

    def _update_metrics(self):
        """Update aggregated metrics"""
        feedbacks = self._load_feedback()
        metrics = self._load_metrics()

        metrics["feedback_count"] = len(feedbacks)
        if feedbacks:
            metrics["avg_rating"] = sum(f.get("rating", 0) for f in feedbacks) / len(
                feedbacks
            )

        self._save_metrics(metrics)

    def get_help(self) -> str:
        """Return help message for dashboard commands"""
        return """🎛️ **Dashboard Commands - Your Command Hub**

**Server Building:**
`!dashboard setup` - Full server building guide
`!dashboard setup [1-5]` - Specific phase details
`!dashboard channels` - Recommended channel structure
`!dashboard roles` - Recommended roles

**Agent Coordination:**
`!dashboard status` - Show all agent statuses
`!dashboard assign [agent] [task]` - Assign task to agent
`!dashboard task [ID]` - Check task status
`!dashboard tasks` - List all tasks
`!dashboard tasks [status]` - Filter by status (pending/completed)

**MARS System:**
`!dashboard mars` - MARS system status
`!dashboard mars-score` - MARS Score info
`!critique [code]` - Guardian agent review

**Feedback System:**
`!dashboard feedback [agent] [1-5] [comment]` - Rate an agent
`!dashboard feedback-summary` - Overall feedback stats
`!dashboard feedback-summary [agent]` - Agent-specific feedback
`!dashboard agent-stats [agent]` - Detailed agent metrics

**Metrics & Analytics:**
`!dashboard metrics` - System-wide metrics
`!dashboard help` - Show this help

**Quick Examples:**
```
!dashboard status
!dashboard assign opencode "Review auth module"
!dashboard feedback opencode 5 "Excellent code review!"
!dashboard agent-stats creative
!critique def hello(): print("world")
```

**Server Setup Phases:**
1️⃣ Basic structure & categories
2️⃣ Agent channel setup
3️⃣ Role configuration
4️⃣ Bot integration
5️⃣ Feedback system

Need help? Just ask: `!dashboard setup 1`"""


# Singleton instance
_dashboard_agent = None


def get_dashboard_agent() -> DashboardAgent:
    """Get or create Dashboard Agent singleton"""
    global _dashboard_agent
    if _dashboard_agent is None:
        _dashboard_agent = DashboardAgent()
    return _dashboard_agent
