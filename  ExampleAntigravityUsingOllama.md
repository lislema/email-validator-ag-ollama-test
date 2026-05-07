```markdown
# Using Ollama with Antigravity IDE

## Overview

This guide covers setting up Ollama (Gemma 4) with Antigravity IDE via MCP (Model Context Protocol) to run local models for coding tasks.

---

## Step 1: Install Ollama and Pull Gemma 4

```bash
brew install ollama
ollama serve
ollama pull gemma4:26b
ollama list
```

---

## Step 2: Create MCP Server Directory

```bash
mkdir -p ~/DEV/ollama-mcp-server
cd ~/DEV/ollama-mcp-server
uv init
uv add 'mcp[cli]' python-dotenv
uv add ollama
```

---

## Step 3: MCP Server Structure

The server should have:

```
src/ollama_mcp_server/
├── __init__.py
├── __main__.py
├── server.py
├── ollama_server.py
└── prompts/
```

**Tools provided:**
- `list_ollama_models` – List local models
- `run_ollama_prompt` – Generate responses
- `create_fastagent_script` – Save reusable scripts
- `list_fastagent_scripts` – List scripts
- `run_fastagent_script` – Execute scripts
- `create_fastagent_workflow` – Create workflows
- `run_workflow` – Execute workflows
- `run_bash_command` – Run system commands
- `list_jobs`, `get_job_status`, `cancel_job` – Job control

---

## Step 4: Configure Antigravity MCP

**File:** `~/.gemini/antigravity/mcp_config.json`

```json
{
  "mcpServers": {
    "ollama": {
      "command": "/opt/homebrew/bin/uv",
      "args": [
        "--directory",
        "/Users/YOUR_USERNAME/DEV/ollama-mcp-server",
        "run",
        "python",
        "-m",
        "ollama_mcp_server"
      ],
      "env": {
        "OLLAMA_HOST": "http://127.0.0.1:11434",
        "OLLAMA_MODEL": "gemma4:26b"
      }
    }
  }
}
```

**Notes:**
- Replace `YOUR_USERNAME` with your actual username
- Find `uv` path with `which uv` (Apple Silicon: `/opt/homebrew/bin/uv`)

---

## Step 5: Activate in Antigravity

1. Restart Antigravity (`Cmd + Q`)
2. Open Agent Panel (`Cmd + L`)
3. Click `...` → **MCP Servers** → **Manage MCP Servers** → **Refresh**
4. Verify `ollama` appears as connected

---

## Step 6: Verify Connection

In Agent chat, type:

```
list_ollama_models
```

Expected output: `gemma4:26b`

---

## Step 7: Create Routing Rules (Optional)

**File:** `.agent/rules/ollama-routing.md` (in project root)

```markdown
trigger: always_on
description: Route simple tasks to Ollama

Use run_ollama_prompt for:
- Code formatting, comments, docstrings
- Boilerplate code, simple functions
- Summaries, commit messages, regex explanations

Do NOT use for:
- Architecture design, multi-file refactoring
- Complex bug fixes, security analysis
```

---

## Step 8: Usage Examples in Agent Chat

| Task | Command |
| :--- | :--- |
| Run a prompt | `run_ollama_prompt prompt="Write a Python email validator"` |
| List models | `list_ollama_models` |
| List scripts | `list_fastagent_scripts` |
| Run script | `run_fastagent_script name="basic_agent"` |
| Run workflow | `run_workflow name="code-review"` |
| Run bash command | `run_bash_command command="ls -la"` |
| Background job | `run_ollama_prompt prompt="Analyze code" background=true` |
| Check job | `get_job_status job_id="<id>"` |

---

## Troubleshooting

| Problem | Solution |
| :--- | :--- |
| `zsh: no matches found: mcp[cli]` | Use quotes: `uv add 'mcp[cli]'` |
| `No such file or directory` | Check paths in `mcp_config.json` are absolute and correct |
| `initialize: EOF` | Test manually: `cd ~/DEV/ollama-mcp-server && uv run python -m ollama_mcp_server` |
| Ollama not responding | Ensure `ollama serve` is running |
| MCP not showing in Antigravity | Restart Antigravity, check JSON syntax |

---

## Key Takeaways

- **Cannot replace main Antigravity agent** – It always uses Gemini 3 Pro
- **MCP tools are optional** – The agent decides when to use them
- **Use routing rules** to encourage local model usage for simple tasks

## Benefits

- Free local processing (saves API tokens)
- Code privacy (never leaves your machine)
- Works offline after setup

## Files Reference

| File | Location |
| :--- | :--- |
| MCP Config | `~/.gemini/antigravity/mcp_config.json` |
| Routing Rules | `.agent/rules/ollama-routing.md` |
| MCP Server | `~/DEV/ollama-mcp-server/` |
| Model Cache | `~/.ollama/models/` |

## Conclusion

You now have Ollama + Gemma 4 integrated with Antigravity. The main Gemini agent can use your local model for simple tasks, saving costs while keeping code private.
```






