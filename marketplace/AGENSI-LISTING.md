# Agent X-Ray — Agensi listing draft

## Short description

Map MCP server capabilities and surface configuration-level security risks before an AI agent uses them.

## Full description

Agent X-Ray is a static security review tool for Model Context Protocol (MCP) client configurations. It maps configured servers, launch processes, endpoints, environment references, credentials, and supplied tool metadata into an explorable capability graph. Its rule-based analyzer highlights risky configuration patterns and returns evidence, confidence, severity, and remediation guidance.

The Agent X-Ray MCP server makes the analyzer callable from compatible AI agents. The companion skill guides the agent through safe configuration review, prioritization, interpretation, and reporting.

### What it checks

- Shell-based launchers and command-execution signals
- Unpinned package versions
- Non-local HTTP endpoints
- Literal credential-like environment values and authentication headers
- Tool descriptions suggesting shell, filesystem, network, credential, or database capabilities
- Input-schema fields that may warrant command, path, URL, or query validation

### Included

- Agent X-Ray static analysis engine
- Local web dashboard and FastAPI upload API
- MCP stdio server with `analyze_mcp_config` and `get_analysis_rules` tools
- Agent skill definition (`SKILL.md`)
- Synthetic sample configurations and setup documentation

### Important limitations

Agent X-Ray performs static heuristic analysis only. It does not execute configured commands, launch MCP servers, connect to remote endpoints, or discover live runtime tools. Findings are review signals, not proof of exploitability. A clean scan is not a security guarantee.

## Suggested tags

MCP, AI security, agent security, developer tools, configuration audit, cybersecurity

## Suggested category

Developer Tools / Security

## Suggested pricing approach

Start with a free or low introductory price while validating installs, compatibility, and user feedback. Revisit pricing after observing actual usage and support burden.
