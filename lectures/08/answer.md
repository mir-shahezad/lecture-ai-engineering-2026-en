# Lecture 08 answers

## Exercise

<!-- Leave incomplete steps blank. -->

- STEP 1–3 decisions (pass / fail):
  - STEP 1 baseline and retry: 39 unit tests passed, but the live gate failed one of three cases (pass rate 0.67).
  - STEP 2 without the citation instruction: 39 unit tests passed, but all three live cases failed (pass rate 0.00).
  - STEP 3 restored: the instruction fingerprint returned to `28311a20723b`; 39 unit tests passed, but the live gate again failed one case (pass rate 0.67).
- Why STEP 2 failed, based on the runs and traces: Search succeeded for all cases, but no answer passed the gate's citation and expected-lecture checks. A baseline Lecture 02 trace showed that `search_materials` returned relevant evidence and a citation label, while the answer used a different format. The baseline already failed one citation check, and model output varies, so the results do not prove the instruction change alone caused every failure.
- Notes or questions: In the baseline and restored runs, Lecture 02 cited a slide or pages in a format the gate does not recognize. The gate checks formatting and tool use, not whether the answer is semantically correct. Reference data, tools and evaluation set fingerprints also differed from the instructor's baseline.

## Homework

<!-- Complete one level. -->

- Level (Basic / Implementation / Advanced): Implementation
- What you did: Added `cited_pages_retrieved` to the quality gate. It compares recognized lecture/page citations, including lists and ranges, against retrieved lecture/displayed-page pairs. The primary citation label determines the displayed page. Registered the check, updated the rule description, and added offline tests.
- Results: The specified example for Lecture 2 page 52 returned `True` when page 52 was retrieved; page 99 returned `False`. The offline Stage 0 passed all 41 tests. In the live `new-rule` run, Lectures 01 and 03 passed all checks; Lecture 02 failed its existing citation and expected-lecture checks and the new rule. Overall pass rate was 0.67, so the full gate did not pass.
- Notes or questions: The new rule fails when there are no recognized citations; the Lecture 02 failure does not establish that an invented page was cited. Citation formats outside the existing parser remain a limitation. AI helped investigate and implement the rule; I ran the live evaluations and inspected an MLflow trace.
