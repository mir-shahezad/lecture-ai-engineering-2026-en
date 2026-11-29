"""Lecture 06 glossary and lecture summaries MCP server.

    uv run python -m app.mcp_agent --list-tools
    uv run python -m app.mcp_server --http

The first command lists tools without an API key. The second serves Streamable
HTTP at http://127.0.0.1:8000/mcp.

By default the server waits for input on stdio. MCP clients such as
app.mcp_agent launch it as a subprocess. If run directly, it will wait for input.
The functions registered in Lecture 03 are available through the same protocol
to the learning agent and to other MCP clients.
"""

import argparse

from mcp.server.mcpserver import MCPServer

from app import tools

# Server name and description, shown to clients (distinct from the "glossary" key in the configuration file)
server = MCPServer(
    "aie2026-glossary",
    instructions="Provides the glossary and session key points for AIE2026 (AI Engineering Pilot Course).",
)

# Expose the same function as in Lecture 03 as an MCP tool. Its docstring and type hints become the description
server.tool()(tools.search_glossary)

server.tool()(tools.get_lecture_summary)

MAX_QUIZ_QUESTIONS = 5


def _key_points(lecture: int) -> list[str]:
    text = (tools.DATA_DIR / "lectures" / f"{lecture:02d}.md").read_text(encoding="utf-8")
    section = text.split("## Key Points", 1)[1].split("\n## ", 1)[0]
    return [line.split(". ", 1)[1] for line in section.splitlines() if line[:1].isdigit()]


@server.tool()
def make_quiz(lecture: int, count: int = 3) -> str:
    """Make a short quiz from the key points of one session.

    Use when asked for a quiz or practice questions about a session, such as "Make a quiz for Lecture 02".
    lecture is the session number starting at 1. count is the number of questions (1 to 5, default 3).
    """
    available = sorted(int(p.stem) for p in (tools.DATA_DIR / "lectures").glob("*.md"))
    if lecture not in available:
        listed = ", ".join(str(n) for n in available)
        return f"Lecture {lecture} is not available. Choose one of these lectures: {listed}."
    if not 1 <= count <= MAX_QUIZ_QUESTIONS:
        return f"count must be between 1 and {MAX_QUIZ_QUESTIONS}, but {count} was given. Ask again with a valid count."
    points = _key_points(lecture)[:count]
    questions = [f"Q{i}. Explain in your own words: {p}" for i, p in enumerate(points, 1)]
    return f"Quiz for Lecture {lecture:02d}:\n" + "\n".join(questions)


def main() -> None:
    parser = argparse.ArgumentParser(description="Glossary MCP server")
    parser.add_argument("--http", action="store_true", help="Start with Streamable HTTP (default: stdio)")
    args = parser.parse_args()
    if args.http:
        print("Starting the MCP server at http://127.0.0.1:8000/mcp (Ctrl+C to stop)")
        server.run(transport="streamable-http")
    else:
        # With stdio, standard output carries protocol messages, so do not print to it
        server.run()


if __name__ == "__main__":
    main()
