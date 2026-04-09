#!/usr/bin/env python3
"""
Invoke MiniMax MCP web_search tool via stdio (newline-delimited JSON-RPC).
Usage: MINIMAX_API_KEY=xxx python3 web_search.py "your query"
"""
import subprocess
import json
import os
import sys


def main():
    api_key = os.environ.get("MINIMAX_API_KEY", "")
    if not api_key:
        print("Error: MINIMAX_API_KEY environment variable is required", file=sys.stderr)
        sys.exit(1)

    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else sys.stdin.read().strip()
    if not query:
        print("Usage: web_search.py <query>", file=sys.stderr)
        sys.exit(1)

    env = os.environ.copy()
    env["MINIMAX_API_HOST"] = env.get("MINIMAX_API_HOST", "https://api.minimaxi.com")

    messages = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2024-11-05", "capabilities": {},
            "clientInfo": {"name": "minimax-skill", "version": "1.0"},
        }},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {
            "name": "web_search",
            "arguments": {"query": query},
        }},
    ]
    stdin_data = "\n".join(json.dumps(m, ensure_ascii=False) for m in messages) + "\n"

    proc = subprocess.run(
        ["uvx", "minimax-coding-plan-mcp"],
        input=stdin_data.encode(),
        capture_output=True,
        env=env,
    )

    for line in proc.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        msg = json.loads(line)
        if msg.get("id") == 2:
            if "error" in msg:
                print(f"MCP error: {msg['error']}", file=sys.stderr)
                sys.exit(1)
            for item in msg.get("result", {}).get("content", []):
                print(item.get("text", ""))
            break


if __name__ == "__main__":
    main()
