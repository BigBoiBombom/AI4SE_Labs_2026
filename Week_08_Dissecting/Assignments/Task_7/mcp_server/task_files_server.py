"""Minimal local MCP server (stdio, JSON-RPC 2.0) with one tool: list_task_files.

Standard library only. Claude Code starts it via .mcp.json in the repo root.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
PROTOCOL_VERSION = "2025-06-18"

TOOL = {
    "name": "list_task_files",
    "description": "List the files in a course task folder (Week_XX_*/Assignments/Task_N).",
    "inputSchema": {
        "type": "object",
        "properties": {
            "week": {"type": "integer", "description": "Week number, e.g. 8"},
            "task": {"type": "integer", "description": "Task number, e.g. 4"},
        },
        "required": ["week", "task"],
    },
}


def list_task_files(week: int, task: int) -> str:
    weeks = sorted(REPO_ROOT.glob(f"Week_{week:02d}_*"))
    if not weeks:
        return f"No folder for week {week}."
    folder = weeks[0] / "Assignments" / f"Task_{task}"
    if not folder.is_dir():
        return f"No folder {folder.relative_to(REPO_ROOT)}."
    files = sorted(p.name + ("/" if p.is_dir() else "") for p in folder.iterdir())
    return f"{folder.relative_to(REPO_ROOT)}:\n" + "\n".join(f"- {f}" for f in files)


def handle(msg: dict) -> dict | None:
    method, msg_id = msg.get("method"), msg.get("id")
    if msg_id is None:  # notification (e.g. notifications/initialized): no reply
        return None
    if method == "initialize":
        result = {
            "protocolVersion": msg.get("params", {}).get("protocolVersion", PROTOCOL_VERSION),
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "task-files", "version": "1.0.0"},
        }
    elif method == "tools/list":
        result = {"tools": [TOOL]}
    elif method == "tools/call":
        params = msg.get("params", {})
        if params.get("name") != TOOL["name"]:
            return {"jsonrpc": "2.0", "id": msg_id,
                    "error": {"code": -32602, "message": f"Unknown tool {params.get('name')}"}}
        args = params.get("arguments", {})
        try:
            text, is_error = list_task_files(int(args["week"]), int(args["task"])), False
        except (KeyError, ValueError) as exc:
            text, is_error = f"Bad arguments: {exc}", True
        result = {"content": [{"type": "text", "text": text}], "isError": is_error}
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc": "2.0", "id": msg_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"}}
    return {"jsonrpc": "2.0", "id": msg_id, "result": result}


def main() -> None:
    for line in sys.stdin:
        if not line.strip():
            continue
        reply = handle(json.loads(line))
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
