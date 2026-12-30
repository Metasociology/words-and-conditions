# Words & Conditions

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

## What Do Humans Say, and Under What Conditions?

*Psychological Mechanisms and Social Environments Shaping Human Expression*

Who speaks or writes to whom, where, and under what conditions? How far can evidence about those conditions help us explain human action and social change from the words people leave behind?

The scope spans oral testimony, law and institutions, literary and religious texts, historical accounts, journalism and online exchanges across human history. Our starting hypothesis is that the psychology of those expressing themselves and the circumstances of expression jointly shape what people say and write.

[Research questions](INDEX.en.md) · [Research record](RESEARCH.md#en) · [Contributing](CONTRIBUTING.md#en) · [Citation](CITATION.cff) · [Licensing](LICENSING.md#en)

## Metasociology research programme · 4/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.en.md) · Implement measurement rules from social science papers in several languages and identify when the same inputs yield different results.
2. [wom](https://github.com/Metasociology/wom/blob/main/README.en.md) · Design a language that records assumptions behind measurement and inference alongside conclusions and evidence so that the reasoning can be checked again.
3. [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.en.md) · Compare citation links with semantic similarity between papers and examine which interpretations the context of a citation supports.
4. **Words & Conditions** · Study how psychological and social conditions interact to shape the ways people speak and write.

[Connections between studies and scope of editorial review](RESEARCH.md#en)

## Research plan

[Principles for analyzing intuitive judgments](RESEARCH.md#principles-en) · [Distinguishing the researcher’s perspective from research evidence](RESEARCH.md#perspective-en)

Our first question asks how to distinguish changes in what speakers say to different audiences from changes in what they later recall.

- [Q01 · Responsibility, punishment and community](INDEX.en.md#q01)
- [Q02 · Interactions between groups](INDEX.en.md#q02)
- [Q03 · Assessing statements and moral priorities](INDEX.en.md#q03)
- [Q04 · Mentions and respondents](INDEX.en.md#q04)

In one survey the two event counts add up to 643 mentions. The possible number of people depends on how overlaps and mention order are handled. [**How many people mentioned at least one event?**](MENTIONS.md#en) · [Scope of review](MENTIONS.md#review-en)

## Checks

```sh
python -I -B tools/check_public.py
python -I -B tools/check_mentions.py
```

The local check covers links across five editions, question IDs and the structure of the evidence register. Translation accuracy and the validity of hypotheses require separate review.

[documents.tsv](documents.tsv) · [questions.tsv](questions.tsv) · [evidence.tsv](evidence.tsv)

## Research record

The researcher chose the name and research direction. OpenAI Codex `gpt-6.3-astra` (`ultra`) prepared the initial documentation in five languages, the index and the checks, and performed self-checks. A supporting session with the same settings proposed English names. Human translation review is pending. A separate OpenAI Codex `gpt-6.3-astra` (`ultra`) session reviewed the initial public candidate’s documents and check procedure.
