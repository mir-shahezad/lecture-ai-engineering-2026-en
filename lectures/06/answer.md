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

- Level attempted (Basic / Implementation / Advanced) — Basic
- What you did — In `app/mcp_server.py`, replaced the `# TODO(Basic homework)` line with `server.tool()(tools.get_lecture_summary)`, so the glossary MCP server exposes a second tool. The exercise changes were committed first, so `git status` showed only `app/mcp_server.py` modified.
- Results —
  - `--list-tools` now shows 8 tools, including `glossary_get_lecture_summary`.
  - `uv run python -m app.mcp_agent --trace "What will we learn in Lecture 02?"` called `glossary_get_lecture_summary({'lecture': 2})` and answered from the summary (Fine-Tuning and LoRA: SFT, PEFT/LoRA, QLoRA, overfitting). Usage: input 5,774 / output 354 tokens.
  - `uv run pytest -q`: 25 passed.
- Observations and questions —
  - One line was enough: the existing `get_lecture_summary` function in `app/tools.py` became an MCP tool, and the agent picked it with no prompt change. The function's docstring serves as the tool description the model sees.
  - Before the change, the same question could not use a summary tool. The glossary tool only matches terms.
  - In my shell, plain `pytest` reported 8 errors (`PermissionError` on the default temp folder, also present without my edit). Running with `--basetemp=.pytest_tmp` passed all 25 tests.
