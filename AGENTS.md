# Working with Words & Conditions

Read [the research record](RESEARCH.md#en), [the question index](INDEX.en.md) and [the contribution guide](CONTRIBUTING.md#en) before proposing edits. Match the requested language via [documents.tsv](documents.tsv). Preserve unrelated work and check for an existing pull request first.

## Research and evidence

- Read UTF-8 TSV files by header. Follow `question_id` in [questions.tsv](questions.tsv) to its language-specific anchor. IDs are permanent. An open question is a research proposal.
- [evidence.tsv](evidence.tsv) contains reviewed evidence only. A header without rows means no published evidence yet. Use one row per finding and source edition. Link a stable evidence ID to a question ID, citation and edition. Give an exact page, table or section, observational unit, comparison, reported result, alternative explanation, limitations and the path to a public review record.
- Distinguish the expression, the context of its production, the surviving record and the analyst’s inference. Check the original psychology or sociology research. Identify shared source material and conflicting findings. Do not infer intent or moral standing from tone or group membership alone.
- Report which assumptions can be checked mechanically, which require empirical evidence and which require interpretation. Keep an unresolved source or disputed reading explicit.

## Publication

- Publish original descriptions and bibliographic references. Keep raw sources, transcripts, private notes, local paths, personal details, credentials and access history out of Git and automated checks. Do not send materials to an external model or spend credits.
- Update all five editions together. Keep distinctions, scope, numbers and uncertainty aligned. Record the rationale, limitations, actual AI provider, tool, model, reasoning effort, roles and review status. Mark unavailable details as unknown.
- Run `python -I -B tools/check_public.py` from the root with Python 3.12. Inspect the staged diff and obtain a separate review before publishing. Check the workflow at the published commit. Passing these checks does not establish translation equivalence or empirical validity.
