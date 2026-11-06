"""MCP stdio server exposing Agent X-Ray's static configuration analyzer."""

import json
from typing import Any

from mcp.server.fastmcp import FastMCP

from scanner import scan_config

MAX_CONFIG_BYTES = 2 * 1024 * 1024

mcp = FastMCP(
    "Agent X-Ray",
    instructions=(
        "Use Agent X-Ray to statically review MCP client configuration JSON. "
        "The analyzer never launches configured servers or contacts their endpoints. "
        "Treat findings as heuristic review signals, verify them against the actual "
        "server implementation, and never describe a clean result as proof of security."
    ),
)


@mcp.tool()
def analyze_mcp_config(config_json: str) -> dict[str, Any]:
    """Analyze an MCP configuration JSON string and return graph data and findings.

    Accepts an object containing `mcpServers` or `servers`. The input is limited
    to 2 MiB. No configured command, process, or remote endpoint is executed.
    """
    if not isinstance(config_json, str):
        raise ValueError("config_json must be a JSON string.")
    if len(config_json.encode("utf-8")) > MAX_CONFIG_BYTES:
        raise ValueError("Configuration exceeds the 2 MiB limit.")
    try:
        config = json.loads(config_json)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON at line {exc.lineno}, column {exc.colno}.") from exc
    return scan_config(config)


@mcp.tool()
def get_analysis_rules() -> dict[str, Any]:
    """Return the analysis mode, supported inputs, and important limitations."""
    return {
        "analysis_mode": "static_heuristic",
        "supported_roots": ["mcpServers", "servers"],
        "executes_agent_code": False,
        "contacts_configured_endpoints": False,
        "maximum_input_bytes": MAX_CONFIG_BYTES,
        "limitations": [
            "Capability matches depend on supplied tool names and descriptions.",
            "Input-schema matches are low-confidence review signals.",
            "Configuration metadata may omit tools exposed at runtime.",
            "Findings do not prove exploitability and require human verification.",
            "A clean scan is not a security guarantee.",
        ],
    }


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
