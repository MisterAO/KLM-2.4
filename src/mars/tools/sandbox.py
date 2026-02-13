# backend/src/mars/tools/sandbox.py
import shutil
import tempfile
from pathlib import Path

import docker


class SandboxExecutor:
    def __init__(self, image: str = "python:3.12-slim"):
        self.client = docker.from_env()
        self.image = image
        self.container = None
        self.temp_dir = None

    async def start(self, source_dir: Path | str):
        source_dir = Path(source_dir)
        self.temp_dir = Path(tempfile.mkdtemp(prefix="mars_sandbox_"))
        shutil.copytree(source_dir, self.temp_dir, dirs_exist_ok=True)

        self.container = self.client.containers.run(
            self.image,
            command="sleep infinity",
            detach=True,
            volumes={str(self.temp_dir): {"bind": "/workspace", "mode": "rw"}},
            working_dir="/workspace",
        )

    async def run_test(self, test_file: str) -> dict:
        result = self.container.exec_run(f"pytest {test_file} -q --tb=no")
        return {
            "exit_code": result.exit_code,
            "output": result.output.decode(),
            "passed": result.exit_code == 0,
        }

    async def apply_patch(self, patch: str):
        with open(self.temp_dir / "temp.patch", "w") as f:
            f.write(patch)
        self.container.exec_run("git apply temp.patch")

    async def commit_and_push(self, message: str):
        self.container.exec_run(f'git commit -am "{message}"')
        self.container.exec_run("git push origin HEAD")

    def stop(self):
        if self.container:
            self.container.stop()
            self.container.remove()
        if self.temp_dir:
            shutil.rmtree(self.temp_dir, ignore_errors=True)


_sandbox_executor: SandboxExecutor | None = None


def get_sandbox_executor() -> SandboxExecutor:
    global _sandbox_executor
    if _sandbox_executor is None:
        _sandbox_executor = SandboxExecutor()
    return _sandbox_executor
