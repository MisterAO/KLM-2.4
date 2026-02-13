# backend/src/mars/guardian_loop.py
import ast
import re
from pathlib import Path

from .infrastructure.event_bus import get_event_bus
from .tools.sandbox import get_sandbox_executor

bus = get_event_bus()
sandbox = get_sandbox_executor()


def extract_failing_test_and_location(error_log: str) -> tuple[str, str | None]:
    match = re.search(r"tests/(\w+\.py)::(\w+).*line (\d+)", error_log)
    if match:
        file, test_name, line = match.groups()
        return f"tests/{file}", line
    match = re.search(r"tests/([\w/]+\.py)", error_log)
    return match.group(1) if match else "tests/test_unknown.py", None


async def analyze_with_ast(code_snippet: str, error_line: str | None) -> dict:
    try:
        tree = ast.parse(code_snippet)
        for node in ast.walk(tree):
            if (
                isinstance(node, (ast.FunctionDef, ast.ClassDef))
                and str(getattr(node, "lineno", "")) == error_line
            ):
                return {
                    "node_type": type(node).__name__,
                    "name": node.name,
                    "lineno": node.lineno,
                    "suggestion": "Check logic inside this function/class",
                }
    except SyntaxError:
        pass
    return {"suggestion": "Could not parse AST – generic fix suggested"}


async def on_test_failure(event: dict):
    error_log = event.get("error_log", "")
    commit = event.get("commit", "unknown")
    failing_test, error_line = extract_failing_test_and_location(error_log)

    print(f"[Self-Healing] Failure in {failing_test} (line {error_line})")

    try:
        from memory.project_brain import ProjectBrain

        brain = ProjectBrain()
        snippet = await brain.get_code_snippet_around(failing_test, error_line)

        ast_insight = await analyze_with_ast(snippet, error_line)

        print(f"[Self-Healing] Attempting fix for {failing_test}")

        await sandbox.start(Path.cwd())

        patch = f"Patch for {failing_test}"
        await sandbox.apply_patch(patch)

        test_result = await sandbox.run_test(failing_test)

        if test_result["passed"]:
            await sandbox.commit_and_push(f"auto-fix: {failing_test}")
            await bus.publish(
                "cicd.fix_verified", {"test": failing_test, "commit": commit}
            )
            print("[Self-Healing] Fix successful!")
        else:
            await bus.publish(
                "cicd.escalation_required",
                {"test": failing_test, "error": test_result["output"][:500]},
            )
            print("[Self-Healing] Fix failed, escalated to human")

        sandbox.stop()
    except Exception as e:
        print(f"[Self-Healing] Error: {e}")


async def start_guardian_loop():
    await bus.subscribe("cicd.failure", on_test_failure)
    print("[MARS] Guardian-Technician self-healing loop active")
