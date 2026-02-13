"""
MARS Orchestrator
Coordinates agent swarm autonomously
Goal parsing, task decomposition, parallel execution
Uses EventBus for event-driven coordination
"""

import asyncio
import json
import os
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any

import aiohttp

# Import EventBus
from .infrastructure.event_bus import get_event_bus


class TaskStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    BLOCKED = "blocked"
    FAILED = "failed"


class TaskPriority(Enum):
    URGENT = 1
    HIGH = 2
    NORMAL = 3
    LOW = 4
    TRIVIAL = 5


@dataclass
class Task:
    """A task for an agent"""

    task_id: str
    title: str
    description: str
    assigned_agent: str | None = None
    status: TaskStatus = TaskStatus.PENDING
    priority: TaskPriority = TaskPriority.NORMAL
    parent_task: str | None = None
    dependencies: list[str] = field(default_factory=list)
    created_at: datetime = None
    started_at: datetime | None = None
    completed_at: datetime | None = None
    result: str | None = None
    mars_score: float | None = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "assigned_agent": self.assigned_agent,
            "status": self.status.value,
            "priority": self.priority.value,
            "parent_task": self.parent_task,
            "dependencies": self.dependencies,
            "created_at": self.created_at.isoformat(),
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": (
                self.completed_at.isoformat() if self.completed_at else None
            ),
            "result": self.result,
            "mars_score": self.mars_score,
        }


class MARSOrchestrator:
    """
    MARS Orchestrator

    Autonomously coordinates the agent swarm:
    1. Parses user goals into atomic tasks (uses LLM)
    2. Routes tasks to appropriate agents
    3. Manages dependencies
    4. Enables parallel execution
    5. Tracks completion
    6. Uses EventBus for event-driven coordination
    """

    # Agent capabilities mapping
    AGENT_CAPABILITIES = {
        "AGT-001": {
            "name": "Molt",
            "capabilities": ["content", "users", "operations", "monitoring", "music"],
            "keywords": ["content", "user", "process", "song", "upload", "manage"],
        },
        "AGT-002": {
            "name": "OpenCode",
            "capabilities": ["code", "infrastructure", "database", "security", "api"],
            "keywords": [
                "code",
                "api",
                "endpoint",
                "database",
                "bug",
                "fix",
                "feature",
                "implement",
            ],
        },
        "AGT-003": {
            "name": "Guardian",
            "capabilities": ["security", "review", "quality", "critique"],
            "keywords": ["security", "review", "critique", "audit"],
        },
        "AGT-004": {
            "name": "Technician",
            "capabilities": ["devops", "deployment", "monitoring", "infrastructure"],
            "keywords": ["deploy", "docker", "kubernetes", "monitor", "infrastructure"],
        },
        "AGT-005": {
            "name": "Historian",
            "capabilities": ["documentation", "knowledge", "sessions", "docs"],
            "keywords": ["document", "doc", "session", "log", "record"],
        },
        "AGT-006": {
            "name": "PM-Agent",
            "capabilities": ["coordination", "planning", "tracking", "management"],
            "keywords": ["plan", "track", "coordinate", "manage", "schedule"],
        },
        "AGT-007": {
            "name": "Analyst",
            "capabilities": ["metrics", "analytics", "cost", "tracking"],
            "keywords": ["metric", "analytics", "cost", "track", "analyze"],
        },
        "AGT-008": {
            "name": "BizDev",
            "capabilities": ["business", "finance", "strategy", "revenue"],
            "keywords": ["business", "finance", "money", "revenue", "strategy", "cost"],
        },
        "AGT-009": {
            "name": "Creative",
            "capabilities": ["creative", "design", "prompts", "artwork"],
            "keywords": ["creative", "design", "art", "image", "prompt", "generate"],
        },
    }

    def __init__(self, api_key: str = None):
        self.tasks: dict[str, Task] = {}
        self.agent_assignments: dict[str, list[str]] = {}
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"
        self.event_bus = get_event_bus()

    async def parse_goal(self, goal: str) -> list[Task]:
        """
        Parse a user goal into atomic tasks using LLM

        Example:
        "Build user authentication system" ->
        [
            Task("Create auth endpoints", "AGT-002"),
            Task("Add auth UI", "AGT-002"),
            Task("Write auth docs", "AGT-005"),
            Task("Security review", "AGT-003")
        ]
        """
        # Use LLM to decompose goal
        tasks = await self._llm_parse_goal(goal)

        if not tasks:
            # Fallback: create single task
            task = Task(
                task_id=f"task_{hash(goal) % 10000}",
                title=goal,
                description=goal,
                assigned_agent=None,
            )
            tasks = [task]

        # Store tasks
        for task in tasks:
            self.tasks[task.task_id] = task

        return tasks

    async def _llm_parse_goal(self, goal: str) -> list[Task]:
        """Use LLM to decompose goal into tasks"""
        if not self.api_key:
            return []

        prompt = f"""You are a task decomposition agent for KLM V2.

Break down this goal into atomic tasks:

Goal: {goal}

Requirements:
1. Each task should be actionable and assignable to one agent
2. Identify dependencies between tasks
3. Assign priority (URGENT, HIGH, NORMAL, LOW)
4. Assign to the best agent based on task type

Agents available:
- AGT-001 (Molt): Content, users, operations
- AGT-002 (OpenCode): Code, infrastructure, database
- AGT-003 (Guardian): Security, quality, critique
- AGT-004 (Technician): DevOps, deployment
- AGT-005 (Historian): Documentation, knowledge
- AGT-006 (PM-Agent): Coordination, planning
- AGT-007 (Analyst): Metrics, analytics
- AGT-008 (BizDev): Business, finance
- AGT-009 (Creative): Creative, design

Output as JSON array:
[
  {{
    "title": "Task title",
    "description": "Detailed description",
    "agent": "AGT-XXX",
    "priority": "NORMAL",
    "dependencies": []
  }}
]
"""

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": "openai/gpt-4o-mini",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3,
            "max_tokens": 2000,
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.api_url, json=payload, headers=headers
                ) as resp:
                    if resp.status == 200:
                        result = await resp.json()
                        content = result["choices"][0]["message"]["content"]

                        # Parse JSON
                        import re

                        json_match = re.search(r"\[[\s\S]*\]", content)
                        if json_match:
                            task_data = json.loads(json_match.group())
                            tasks = []

                            for i, t in enumerate(task_data):
                                task = Task(
                                    task_id=f"task_{hash(goal + str(i)) % 100000}",
                                    title=t.get("title", "Untitled"),
                                    description=t.get("description", ""),
                                    assigned_agent=t.get("agent"),
                                    priority=TaskPriority[
                                        t.get("priority", "NORMAL").upper()
                                    ],
                                    dependencies=t.get("dependencies", []),
                                )
                                tasks.append(task)

                            return tasks
        except Exception as e:
            print(f"Goal parsing error: {e}")

        return []

    def _simple_parse_goal(self, goal: str) -> list[Task]:
        """Simple keyword-based goal parsing (fallback)"""
        tasks = []
        goal_lower = goal.lower()

        # Simple rule-based parsing
        if "build" in goal_lower or "create" in goal_lower or "implement" in goal_lower:
            if any(w in goal_lower for w in ["api", "endpoint", "auth"]):
                tasks.append(
                    Task(
                        task_id=f"task_{hash(goal) % 10000}",
                        title=goal,
                        description=goal,
                        assigned_agent="AGT-002",
                        priority=TaskPriority.NORMAL,
                    )
                )
            elif any(w in goal_lower for w in ["doc", "document"]):
                tasks.append(
                    Task(
                        task_id=f"task_{hash(goal) % 10000}",
                        title=goal,
                        description=goal,
                        assigned_agent="AGT-005",
                        priority=TaskPriority.NORMAL,
                    )
                )

        return tasks

    async def route_task(self, task: Task) -> str:
        """
        Route a task to the best agent
        """
        if task.assigned_agent:
            return task.assigned_agent

        # Match based on keywords
        desc_lower = task.description.lower()

        for agent_id, agent_info in self.AGENT_CAPABILITIES.items():
            for keyword in agent_info.get("keywords", []):
                if keyword in desc_lower:
                    return agent_id

        # Default routing
        return "AGT-006"  # PM-Agent for unassigned tasks

    async def create_execution_plan(self, tasks: list[Task]) -> list[list[Task]]:
        """
        Create execution plan with dependency resolution

        Returns list of task batches that can run in parallel
        """
        batches = []
        completed = set()
        remaining = {t.task_id for t in tasks}

        while remaining:
            ready = []
            for task_id in remaining:
                task = self.tasks.get(task_id)
                if not task:
                    continue

                # Check if dependencies are satisfied
                deps_ready = all(dep in completed for dep in task.dependencies)
                if deps_ready:
                    ready.append(task)

            if not ready:
                break

            batches.append(ready)
            for task in ready:
                completed.add(task.task_id)
                remaining.remove(task.task_id)

        return batches

    async def execute_parallel(self, tasks: list[Task]) -> list[Task]:
        """
        Execute multiple tasks in parallel
        """
        # Create execution coroutines
        coroutines = [self._execute_single_task(task) for task in tasks]

        # Execute in parallel
        results = await asyncio.gather(*coroutines, return_exceptions=True)

        # Update tasks with results
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                tasks[i].status = TaskStatus.FAILED
                tasks[i].result = str(result)
            else:
                tasks[i] = result

        return tasks

    async def _execute_single_task(self, task: Task) -> Task:
        """Execute a single task"""
        task.status = TaskStatus.IN_PROGRESS
        task.started_at = datetime.now()

        # TODO: Dispatch to actual agent
        # For now, simulate

        await asyncio.sleep(0.1)  # Simulate work

        task.status = TaskStatus.COMPLETED
        task.completed_at = datetime.now()
        task.result = "Task completed"
        task.mars_score = 0.9

        return task

    async def orchestrate(self, goal: str) -> dict[str, Any]:
        """
        Main orchestration entry point

        Usage:
            result = await orchestrator.orchestrate("Build auth system")
        """
        # 1. Parse goal
        tasks = await self.parse_goal(goal)

        if not tasks:
            return {
                "goal": goal,
                "status": "failed",
                "error": "Could not parse goal into tasks",
            }

        # 2. Route tasks
        for task in tasks:
            if not task.assigned_agent:
                task.assigned_agent = await self.route_task(task)

        # 3. Create execution plan
        plan = await self.create_execution_plan(tasks)

        # 4. Execute in parallel
        for batch in plan:
            await self.execute_parallel(batch)

        # 5. Generate report
        completed = sum(1 for t in tasks if t.status == TaskStatus.COMPLETED)
        failed = sum(1 for t in tasks if t.status == TaskStatus.FAILED)

        return {
            "goal": goal,
            "status": "completed" if completed == len(tasks) else "partial",
            "total_tasks": len(tasks),
            "completed": completed,
            "failed": failed,
            "tasks": [t.to_dict() for t in tasks],
            "execution_plan": [[t.task_id for t in batch] for batch in plan],
            "avg_mars_score": (
                sum(t.mars_score or 0 for t in tasks) / len(tasks) if tasks else 0
            ),
        }

    def get_status(self) -> dict:
        """Get orchestrator status"""
        return {
            "total_tasks": len(self.tasks),
            "pending": sum(
                1 for t in self.tasks.values() if t.status == TaskStatus.PENDING
            ),
            "in_progress": sum(
                1 for t in self.tasks.values() if t.status == TaskStatus.IN_PROGRESS
            ),
            "completed": sum(
                1 for t in self.tasks.values() if t.status == TaskStatus.COMPLETED
            ),
            "failed": sum(
                1 for t in self.tasks.values() if t.status == TaskStatus.FAILED
            ),
            "agent_load": {
                agent: len(tasks) for agent, tasks in self.agent_assignments.items()
            },
        }


# Singleton
_orchestrator: MARSOrchestrator | None = None


def get_orchestrator() -> MARSOrchestrator:
    """Get or create orchestrator"""
    global _orchestrator
    if _orchestrator is None:
        _orchestrator = MARSOrchestrator()
    return _orchestrator


async def orchestrate_goal(goal: str) -> dict[str, Any]:
    """
    Convenience function to orchestrate a goal

    Usage:
        result = await orchestrate_goal("Build user auth system")
        print(f"Completed {result['completed']}/{result['total_tasks']} tasks")
    """
    orchestrator = get_orchestrator()
    return await orchestrator.orchestrate(goal)
