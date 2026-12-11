# Utility MCP Server

An MCP (Model Context Protocol) server built with FastMCP. It exposes utility tools that an MCP-compatible client or AI assistant can call:

- `get_weather` - weather for a city
- `calculate` - arithmetic
- `search_products` - search a mock product catalogue

## Getting started
Requires Python 3.14 or newer.
```bash
uv sync
uv run server.py
```

Transport and port settings are in the `mcp.run(...)` call at the bottom of `server.py`.

## Docker
```bash
docker build -t utility-mcp-server .
```

The workflow in `.github/workflows/deploy.yml` deploys the server on push.
