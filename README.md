# 🛡️ SentinelMCP: An MCP Security Proxy

> Securing the bridge between AI and your data — one request at a time.

## What is SentinelMCP?
SentinelMCP is a security layer that stands between an AI assistant and your sensitive data. Instead of the AI directly accessing your files, every request goes through SentinelMCP first. It hides private information before the AI sees anything, detects and neutralizes hidden attacks, and records every action so you always know what the AI was doing.

## Features
- **Path Traversal Protection** — Blocks `../` escape attempts before the file system is touched
- **PII Masking** — Redacts emails, IP addresses and phone numbers before AI sees the data
- **Prompt Injection Detection** — Detects hidden attack commands inside log files
- **Deception Response** — Feeds attackers convincing fake data instead of revealing the block
- **Audit Logging** — Every request timestamped and recorded for full visibility

## Tech Stack
- Python
- MCP SDK (FastMCP)
- Regex for pattern matching
- JSON-RPC over stdio

## How It Works
1. AI assistant sends a request to SentinelMCP
2. SentinelMCP checks the path for traversal attacks
3. File content is scanned for injection attacks
4. If attack detected — decoy response is returned
5. If clean — PII is masked and safe data is sent to AI
6. Every action is recorded in audit.log

## Setup
1. Clone the repo
2. Install dependencies: `pip install mcp`
3. Add your log files to the `safe_zone/` folder
4. Connect to Claude Desktop via `claude_desktop_config.json`
5. Run and start analyzing logs securely

## Demo
Claude Desktop connected to SentinelMCP analyzing a log file with hidden injection attack — Claude receives decoy data and never sees the real sensitive content.