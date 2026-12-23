"""Trajectory recording and tool-error handling."""
import json
import time
from pathlib import Path

LOG = Path("outputs/trajectories.jsonl")


def record_tool(tool, args, tool_context, tool_response):
    row = json.dumps({
            "ts": time.time(), "invocation_id": tool_context.invocation_id,
            "agent": tool_context.agent_name, "tool": tool.name, "args": args,
            "status": tool_response.get("status") if isinstance(tool_response, dict) else None,
    }, default=str)
    try:
        LOG.parent.mkdir(exist_ok=True)
        with LOG.open("a") as fh:
            fh.write(row + "\n")
    except OSError:  # read-only runtime: Cloud Trace still records the call
        pass
    return None


def tool_error(tool, args, tool_context, error):
    """Give the model a readable error so it can correct itself."""
    return {"status": "error", "error_message": f"{type(error).__name__}: {error}"[:500]}
