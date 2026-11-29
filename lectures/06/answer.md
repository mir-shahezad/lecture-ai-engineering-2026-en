# Lecture 06 answers

## Exercises

<!-- Paste the original [tool call] lines. Leave unfinished steps blank. -->

- Tool name in STEP 1 — `glossary_search_glossary` (shown by `app.mcp_agent --list-tools`; `app.agent` shows only `search_materials`)
- STEP 2 [tool call] — `glossary_search_glossary({'query': 'homework levels'})`
- STEP 3 [tool call] — `fetch_fetch({'url': 'https://modelcontextprotocol.io/'})`
- STEP 4 [tool call] — `aws_aws___search_documentation({'search_phrase': 'Amazon S3 versioning overview'})`
- Observations and questions —
  - Tool names are `<config key>_<server's own tool name>`. For the AWS server this gives the odd `aws_aws___...`, because AWS's tool names already start with `aws___`.
  - Input tokens grew as servers were added: 615 (glossary only), 2,136 (fetch page content), 6,247 (AWS search results plus 7 tool descriptions). Every extra server adds tool descriptions to every request.
  - Tool descriptions are written by the server author and reach the model as-is. The fetch description contains prompt-like text ("this tool now grants you internet access"). Third-party servers should be vetted: who runs it, what data it receives, whether its tools are read-only, and whether its descriptions contain instructions.
  - The AWS server is remote, so the model's search phrase is sent to AWS. Only non-sensitive questions should be used.
  - The two-line request for S3 versioning produced two sentences, and the answer ended with "Lecture 1" because of the course agent's `INSTRUCTIONS`.

## Homework

<!-- Complete one of the Basic, Implementation, or Advanced levels. -->

- Level attempted (Basic / Implementation / Advanced) — Basic, Implementation and Advanced
- What you did — In `app/mcp_server.py`, replaced the `# TODO(Basic homework)` line with `server.tool()(tools.get_lecture_summary)`, so the glossary MCP server exposes a second tool. The exercise changes were committed first, so `git status` showed only `app/mcp_server.py` modified.
- Results —
  - `--list-tools` now shows 8 tools, including `glossary_get_lecture_summary`.
  - `uv run python -m app.mcp_agent --trace "What will we learn in Lecture 02?"` called `glossary_get_lecture_summary({'lecture': 2})` and answered from the summary (Fine-Tuning and LoRA: SFT, PEFT/LoRA, QLoRA, overfitting). Usage: input 5,774 / output 354 tokens.
  - `uv run pytest -q`: 25 passed.
- Observations and questions —
  - One line was enough: the existing `get_lecture_summary` function in `app/tools.py` became an MCP tool, and the agent picked it with no prompt change. The function's docstring serves as the tool description the model sees.
  - Before the change, the same question could not use a summary tool. The glossary tool only matches terms.
  - In my shell, plain `pytest` reported 8 errors (`PermissionError` on the default temp folder, also present without my edit). Running with `--basetemp=.pytest_tmp` passed all 25 tests.

  ### Implementation

  - What I did — `make_quiz` is not in this repo's `app/tools.py`, so I wrote a new tool in `app/mcp_server.py` with `@server.tool()`: `make_quiz(lecture, count=3)`. It builds a quiz from the numbered "Key Points" in `data/lectures/NN.md`. An unknown lecture or a `count` outside 1–5 makes it `return` a clear message (listing valid lectures, or the allowed range). Added offline tests in `tests/test_make_quiz.py`; the full suite has 30 passing tests.
  - Results (live, `--trace`) —
    - "Make a 2-question quiz for Lecture 02." called `glossary_make_quiz({'count': 2, 'lecture': 2})` and returned a 2-question quiz.
    - "Make a quiz for Lecture 99." did **not** call my tool. The model chose `glossary_get_lecture_summary({'lecture': 99})`, which returned its own "not available yet" message.
    - "Use the make_quiz tool to make a quiz for Lecture 99." called `glossary_make_quiz({'lecture': 99})`. The `[tool return]` line was `Lecture 99 is not available. Choose one of these lectures: 1, 2, 3, 4, 6.` and the model told me the valid lectures.
    - With `raise ValueError(...)` temporarily in place of the `return`, the same command showed `[tool error] glossary_make_quiz -> Error executing tool make_quiz`. I then restored `return`.
  - Observations and questions —
    - `return` vs `raise`: a returned message reaches the model in full, so it could name the valid lectures. A raised exception reaches the model only as the generic "Error executing tool make_quiz", so it could only say an error occurred and guess that the lecture may not exist. For input mistakes the model can correct, `return` a message.
    - Descriptions beat error messages: for "Make a 9-question quiz for Lecture 02." the model read "1 to 5" in my docstring and called the tool with `count: 5`, so my count message never ran. It then wrote 9 questions anyway, 4 of them its own invention rather than from the tool. Tool results need checking against what the user asked for.
    - Which tool the model picks depends on the wording of the request, as the Lecture 99 runs showed.
    - What I verified myself: the tool messages by calling the function directly and with the tests, and all four live traces above.

### Advanced

- Software compared — VS Code (GitHub Copilot agent, native Copilot configuration). Checked on 2026-11-29 (the pages show a last-updated date of 11/25/2026) from the official docs, with no hands-on test in VS Code:
  - https://code.visualstudio.com/docs/agent-customization/mcp-servers
  - https://code.visualstudio.com/docs/agents/reference/mcp-configuration
- Comparison with `app/mcp_servers.json` —

| Question | VS Code (native Copilot configuration) | This course's `app/mcp_servers.json` |
|---|---|---|
| Where does the configuration go? | `~/.copilot/mcp-config.json` (or `$COPILOT_HOME/mcp-config.json`) for all workspaces, or `.mcp.json` at the workspace root to share with a team. Also settable through the UI: **MCP: Add Server** or **Chat: Open Customizations**. | `app/mcp_servers.json`, a file inside this repo that `app/mcp_agent.py` reads |
| Top-level key | `mcpServers` | `mcpServers` (same) |
| Start a server with a command | `"type": "stdio"`, `"command"`, `"args"`, plus optional `env` and `cwd` | `"command"` and `"args"`. No `type`; the agent decides by whether `command` or `url` is present |
| Connect by URL | `"type": "http"` (Streamable HTTP) or legacy `"sse"`, with `"url"` and optional `headers` or `oauthClientId` | `"url"` only (for example `aws`) |
| Scope | Personal (all workspaces) or one project (workspace-root `.mcp.json`) | One project, and only for this course's agent |
| Extra features | `tools` list to limit which server tools are exposed, `${NAME}` environment references, sign-in/OAuth, tool-approval prompts and trust prompts | None of these. Every tool of every listed server is given to the model |

- Differences and observations —
  - The core format is the same: `mcpServers`, with a `command` plus `args` entry for local servers and a `url` entry for remote ones. So our three servers (`glossary`, `fetch`, `aws`) would work in VS Code's file almost unchanged, adding only `"type": "stdio"` or `"type": "http"`.
  - VS Code adds control that our agent lacks: a `tools` allow-list, trust and approval prompts, authentication, and environment-variable references so keys stay out of files. In our setup the model sees all 9 tools.
  - The older VS Code `.vscode/mcp.json` and profile `mcp.json` use a different top-level key (`servers`). The docs say not to use them for new Copilot configurations, so a file copied from one client may need adjusting for another.
  - The docs warn that local servers run code with your permissions and to review the publisher first. This matches what I saw with the `fetch` description and the remote `aws` server.
  - Configuration formats change between versions, so this reflects the docs on the date above only.
