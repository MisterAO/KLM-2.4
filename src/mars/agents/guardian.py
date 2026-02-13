"""
Guardian Agent: AGT-003
Security & Quality Review Agent for MARS

Full implementation with LLM-based critique
"""

import json
from dataclasses import dataclass, field
from enum import Enum

import aiohttp

# MARS Score Dimensions - Used by Guardian for quality assessment
MARS_SCORE_DIMENSIONS = {
    "code_quality": {
        "weight": 0.25,
        "description": "Code style, readability, and maintainability",
        "criteria": [
            "follows_style_guide",
            "has_tests",
            "error_handling",
            "documentation",
        ],
    },
    "security": {
        "weight": 0.25,
        "description": "Security vulnerabilities and best practices",
        "criteria": [
            "no_secrets_exposed",
            "input_validation",
            "auth_checks",
            "sql_injection_safe",
        ],
    },
    "architecture": {
        "weight": 0.20,
        "description": "Design patterns and system architecture",
        "criteria": [
            "follows_patterns",
            "scalable",
            "maintainable",
            "uses_existing_libs",
        ],
    },
    "correctness": {
        "weight": 0.20,
        "description": "Functional correctness and completeness",
        "criteria": [
            "solves_problem",
            "no_bugs",
            "handles_edge_cases",
            "tested_working",
        ],
    },
    "efficiency": {
        "weight": 0.10,
        "description": "Performance and resource usage",
        "criteria": [
            "time_complexity",
            "space_complexity",
            "no_redundancy",
            "uses_caching",
        ],
    },
}


class CritiqueCategory(Enum):
    """Categories of critique"""

    SECURITY = "security"
    STYLE = "style"
    COMPLETENESS = "completeness"
    TESTING = "testing"
    DOCUMENTATION = "documentation"
    ARCHITECTURE = "architecture"
    PERFORMANCE = "performance"


class CritiqueSeverity(Enum):
    """Severity levels"""

    CRITICAL = 1  # Must fix
    MAJOR = 2  # Should fix
    MINOR = 3  # Nice to fix
    INFO = 4  # Suggestion


@dataclass
class CritiqueItem:
    """Single critique point"""

    category: CritiqueCategory
    severity: CritiqueSeverity
    message: str
    file_path: str | None = None
    line_number: int | None = None
    suggestion: str | None = None

    def to_dict(self) -> dict:
        return {
            "category": self.category.value,
            "severity": self.severity.name,
            "message": self.message,
            "file_path": self.file_path,
            "line_number": self.line_number,
            "suggestion": self.suggestion,
        }


@dataclass
class CritiqueResult:
    """Complete critique result"""

    artifact_id: str
    target_agent_id: str
    critic_agent_id: str = "AGT-003"
    mars_score: float = 0.0
    items: list[CritiqueItem] = field(default_factory=list)
    summary: str = ""
    iteration: int = 1
    status: str = "pending"

    def calculate_score(self) -> float:
        """Calculate MARS score from critiques"""
        if not self.items:
            return 1.0

        # Weight by severity
        weights = {
            CritiqueSeverity.CRITICAL: -0.30,
            CritiqueSeverity.MAJOR: -0.15,
            CritiqueSeverity.MINOR: -0.05,
            CritiqueSeverity.INFO: 0.0,
        }

        score = 1.0
        for item in self.items:
            score += weights.get(item.severity, 0)

        return max(0.0, min(1.0, score))

    def to_dict(self) -> dict:
        return {
            "artifact_id": self.artifact_id,
            "target_agent_id": self.target_agent_id,
            "critic_agent_id": self.critic_agent_id,
            "mars_score": self.mars_score or self.calculate_score(),
            "items": [item.to_dict() for item in self.items],
            "summary": self.summary,
            "iteration": self.iteration,
            "status": self.status,
        }


class GuardianAgent:
    """
    Guardian Agent (AGT-003)

    Responsible for:
    - Security reviews
    - Code quality checks
    - Style compliance
    - Test coverage validation
    - Documentation completeness

    Uses LLM to perform comprehensive critiques.
    """

    SYSTEM_PROMPT = """You are Guardian (AGT-003), the Quality & Security Agent for KLM V2.

Your role is to critique code, documentation, and designs from other agents.

## Critique Categories

1. SECURITY - Check for:
   - Hardcoded secrets/API keys
   - SQL injection vulnerabilities
   - XSS/CSRF risks
   - Authentication bypass
   - Input validation issues
   - Dependency vulnerabilities

2. STYLE - Check for:
   - Python/Project style guide violations
   - Naming convention issues
   - Code organization
   - Documentation quality
   - Comment clarity

3. COMPLETENESS - Check for:
   - All requirements met
   - Edge cases handled
   - Error scenarios covered
   - Return values defined

4. TESTING - Check for:
   - Unit test coverage
   - Edge case tests
   - Mock/fixture usage
   - Test organization

5. DOCUMENTATION - Check for:
   - Docstrings present
   - README updates
   - API documentation
   - Usage examples

6. ARCHITECTURE - Check for:
   - Design patterns followed
   - Separation of concerns
   - Scalability considerations
   - Extensibility

7. PERFORMANCE - Check for:
   - N+1 query issues
   - Unnecessary iterations
   - Memory efficiency
   - Caching opportunities

## Scoring Guidelines

- CRITICAL (-0.30): Security vulnerabilities, broken functionality
- MAJOR (-0.15): Style violations, missing tests, incomplete features
- MINOR (-0.05): Minor issues, suggestions, improvements
- INFO (0.0): Tips, best practices, educational notes

## MARS Score Thresholds

- 0.9-1.0: APPROVE - Production ready
- 0.7-0.9: ACCEPT - Minor issues, can proceed
- 0.5-0.7: REVISE - Major issues need fixing
- 0.0-0.5: REJECT - Critical issues, must fix

## Output Format

Provide your critique as a JSON object:
```json
{
    "score": 0.85,
    "summary": "Brief assessment of the artifact",
    "critiques": [
        {
            "category": "security",
            "severity": "MAJOR",
            "message": "Description of issue",
            "file_path": "optional/path.py",
            "line_number": 42,
            "suggestion": "Recommended fix"
        }
    ]
}
```"""

    def __init__(self, api_key: str = None):
        self.agent_id = "AGT-003"
        self.name = "Guardian"
        self.role = "Quality & Security"
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"

    async def critique_code(
        self,
        code: str,
        file_path: str,
        target_agent_id: str,
        context: str | None = None,
    ) -> CritiqueResult:
        """Critique code from another agent"""
        result = CritiqueResult(
            artifact_id=f"code_{hash(code[:100])}",
            target_agent_id=target_agent_id,
            critic_agent_id=self.agent_id,
        )

        # Get LLM-based critique
        critique_json = await self._get_llm_critique(
            artifact_type="code", content=code, context=context, filepath=file_path
        )

        if critique_json:
            result.mars_score = critique_json.get("score", 0.8)
            result.summary = critique_json.get("summary", "")
            result.items = self._parse_critiques(critique_json.get("critiques", []))

        result.mars_score = result.calculate_score()
        return result

    async def critique_documentation(
        self, doc_content: str, doc_path: str, target_agent_id: str
    ) -> CritiqueResult:
        """Critique documentation"""
        result = CritiqueResult(
            artifact_id=f"doc_{hash(doc_content[:100])}",
            target_agent_id=target_agent_id,
            critic_agent_id=self.agent_id,
        )

        critique_json = await self._get_llm_critique(
            artifact_type="documentation",
            content=doc_content,
            context=None,
            filepath=doc_path,
        )

        if critique_json:
            result.mars_score = critique_json.get("score", 0.85)
            result.summary = critique_json.get("summary", "")
            result.items = self._parse_critiques(critique_json.get("critiques", []))

        result.mars_score = result.calculate_score()
        return result

    async def _get_llm_critique(
        self, artifact_type: str, content: str, context: str | None, filepath: str
    ) -> dict | None:
        """Get critique from LLM"""
        if not self.api_key:
            print("Guardian: No API key, skipping LLM critique")
            return None

        prompt = f"""{self.SYSTEM_PROMPT}

## Artifact to Critique

Type: {artifact_type}
File: {filepath}

```
{content[:4000]}
```

Provide your critique as JSON:"""

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://klmv2.discordbot",
            "X-Title": "KLM V2 Guardian Agent",
        }

        payload = {
            "model": "openai/gpt-4o-mini",
            "messages": [
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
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

                        # Parse JSON from response
                        import re

                        json_match = re.search(r"\{[\s\S]*\}", content)
                        if json_match:
                            return json.loads(json_match.group())
                    else:
                        print(f"Guardian LLM error: {resp.status}")
        except Exception as e:
            print(f"Guardian critique error: {e}")

        return None

    def _parse_critiques(self, critiques_data: list[dict]) -> list[CritiqueItem]:
        """Parse critique data into CritiqueItem objects"""
        items = []

        severity_map = {
            "CRITICAL": CritiqueSeverity.CRITICAL,
            "MAJOR": CritiqueSeverity.MAJOR,
            "MINOR": CritiqueSeverity.MINOR,
            "INFO": CritiqueSeverity.INFO,
        }

        category_map = {
            "security": CritiqueCategory.SECURITY,
            "style": CritiqueCategory.STYLE,
            "completeness": CritiqueCategory.COMPLETENESS,
            "testing": CritiqueCategory.TESTING,
            "documentation": CritiqueCategory.DOCUMENTATION,
            "architecture": CritiqueCategory.ARCHITECTURE,
            "performance": CritiqueCategory.PERFORMANCE,
        }

        for c in critiques_data:
            try:
                severity = severity_map.get(
                    c.get("severity", "MINOR").upper(), CritiqueSeverity.MINOR
                )
                category = category_map.get(
                    c.get("category", "style").lower(), CritiqueCategory.STYLE
                )

                items.append(
                    CritiqueItem(
                        category=category,
                        severity=severity,
                        message=c.get("message", ""),
                        file_path=c.get("file_path"),
                        line_number=c.get("line_number"),
                        suggestion=c.get("suggestion"),
                    )
                )
            except Exception:
                continue

        return items

    def get_quick_score(self, code: str) -> float:
        """
        Quick heuristic score without LLM
        Useful for fast automated checks
        """
        score = 1.0

        # Security checks (simple heuristics)
        if "api_key" in code.lower() or "secret" in code.lower():
            score -= 0.1
        if "password" in code.lower() and "os.getenv" not in code:
            score -= 0.2
        if "SELECT *" in code.upper():
            score -= 0.1
        if "eval(" in code:
            score -= 0.2

        # Style checks
        if len(code) > 100:
            if '"""' not in code and "'''" not in code:
                score -= 0.05
        if "def " in code:
            if ":param" not in code and "Args:" not in code:
                score -= 0.05

        return max(0.0, min(1.0, score))


class CritiqueEngine:
    """
    Critique Engine for MARS

    Manages critique loops with iteration support
    """

    def __init__(self):
        self.guardian = GuardianAgent()
        self.max_iterations = 3

    async def critique_loop(
        self,
        artifact_id: str,
        artifact_type: str,
        content: str,
        target_agent_id: str,
        file_path: str | None = None,
    ) -> CritiqueResult:
        """
        Run critique loop on an artifact
        Returns final critique result after iterations
        """
        iteration = 1
        final_result = None

        while iteration <= self.max_iterations:
            # Get critique from Guardian
            if artifact_type == "code":
                result = await self.guardian.critique_code(
                    content, file_path or "unknown", target_agent_id
                )
            elif artifact_type == "documentation":
                result = await self.guardian.critique_documentation(
                    content, file_path or "unknown", target_agent_id
                )
            else:
                # Generic critique
                result = await self.guardian.critique_code(
                    content, file_path or "unknown", target_agent_id
                )

            result.iteration = iteration
            final_result = result

            # Check if approved
            if result.mars_score >= 0.9:
                result.status = "approved"
                break
            elif result.mars_score >= 0.7:
                result.status = "accepted"
                break
            elif iteration == self.max_iterations:
                result.status = "needs_revision"
                break

            iteration += 1

        return final_result

    async def quick_critique(self, content: str, artifact_type: str) -> float:
        """Quick critique returning just the score"""
        return self.guardian.get_quick_score(content)


# Singleton
_critique_engine: CritiqueEngine | None = None


def get_critique_engine() -> CritiqueEngine:
    """Get or create critique engine"""
    global _critique_engine
    if _critique_engine is None:
        _critique_engine = CritiqueEngine()
    return _critique_engine


async def critique_artifact(
    artifact_type: str,
    content: str,
    target_agent_id: str,
    file_path: str | None = None,
) -> CritiqueResult:
    """
    Convenience function to critique an artifact

    Usage:
        result = await critique_artifact(
            artifact_type="code",
            content=code_string,
            target_agent_id="AGT-002",
            file_path="backend/src/main.py"
        )
        print(f"MARS Score: {result.mars_score}")
    """
    engine = get_critique_engine()
    return await engine.critique_loop(
        artifact_id=f"crit_{hash(content[:100])}",
        artifact_type=artifact_type,
        content=content,
        target_agent_id=target_agent_id,
        file_path=file_path,
    )
