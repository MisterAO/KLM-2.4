"""
Self-Improvement Engine
Agents learn from critiques and improve over time
"""

import json
import os
from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass
class LearningPattern:
    """A pattern learned from experience"""

    pattern_id: str
    description: str
    source: str  # Which agent/task generated this
    success_count: int = 0
    failure_count: int = 0
    last_updated: datetime = None

    def __post_init__(self):
        if self.last_updated is None:
            self.last_updated = datetime.now()

    def success_rate(self) -> float:
        total = self.success_count + self.failure_count
        return self.success_count / total if total > 0 else 0


@dataclass
class ImprovementSuggestion:
    """Suggested improvement for an agent"""

    suggestion_id: str
    agent_id: str
    category: str  # 'prompt', 'workflow', 'pattern'
    description: str
    rationale: str
    confidence: float  # 0-1
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()


class SelfImprovementEngine:
    """
    Self-Improvement Engine for MARS

    Agents learn from:
    1. Critique feedback
    2. Task outcomes
    3. Pattern recognition
    4. Efficiency metrics

    And improve:
    1. Prompt templates
    2. Workflow patterns
    3. Decision-making
    """

    def __init__(self, persist_file: str = "./mars_self_improvement.json"):
        self.persist_file = persist_file
        self.patterns: dict[str, LearningPattern] = {}
        self.suggestions: dict[str, ImprovementSuggestion] = {}
        self.load_state()

    def load_state(self):
        """Load state from disk"""
        if os.path.exists(self.persist_file):
            try:
                with open(self.persist_file) as f:
                    data = json.load(f)
                    self.patterns = {
                        k: LearningPattern(**v)
                        for k, v in data.get("patterns", {}).items()
                    }
                    self.suggestions = {
                        k: ImprovementSuggestion(**v)
                        for k, v in data.get("suggestions", {}).items()
                    }
            except Exception as e:
                print(f"Error loading state: {e}")

    def save_state(self):
        """Save state to disk"""
        data = {
            "patterns": {
                k: {
                    "pattern_id": v.pattern_id,
                    "description": v.description,
                    "source": v.source,
                    "success_count": v.success_count,
                    "failure_count": v.failure_count,
                    "last_updated": v.last_updated.isoformat(),
                }
                for k, v in self.patterns.items()
            },
            "suggestions": {
                k: {
                    "suggestion_id": v.suggestion_id,
                    "agent_id": v.agent_id,
                    "category": v.category,
                    "description": v.description,
                    "rationale": v.rationale,
                    "confidence": v.confidence,
                    "created_at": v.created_at.isoformat(),
                }
                for k, v in self.suggestions.items()
            },
        }

        with open(self.persist_file, "w") as f:
            json.dump(data, f, indent=2)

    def record_outcome(
        self,
        agent_id: str,
        task_type: str,
        success: bool,
        mars_score: float,
        context: dict | None = None,
    ):
        """
        Record the outcome of a task for learning
        """
        # Create or update pattern
        pattern_key = f"{agent_id}_{task_type}"

        if pattern_key in self.patterns:
            pattern = self.patterns[pattern_key]
            if success:
                pattern.success_count += 1
            else:
                pattern.failure_count += 1
            pattern.last_updated = datetime.now()
        else:
            self.patterns[pattern_key] = LearningPattern(
                pattern_id=pattern_key,
                description=f"{agent_id} handling {task_type}",
                source=agent_id,
                success_count=1 if success else 0,
                failure_count=0 if success else 1,
            )

        self.save_state()

        # Generate suggestions if needed
        self._analyze_and_suggest(agent_id, task_type, success, mars_score, context)

    def _analyze_and_suggest(
        self,
        agent_id: str,
        task_type: str,
        success: bool,
        mars_score: float,
        context: dict | None,
    ):
        """Analyze outcomes and generate suggestions"""
        if mars_score < 0.7 and not success:
            # Low score, generate improvement suggestion
            suggestion = ImprovementSuggestion(
                suggestion_id=f"sugg_{agent_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                agent_id=agent_id,
                category="prompt",
                description=f"Improve handling of {task_type}",
                rationale=f"MARS score was {mars_score:.2f}",
                confidence=1.0 - mars_score,
            )

            self.suggestions[suggestion.suggestion_id] = suggestion
            self.save_state()

    def get_patterns_for_agent(self, agent_id: str) -> list[LearningPattern]:
        """Get all patterns for an agent"""
        return [p for k, p in self.patterns.items() if k.startswith(agent_id + "_")]

    def get_improvements(self, agent_id: str) -> list[ImprovementSuggestion]:
        """Get improvement suggestions for an agent"""
        return [s for s in self.suggestions.values() if s.agent_id == agent_id]

    def get_success_rate(self, agent_id: str, task_type: str) -> float:
        """Get success rate for agent/task combination"""
        pattern_key = f"{agent_id}_{task_type}"
        pattern = self.patterns.get(pattern_key)

        if not pattern:
            return 0.5  # Unknown, assume neutral

        return pattern.success_rate()

    def get_agent_stats(self, agent_id: str) -> dict[str, Any]:
        """Get statistics for an agent"""
        patterns = self.get_patterns_for_agent(agent_id)
        improvements = self.get_improvements(agent_id)

        if not patterns:
            return {
                "agent_id": agent_id,
                "total_tasks": 0,
                "avg_success_rate": 0.5,
                "improvement_suggestions": len(improvements),
            }

        total_success = sum(p.success_count for p in patterns)
        total_failures = sum(p.failure_count for p in patterns)
        total = total_success + total_failures

        return {
            "agent_id": agent_id,
            "total_tasks": total,
            "avg_success_rate": total_success / total if total > 0 else 0.5,
            "patterns_learned": len(patterns),
            "improvement_suggestions": len(improvements),
            "best_patterns": [
                {
                    "task_type": p.pattern_id.split("_")[1],
                    "success_rate": p.success_rate(),
                }
                for p in sorted(patterns, key=lambda x: x.success_rate(), reverse=True)[
                    :3
                ]
            ],
        }

    def generate_prompt_improvement(
        self, agent_id: str, base_prompt: str, task_type: str
    ) -> str:
        """
        Generate an improved prompt based on learned patterns

        This modifies the system prompt based on past success/failure
        """
        success_rate = self.get_success_rate(agent_id, task_type)
        improvements = self.get_improvements(agent_id)

        if success_rate >= 0.9 and not improvements:
            # Agent is doing well, no changes needed
            return base_prompt

        # Add learned wisdom to prompt
        improvement_text = "\n\n## Learned Best Practices\n"

        if success_rate < 0.7:
            improvement_text += "- Be more thorough in checking requirements\n"
            improvement_text += "- Consider edge cases before implementing\n"

        for imp in improvements[:2]:
            improvement_text += f"- {imp.description}\n"

        # Include in prompt
        improved_prompt = base_prompt + improvement_text

        return improved_prompt

    def get_mars_health_score(self) -> dict[str, Any]:
        """Get overall MARS health score"""
        total_patterns = len(self.patterns)

        if total_patterns == 0:
            return {
                "health_score": 0.5,
                "status": "learning",
                "patterns_learned": 0,
                "active_agents": 0,
                "recommendation": "Start using agents to build patterns",
            }

        total_success = sum(p.success_count for p in self.patterns.values())
        total = total_success + sum(p.failure_count for p in self.patterns.values())

        health_score = total_success / total if total > 0 else 0.5

        agents_with_patterns = len(set(p.source for p in self.patterns.values()))

        return {
            "health_score": health_score,
            "status": "healthy" if health_score > 0.8 else "improving",
            "patterns_learned": total_patterns,
            "active_agents": agents_with_patterns,
            "recommendation": (
                "Excellent! Keep using agents."
                if health_score > 0.8
                else "Review improvement suggestions."
            ),
        }


# Singleton
_improvement_engine: SelfImprovementEngine | None = None


def get_improvement_engine() -> SelfImprovementEngine:
    """Get or create improvement engine"""
    global _improvement_engine
    if _improvement_engine is None:
        _improvement_engine = SelfImprovementEngine()
    return _improvement_engine


# Convenience functions
def record_agent_outcome(
    agent_id: str,
    task_type: str,
    success: bool,
    mars_score: float,
    context: dict | None = None,
):
    """Record an agent outcome"""
    engine = get_improvement_engine()
    engine.record_outcome(agent_id, task_type, success, mars_score, context)


def get_agent_learning_stats(agent_id: str) -> dict[str, Any]:
    """Get learning stats for an agent"""
    engine = get_improvement_engine()
    return engine.get_agent_stats(agent_id)


def improve_agent_prompt(agent_id: str, base_prompt: str, task_type: str) -> str:
    """Get an improved prompt based on learning"""
    engine = get_improvement_engine()
    return engine.generate_prompt_improvement(agent_id, base_prompt, task_type)
