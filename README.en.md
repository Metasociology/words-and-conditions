# Words & Conditions

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

## What Do Humans Say, and Under What Conditions?

**What gets recorded and what gets left out? How does that depend on what we say and who is listening?**

We ask who said what to whom, under what circumstances, and how those words came to be recorded. Our starting hypothesis is that a person’s psychology and social setting jointly shape what they say and write.

We study records from across human history, including oral accounts and testimony, laws and institutional records, literature, religious texts, historical accounts, news reports and online conversations. How far can these records help us explain human behavior and social change?

[Research questions](INDEX.md) · [Research record](RESEARCH.md#en) · [Contributing](CONTRIBUTING.md#en) · [Citation](CITATION.cff) · [Licensing](LICENSING.md#en)

<a id="metasociology-research-programme--44"></a>

## Metasociology · Fourth line of research

In the example from the wom problem, two people committed the same offense. Only the one who admitted it was punished. If research findings lead to harsher punishment, who will admit fault, who will deny it and who will stay silent? Their responses can change which incidents enter the record.

Suppose fewer people admit fault. Those who stayed may now say less, or those who readily admitted their mistakes may have left. By studying who stayed and how their accounts changed, we can revisit an assumption from the first line of research. Are people really as likely as before to admit fault?

[Metasociology](https://github.com/Metasociology) · [The wom problem](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md) · [Topics in wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.md) · [wom](https://github.com/Metasociology/wom/blob/main/README.md) · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.md) · **Words & Conditions**

[Editorial and review record](RESEARCH.md#en)

## Research plan

[Principles for analyzing intuitive judgments](RESEARCH.md#principles-en) · [Distinguishing the researcher’s perspective from research evidence](RESEARCH.md#perspective-en)

For example, how can we distinguish changes in what speakers say to different audiences from changes in what they later recall?

- [Q01 · Responsibility, punishment and community](INDEX.md#q01)
- [Q02 · Interactions between groups](INDEX.md#q02)
- [Q03 · Assessing statements and moral priorities](INDEX.md#q03)
- [Q04 · Mentions and respondents](INDEX.md#q04)

In one survey the two event counts add up to 643 mentions. The possible number of people depends on how overlaps and mention order are handled. [**How many people mentioned at least one event?**](MENTIONS.md#en) · [Scope of review](MENTIONS.md#review-en)

## Checks

```sh
python -I -B tools/check_public.py
python -I -B tools/check_mentions.py
```

The local check covers links across five editions, question IDs and the structure of the evidence register. Translation accuracy and the validity of hypotheses require separate review.

[documents.tsv](documents.tsv) · [questions.tsv](questions.tsv) · [evidence.tsv](evidence.tsv)

## Research record

<details>
<summary>Writing and reviewing the initial documents</summary>

The researcher chose the name and research direction. OpenAI Codex `gpt-6.3-astra` (`ultra`) prepared the initial documentation in five languages, the index and the checks, and performed self-checks. A supporting session with the same settings proposed English names. Human translation review is pending. A separate OpenAI Codex `gpt-6.3-astra` (`ultra`) session reviewed the initial public candidate’s documents and check procedure.

</details>
