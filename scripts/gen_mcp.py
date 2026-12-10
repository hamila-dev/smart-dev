"""Generate every agent's MCP config from one server list.

Run from the smart-dev repo: python3 scripts/gen_mcp.py  (writes into project/)
Then commit, tag a release, and projects get it with `copier update`.
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "project"

# name: (kind, spec). env/header values name an environment variable.
SERVERS = {
    "context7":            ("stdio", {"command": "npx", "args": ["-y", "@upstash/context7-mcp@latest"]}),
    "github":              ("http",  {"url": "https://api.githubcopilot.com/mcp/",
                                      "headers": {"Authorization": ("Bearer ", "GITHUB_PERSONAL_ACCESS_TOKEN")}}),
    # Postgres MCP Pro via Docker: the PyPI release 0.3.0 can't install (its pinned pglast was removed).
    # The image remaps localhost to your machine. --access-mode=restricted = read-only.
    "postgres":            ("stdio", {"command": "docker",
                                      "args": ["run", "-i", "--rm", "-e", "DATABASE_URI",
                                               "crystaldba/postgres-mcp", "--access-mode=restricted"],
                                      "env": {"DATABASE_URI": "DATABASE_URI"}}),
    "21st":                ("http",  {"url": "https://21st.dev/api/mcp",
                                      "headers": {"x-api-key": ("", "API_KEY_21ST")}}),
    "playwright":          ("stdio", {"command": "npx", "args": ["-y", "@playwright/mcp@latest"]}),
    "fetch":               ("stdio", {"command": "uvx", "args": ["mcp-server-fetch"]}),
    "sequential-thinking": ("stdio", {"command": "npx", "args": ["-y", "@modelcontextprotocol/server-sequential-thinking"]}),
}

def write(rel, data):
    p = ROOT / rel; p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2) + "\n")

def build(var, http_key, http_type=None, stdio_type=None):
    out = {}
    for name, (kind, s) in SERVERS.items():
        if kind == "stdio":
            e = {"command": s["command"], "args": s["args"]}
            if stdio_type: e = {"type": stdio_type, **e}
            if "env" in s: e["env"] = {k: var(v) for k, v in s["env"].items()}
        else:
            e = {http_key: s["url"], "headers": {k: pre + var(v) for k, (pre, v) in s["headers"].items()}}
            if http_type: e = {"type": http_type, **e}
        out[name] = e
    return out

# Claude Code
write(".mcp.json", {"mcpServers": build(lambda v: "${%s}" % v, "url", http_type="http")})
# Cursor
write(".cursor/mcp.json", {"mcpServers": build(lambda v: "${env:%s}" % v, "url")})
# Gemini CLI
write(".gemini/settings.json", {"context": {"fileName": "AGENTS.md"},
                                "mcpServers": build(lambda v: "$" + v, "httpUrl")})
# VS Code / Copilot: prompts for secrets once, stores them securely
ids = {}
def vs_var(v):
    ids[v] = v.lower().replace("_", "-")
    return "${input:%s}" % ids[v]
servers = build(vs_var, "url", http_type="http", stdio_type="stdio")
write(".vscode/mcp.json", {"inputs": [{"type": "promptString", "id": i, "description": v, "password": True}
                                      for v, i in ids.items()], "servers": servers})
# Codex (TOML)
lines = ["# Codex: copy these blocks into ~/.codex/config.toml",
         "# (Codex reads AGENTS.md and .agents/skills/ from the repo automatically.)", ""]
for name, (kind, s) in SERVERS.items():
    lines.append(f'[mcp_servers."{name}"]')
    if kind == "stdio":
        lines.append(f'command = "{s["command"]}"')
        lines.append("args = [" + ", ".join(json.dumps(a) for a in s["args"]) + "]")
        if "env" in s:
            lines.append("env_vars = [" + ", ".join(json.dumps(v) for v in s["env"].values()) + "]  # forwards it from your shell; or: env = { DATABASE_URI = \"postgresql://...\" }")
    else:
        lines.append(f'url = "{s["url"]}"')
        for k, (pre, v) in s["headers"].items():
            if k == "Authorization" and pre == "Bearer ":
                lines.append(f'bearer_token_env_var = "{v}"')
            else:
                lines.append(f'env_http_headers = {{ "{k}" = "{v}" }}')
    lines.append("")
(ROOT / "mcp/codex.toml").write_text("\n".join(lines))
print("generated:", ".mcp.json .cursor/mcp.json .gemini/settings.json .vscode/mcp.json mcp/codex.toml")
