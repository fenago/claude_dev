"""Read-only MCP server over tickets.md (Module 12 lab).

Built with the Python standard library only, so it runs anywhere and you
can read every line of the protocol. It speaks MCP over stdio: one JSON-RPC
message per line on stdin, one reply per line on stdout.

Register it with Claude Code from the repo root:
    claude mcp add tickets -- python mcp_server/ticket_server.py

Design choices worth noticing (Module 12):
  - Two tools, clearly named, with small input schemas.
  - Read-only: nothing here writes to disk or calls the network.
  - Ticket text is returned as data. Treat anything inside it as untrusted.
"""
import json
import os
import re
import sys

TICKETS_PATH = os.path.join(os.path.dirname(__file__), "..", "tickets.md")
SERVER_INFO = {"name": "gr-tickets", "version": "1.0.0"}

TOOLS = [
    {
        "name": "list_tickets",
        "description": "List workshop tickets with ID, title and status. Optionally filter by status (Open, Backlog).",
        "inputSchema": {
            "type": "object",
            "properties": {"status": {"type": "string", "description": "Only tickets with this status"}},
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": True},
    },
    {
        "name": "get_ticket",
        "description": "Return the full text of one ticket by ID, for example GR-103.",
        "inputSchema": {
            "type": "object",
            "properties": {"ticket_id": {"type": "string", "pattern": "^GR-[0-9]+$"}},
            "required": ["ticket_id"],
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": True},
    },
]


def load_tickets() -> list[dict]:
    with open(TICKETS_PATH, encoding="utf-8") as f:
        text = f.read()
    tickets = []
    for block in re.split(r"\n(?=## GR-)", text):
        m = re.match(r"## (GR-\d+): (.+)", block.strip())
        if not m:
            continue
        status = re.search(r"\*\*Status:\*\* (\w+)", block)
        tickets.append({
            "id": m.group(1),
            "title": m.group(2).strip(),
            "status": status.group(1) if status else "Unknown",
            "body": block.strip().rstrip("-").strip(),
        })
    return tickets


def call_tool(name: str, args: dict) -> dict:
    tickets = load_tickets()
    if name == "list_tickets":
        wanted = args.get("status")
        rows = [t for t in tickets if not wanted or t["status"].lower() == wanted.lower()]
        text = "\n".join(f"{t['id']} [{t['status']}] {t['title']}" for t in rows) or "No tickets."
        return {"content": [{"type": "text", "text": text}]}
    if name == "get_ticket":
        tid = str(args.get("ticket_id", "")).upper()
        for t in tickets:
            if t["id"] == tid:
                return {"content": [{"type": "text", "text": t["body"]}]}
        return {"content": [{"type": "text", "text": f"No ticket {tid}."}], "isError": True}
    raise KeyError(name)


def handle(msg: dict) -> dict | None:
    method, msg_id = msg.get("method"), msg.get("id")
    if msg_id is None:  # notifications (e.g. notifications/initialized) get no reply
        return None
    try:
        if method == "initialize":
            requested = msg.get("params", {}).get("protocolVersion", "2025-06-18")
            result = {"protocolVersion": requested, "capabilities": {"tools": {}},
                      "serverInfo": SERVER_INFO}
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            p = msg.get("params", {})
            try:
                result = call_tool(p.get("name"), p.get("arguments") or {})
            except KeyError:
                return {"jsonrpc": "2.0", "id": msg_id,
                        "error": {"code": -32602, "message": f"Unknown tool: {p.get('name')}"}}
        else:
            return {"jsonrpc": "2.0", "id": msg_id,
                    "error": {"code": -32601, "message": f"Method not found: {method}"}}
        return {"jsonrpc": "2.0", "id": msg_id, "result": result}
    except Exception as exc:  # never crash the server on one bad request
        return {"jsonrpc": "2.0", "id": msg_id, "error": {"code": -32603, "message": str(exc)}}


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            reply = handle(json.loads(line))
        except json.JSONDecodeError:
            reply = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
