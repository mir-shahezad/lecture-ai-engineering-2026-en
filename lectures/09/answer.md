# Lecture 09 answers

<!-- Record your homework results. You may include questions and changes from the exercise. -->

## Environment

- Environment used — open-quri in GitHub Codespaces, with the Gemini course index.
- Model used in open-quri (`model=` in the `[versions]` trace line) — `gemini-3.5-flash-lite`; original prompt hash `e8bc154203bc`.

## Questions and ratings

<!-- Add as many rows as you need. -->

| # | Question | Rating (○ / △ / ×) | Brief note |
|---|---|---|---|
| 1 | What are the three homework levels in the AIE2026 course? | △ | Used “development” where the English course materials use “Advanced”; trace reported four supporting chunks. |
| 2 | What are the steps in the Lecture 08 exercise to cause and then restore a citation regression? | △ | No citations or answer-basis record; implied the restored gate would pass, unlike my actual run. |
| 3 | According to Lecture 07, how is monthly Bedrock inference cost calculated? | △ | Formula and arithmetic were correct, but the output was malformed and duplicated; trace reported two sources. |
| 4 | In Lecture 03, how does compaction differ from memory across sessions? | ○ | Correct distinction between in-session summarization and persistent memory; trace reported one source. |
| 5 | In Lecture 02, what does LoRA freeze, and what does it train? | △ | Correct basic distinction, but omitted the low-rank matrices and included an unclear sentence; trace reported one source. |
| 6 | What is retrieval-augmented generation (RAG), and why does it retrieve documents? | △ | Broadly correct definition, but the answer appeared incomplete and implied retrieval guarantees correctness; trace reported two sources. |
| 7 | What does an MCP server provide to an AI agent? | △ | Mentioned external tools and data but overemphasized command and code execution; trace reported one source. |
| 8 | What causes the Lecture 08 quality gate to fail? | △ | Explained a Stage 1 failure but omitted Stage 0 test failures; trace reported two sources. |
| 9 | What role does Amazon Cognito play in the Lecture 07 chat app? | ○ | Correctly described sign-in and token integration; trace accepted three evidence IDs and excluded two. |
| 10 | Why use retrieval instead of putting all course documents into the model’s context? | △ | Named cost and “lost in the middle,” but the explanations shown were cut off; trace accepted one evidence ID and excluded two. |

- Likely source of the issue, in a few words — Primarily answer generation or presentation; one response had no citation/evidence record. The trace excerpts alone do not establish the cause of every issue.
- Failure categories and counts — Each △ answer is assigned one primary category: incomplete explanation (questions 5, 6, 8, 10): **4**; missing citations and misleading expectation (2): **1**; malformed presentation (3): **1**; overgeneralization (7): **1**; terminology clarity (1): **1**. Total: **8 △**, **2 ○**, **0 ×**.

## Change and comparison

<!-- Required for Implementation and Advanced. Optional for Basic if you completed STEP 3. -->

- One change you made
- Questions compared
- Before — main points of the answer and `prompt=` from the trace
- After — main points of the answer and `prompt=` from the trace
- Differences, including any lack of change

## Homework

<!-- Complete any one level. -->

- Level — Basic
- Hypothesis (Implementation and Advanced)
- Results (Advanced — include times or token counts before and after)
- Observations and questions — Ten answers were rated using the original model and prompt. A separate Lecture 07 cost question failed repeatedly when the agent exceeded its six-tool-call limit; those attempts were not rated, and a shorter replacement was used. A cited PDF request also returned 404. Full-source verification remains to be completed where the cited materials could not be opened; the available trace snippets alone do not verify every claim. AI helped propose questions, ratings and classifications; I ran the questions, inspected the answers and traces, and accepted the ratings.
