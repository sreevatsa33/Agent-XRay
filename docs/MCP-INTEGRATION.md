# MCP integration

Agent X-Ray includes an MCP server that exposes its static analyzer to compatible AI clients.

## Requirements

- Python 3.10 or newer
- Dependencies from `backend/requirements.txt`
- An MCP-compatible client that supports a local stdio server

## Install

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r backend/requirements.txt
```

On Windows PowerShell, activate with `.venv\\Scripts\\Activate.ps1`.

## Configure a client

Use the absolute path to this repository. Example configuration for clients that accept the common `mcpServers` format:

```json
{
  "mcpServers": {
    "agent-xray": {
      "command": "/absolute/path/to/Agent-XRay/.venv/bin/python",
      "args": ["/absolute/path/to/Agent-XRay/backend/mcp_server.py"]
    }
  }
}
```

On Windows, use the absolute path to `.venv\\Scripts\\python.exe` and the absolute path to `backend\\mcp_server.py`.

Restart or reload the client after editing its MCP configuration. The server uses stdio; do not add a shell wrapper unless your client requires one. Keep stdout reserved for MCP protocol traffic. Do not put credentials in this server configuration.

## Available tools

### `analyze_mcp_config`

Input: `config_json` — a JSON string containing `mcpServers` or `servers`.

Returns a summary, graph nodes, graph edges, and findings. Input is limited to 2 MiB.

### `get_analysis_rules`

Returns the analysis mode, supported roots, maximum input size, and limitations.

## What it does not do

- Does not start configured servers or execute their commands.
- Does not connect to configured remote endpoints.
- Does not enumerate live tools from running servers.
- Does not prove exploitability or guarantee that a configuration is secure.

The scanner only analyzes metadata present in the supplied JSON. Most client configuration files do not contain live tool schemas, so tool capability and input-schema coverage may be incomplete.

## Troubleshooting

- **Server does not appear:** verify both paths are absolute, dependencies installed into the same Python environment, and restart the client.
- **Import error for `mcp`:** run `python -m pip install -r backend/requirements.txt` using the interpreter configured in the client.
- **No tool capability findings:** the configuration may not include tool metadata. This is expected; the scanner does not connect to servers to discover tools.
- **Protocol errors:** do not print debug messages to stdout. Use stderr for diagnostics and inspect the host client's MCP logs.
