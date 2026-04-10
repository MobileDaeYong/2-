import os
from pathlib import Path

file_read_tool = {
    "name": "file_read",
    "description": "Read the contents of a file from the filesystem.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Path to the file to read",
            },
        },
        "required": ["path"],
    },
}

file_write_tool = {
    "name": "file_write",
    "description": "Write content to a file on the filesystem.",
    "input_schema": {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Path to write the file to",
            },
            "content": {
                "type": "string",
                "description": "Content to write to the file",
            },
        },
        "required": ["path", "content"],
    },
}

_WORKSPACE = Path(os.environ.get("AGENT_WORKSPACE", "/tmp/agent_workspace"))


def _resolve_path(path: str) -> Path:
    resolved = (_WORKSPACE / path).resolve()
    if not str(resolved).startswith(str(_WORKSPACE.resolve())):
        raise PermissionError(f"Access denied: path outside workspace: {path}")
    return resolved


def execute_file_read(path: str) -> str:
    """Read a file from the agent workspace."""
    try:
        _WORKSPACE.mkdir(parents=True, exist_ok=True)
        file_path = _resolve_path(path)
        if not file_path.exists():
            return f"Error: file not found: {path}"
        if not file_path.is_file():
            return f"Error: not a file: {path}"
        content = file_path.read_text(encoding="utf-8")
        return content if content else "(empty file)"
    except PermissionError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Error reading file: {e}"


def execute_file_write(path: str, content: str) -> str:
    """Write a file to the agent workspace."""
    try:
        _WORKSPACE.mkdir(parents=True, exist_ok=True)
        file_path = _resolve_path(path)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content, encoding="utf-8")
        return f"Successfully wrote {len(content)} characters to {path}"
    except PermissionError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Error writing file: {e}"
