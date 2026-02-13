"""
KLM V2 Phase 2: Codebase-Aware Agents
Agents that can read, understand, and work with your codebase
"""

import os
import sys
from pathlib import Path
from typing import List, Dict, Optional, Any
from dataclasses import dataclass
from datetime import datetime
import json
import subprocess
import aiofiles

# Find actual project root (where AGENTS.md or pyproject.toml exists)
current = Path(__file__).resolve()
for _ in range(5):  # Check up to 5 levels up
    if (current / "AGENTS.md").exists() or (current / "pyproject.toml").exists():
        project_root = current
        break
    current = current.parent
else:
    project_root = Path(__file__).parent.parent  # Fallback

sys.path.insert(0, str(project_root))


# ============ PROJECT STRUCTURE ============


@dataclass
class ProjectInfo:
    """Information about the project"""

    name: str
    root: Path
    backend_path: Path
    frontend_path: Path
    docs_path: Path
    sop_path: Path
    structure: Dict[str, Any]

    @classmethod
    def from_root(cls, root: Path) -> "ProjectInfo":
        """Scan project and build structure"""
        structure = cls._scan_directory(root)

        return cls(
            name="KLM V2",
            root=root,
            backend_path=root / "backend",
            frontend_path=root / "frontend",
            docs_path=root / "docs",
            sop_path=root / "40-SOPs",
            structure=structure,
        )

    @staticmethod
    def _scan_directory(path: Path, depth: int = 3) -> Dict:
        """Scan directory and return structure"""
        if depth <= 0:
            return {"type": "dir", "name": path.name}

        structure = {"type": "dir", "name": path.name, "children": []}

        try:
            items = sorted(path.iterdir())
            for item in items[:20]:  # Limit to 20 items per dir
                if item.name.startswith("."):
                    continue
                if item.is_dir():
                    structure["children"].append(
                        ProjectInfo._scan_directory(item, depth - 1)
                    )
                else:
                    structure["children"].append(
                        {"type": "file", "name": item.name, "ext": item.suffix}
                    )
        except PermissionError:
            pass

        return structure


# ============ CODEBASE READER ============


class CodebaseReader:
    """Read and analyze codebase"""

    def __init__(self, root_path: str = None):
        self.root = Path(root_path) if root_path else project_root
        self.project_info = ProjectInfo.from_root(self.root)
        self.file_cache = {}

    async def read_file(self, filepath: str, max_lines: int = 500) -> Dict[str, Any]:
        """Read a file and return contents"""
        path = Path(filepath)

        # If relative, make absolute from root
        if not path.is_absolute():
            path = self.root / path

        try:
            async with aiofiles.open(path, "r", encoding="utf-8") as f:
                content = await f.read()

            lines = content.split("\n")

            return {
                "success": True,
                "path": str(path),
                "name": path.name,
                "size": len(content),
                "lines": len(lines),
                "content": content[:10000] if len(content) > 10000 else content,
                "preview": content[:500],
            }
        except FileNotFoundError:
            return {"success": False, "error": "File not found", "path": str(path)}
        except Exception as e:
            return {"success": False, "error": str(e), "path": str(path)}

    async def search_files(
        self, pattern: str, file_types: List[str] = None
    ) -> List[Dict]:
        """Search for pattern in files"""
        results = []
        file_types = file_types or [".py", ".md", ".txt", ".json", ".yml", ".yaml"]

        try:
            for path in self.root.rglob("*"):
                if path.is_file() and path.suffix in file_types:
                    try:
                        content = path.read_text(encoding="utf-8", errors="ignore")
                        if pattern.lower() in content.lower():
                            # Get matching lines
                            lines = content.split("\n")
                            matches = []
                            for i, line in enumerate(lines, 1):
                                if pattern.lower() in line.lower():
                                    matches.append({"line": i, "text": line[:200]})

                            results.append(
                                {
                                    "path": str(path),
                                    "name": path.name,
                                    "matches": matches[:10],
                                    "match_count": len(matches),
                                }
                            )
                    except:
                        pass
        except Exception as e:
            return [{"error": str(e)}]

        return results

    async def list_directory(self, path: str = ".", depth: int = 2) -> Dict:
        """List directory contents"""
        dir_path = Path(path)
        if not dir_path.is_absolute():
            dir_path = self.root / dir_path

        if not dir_path.exists():
            return {"error": "Directory not found", "path": str(dir_path)}

        items = []
        try:
            for item in sorted(dir_path.iterdir()):
                if item.name.startswith("."):
                    continue

                info = {
                    "name": item.name,
                    "type": "dir" if item.is_dir() else "file",
                    "path": str(item.relative_to(self.root))
                    if str(item).startswith(str(self.root))
                    else str(item),
                }

                if item.is_file():
                    info["size"] = item.stat().st_size
                    info["ext"] = item.suffix

                items.append(info)
        except Exception as e:
            return [{"error": str(e)}]

        return {
            "path": str(dir_path.relative_to(self.root))
            if str(dir_path).startswith(str(self.root))
            else str(dir_path),
            "items": items,
            "count": len(items),
        }

    def get_project_info(self) -> Dict:
        """Get project summary"""
        return {
            "name": self.project_info.name,
            "root": str(self.project_info.root),
            "backend_exists": self.project_info.backend_path.exists(),
            "frontend_exists": self.project_info.frontend_path.exists(),
            "docs_exists": self.project_info.docs_path.exists(),
            "sop_exists": self.project_info.sop_path.exists(),
        }

    async def get_file_tree(self, path: str = ".", max_depth: int = 3) -> Dict:
        """Get file tree"""
        dir_path = Path(path)
        if not dir_path.is_absolute():
            dir_path = self.root / dir_path

        return self._build_tree(dir_path, max_depth)

    def _build_tree(self, path: Path, depth: int, current_depth: int = 0) -> Dict:
        """Build tree structure"""
        if current_depth >= depth:
            return {"name": path.name, "type": "dir", "truncated": True}

        try:
            items = []
            for item in sorted(path.iterdir()):
                if item.name.startswith("."):
                    continue

                if item.is_dir():
                    items.append(self._build_tree(item, depth, current_depth + 1))
                else:
                    items.append(
                        {"name": item.name, "type": "file", "ext": item.suffix}
                    )

            return {
                "name": path.name,
                "type": "dir",
                "children": items,
                "count": len(items),
            }
        except:
            return {"name": path.name, "type": "dir", "error": "Cannot read"}

    async def get_recent_files(self, count: int = 10) -> List[Dict]:
        """Get recently modified files"""
        files = []

        try:
            for path in self.root.rglob("*"):
                if path.is_file() and not path.name.startswith("."):
                    try:
                        mtime = path.stat().st_mtime
                        files.append(
                            {
                                "path": str(path.relative_to(self.root)),
                                "name": path.name,
                                "modified": datetime.fromtimestamp(mtime).strftime(
                                    "%Y-%m-%d %H:%M"
                                ),
                                "ext": path.suffix,
                            }
                        )
                    except:
                        pass

            # Sort by modified time
            files.sort(key=lambda x: x["modified"], reverse=True)
            return files[:count]
        except Exception as e:
            return [{"error": str(e)}]

    async def run_git_command(self, command: str) -> Dict:
        """Run a git command"""
        try:
            result = subprocess.run(
                command, shell=True, capture_output=True, text=True, cwd=str(self.root)
            )

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode,
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    async def git_status(self) -> Dict:
        """Get git status"""
        return await self.run_git_command("git status --short")

    async def git_log(self, count: int = 10) -> Dict:
        """Get recent commits"""
        return await self.run_git_command(f"git log --oneline -n {count}")


# ============ CODEBASE-AWARE AGENT ============


class CodebaseAgent:
    """An AI agent that understands your codebase"""

    def __init__(self, name: str, role: str, system_prompt: str, api_key: str = None):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        self.reader = CodebaseReader()

        # Extend system prompt with codebase knowledge
        self.system_prompt += f"""

You have access to the KLM V2 codebase. You can:
1. Read any file in the project
2. Search for patterns in code
3. List directories and get file tree
4. Get project structure
5. Run git commands
6. Understand project architecture

Your project root: {self.reader.root}

When users ask about code:
- Read the relevant files first
- Understand the context
- Provide accurate, helpful answers

When asked to modify code:
- Read the current implementation
- Understand the structure
- Provide clear suggestions or changes
"""

    async def chat(self, message: str, history: List[Dict] = None) -> str:
        """Process message with codebase awareness"""

        # Check if user wants to read/search files
        message_lower = message.lower()

        # Handle codebase queries
        if "read" in message_lower or "show me" in message_lower:
            if "file" in message_lower or any(
                ext in message_lower for ext in [".py", ".md", ".txt", ".json"]
            ):
                # Extract filename
                for word in message.split():
                    if "." in word or "/" in word:
                        result = await self.reader.read_file(word)
                        if result["success"]:
                            return f"I found the file!\n\n**{result['name']}** ({result['lines']} lines)\n\n{result['content'][:3000]}"

            elif (
                "directory" in message_lower
                or "folder" in message_lower
                or "list" in message_lower
            ):
                path = "."
                for word in message.split():
                    if "/" in word or word in ["backend", "frontend", "docs"]:
                        path = word
                        break
                result = await self.reader.list_directory(path)
                if "items" in result:
                    items = "\n".join([f"- {i['name']}" for i in result["items"][:30]])
                    return f"Directory: {result['path']}\n\n{items}\n\n({result['count']} items)"

        elif (
            "search" in message_lower
            or "find" in message_lower
            or "where" in message_lower
        ):
            # Extract search pattern
            pattern = (
                message_lower.replace("search", "")
                .replace("find", "")
                .replace("where", "")
                .strip()
            )
            pattern = pattern.strip("'\"")
            if pattern and len(pattern) > 2:
                results = await self.reader.search_files(pattern)
                if results and "error" not in results[0]:
                    if len(results) == 0:
                        return f"No files found containing '{pattern}'"
                    response = f"Found {len(results)} files containing '{pattern}':\n\n"
                    for r in results[:10]:
                        response += f"**{r['path']}** ({r['match_count']} matches)\n"
                        if r["matches"]:
                            for m in r["matches"][:3]:
                                response += (
                                    f"  Line {m['line']}: {m['text'][:100]}...\n"
                                )
                        response += "\n"
                    return response
                elif "error" in results[0]:
                    return f"Search error: {results[0]['error']}"

        elif (
            "tree" in message_lower
            or "structure" in message_lower
            or "files" in message_lower
        ):
            path = "."
            for word in message.split():
                if "/" in word or word in ["backend", "frontend"]:
                    path = word
                    break
            tree = await self.reader.get_file_tree(path)
            return f"Project structure:\n\n{tree}"

        elif "git" in message_lower or "commit" in message_lower:
            if "log" in message_lower or "recent" in message_lower:
                result = await self.reader.git_log()
                if result["success"]:
                    return f"Recent commits:\n\n{result['stdout']}"
            else:
                result = await self.reader.git_status()
                if result["success"]:
                    return f"Git status:\n\n{result['stdout']}"

        elif "recent" in message_lower or "last" in message_lower:
            files = await self.reader.get_recent_files()
            if files and "error" not in files[0]:
                response = "Recently modified files:\n\n"
                for f in files[:10]:
                    response += f"- {f['path']} ({f['modified']})\n"
                return response

        elif "project" in message_lower or "about" in message_lower:
            info = self.reader.get_project_info()
            return f"KLM V2 Project Info:\n\n- Root: {info['root']}\n- Backend: {'✅' if info['backend_exists'] else '❌'}\n- Frontend: {'✅' if info['frontend_exists'] else '❌'}\n- Docs: {'✅' if info['docs_exists'] else '❌'}\n- SOPs: {'✅' if info['sop_exists'] else '❌'}"

        # Default: route to OpenRouter for general chat
        return await self._route_to_ai(message, history)

    async def _route_to_ai(self, message: str, history: List[Dict] = None) -> str:
        """Route to OpenRouter"""
        try:
            import aiohttp

            url = "https://openrouter.ai/api/v1/chat/completions"
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            }

            messages = [{"role": "system", "content": self.system_prompt}]

            if history:
                messages.extend(history[-10:])

            messages.append({"role": "user", "content": message})

            payload = {
                "model": "openai/gpt-4o-mini",
                "messages": messages,
                "temperature": 0.7,
            }

            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=payload) as resp:
                    if resp.status == 200:
                        result = await resp.json()
                        return result["choices"][0]["message"]["content"]
                    else:
                        return f"AI service error: {resp.status}"
        except Exception as e:
            return f"Error: {str(e)}"


# ============ CONVENIENCE FUNCTIONS ============


async def create_codebase_agent(
    name: str, role: str, system_prompt: str
) -> CodebaseAgent:
    """Create a codebase-aware agent"""
    return CodebaseAgent(name, role, system_prompt)


async def read_file(filepath: str) -> Dict:
    """Quick file read"""
    reader = CodebaseReader()
    return await reader.read_file(filepath)


async def search_codebase(pattern: str) -> List[Dict]:
    """Quick search"""
    reader = CodebaseReader()
    return await reader.search_files(pattern)


async def get_structure(path: str = ".") -> Dict:
    """Get directory structure"""
    reader = CodebaseReader()
    return await reader.get_file_tree(path)


async def get_project_info() -> Dict:
    """Get project info"""
    reader = CodebaseReader()
    return reader.get_project_info()


# ============ MAIN ============

if __name__ == "__main__":
    import asyncio

    async def test():
        print("=" * 60)
        print("Phase 2: Codebase-Aware Agents Test")
        print("=" * 60)

        reader = CodebaseReader()

        # Test 1: Project info
        print("\n[1] Getting project info...")
        info = reader.get_project_info()
        print(f"    Project: {info['name']}")
        print(f"    Backend: {'✅' if info['backend_exists'] else '❌'}")

        # Test 2: List directory
        print("\n[2] Listing backend directory...")
        result = await reader.list_directory("backend")
        if "items" in result:
            print(f"    Found {result['count']} items")

        # Test 3: Read a file
        print("\n[3] Reading pyproject.toml...")
        result = await reader.read_file("pyproject.toml")
        if result["success"]:
            print(f"    Lines: {result['lines']}")
            print(f"    Preview: {result['preview'][:100]}...")

        # Test 4: Git status
        print("\n[4] Git status...")
        status = await reader.git_status()
        if status["success"]:
            print(f"    Clean: {'✅' if not status['stdout'] else '❌'}")

        # Test 5: Search
        print("\n[5] Searching for 'FastAPI'...")
        results = await reader.search_files("FastAPI")
        print(f"    Found {len(results)} files")

        # Test 6: Create agent
        print("\n[6] Creating CodebaseAgent...")
        agent = await create_codebase_agent(
            name="TestAgent", role="Tester", system_prompt="You are a test agent."
        )
        print(f"    Agent created: {agent.name}")

        print("\n" + "=" * 60)
        print("Phase 2 is ready!")
        print("=" * 60)

    asyncio.run(test())
