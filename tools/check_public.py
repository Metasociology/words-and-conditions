# SPDX-License-Identifier: Apache-2.0
"""Check the published research catalogue offline with the standard library."""
import csv
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LANGS = {"ko": "", "en": ".en", "ja": ".ja", "es": ".es", "pt-br": ".pt-BR"}
SIBLINGS = ("wom-research", "wom", "black-box-et-al")
ORG = "https://github.com/Metasociology/"
DOCUMENTS = ("README", "INDEX", "RESEARCH", "CONTRIBUTING", "LICENSING", "MENTIONS")
EVIDENCE = ("evidence_id question_id citation edition locator unit comparison "
            "result alternative limits review_record").split()


def require(test, message):
    if not test:
        raise ValueError(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def check_link(target, page=None):
    url = urlsplit(target)
    if url.scheme:
        require(url.scheme == "https" and url.netloc, target)
        return
    path = page if not url.path and page else (ROOT / url.path).resolve()
    require(path.is_relative_to(ROOT) and path.is_file(), target)
    rel = path.relative_to(ROOT)
    require(not any(s in rel.parts for s in ("private", "raw", "scratch")), target)
    if url.fragment:
        anchor = f'<a name="{url.fragment}"></a>'
        require(read(path).count(anchor) == 1, target)


def table(name, fields):
    with (ROOT / name).open(encoding="utf-8", newline="") as source:
        rows = csv.reader(source, delimiter="\t", strict=True)
        require(next(rows, None) == fields, name)
        result = {}
        for num, row in enumerate(rows, 2):
            location = f"{name} line {num}"
            require(len(row) == len(fields) and all(s.strip() for s in row), location)
            require(row[0] not in result, f"Duplicate ID in {location}")
            result[row[0]] = dict(zip(fields, row))
        return result


def main():
    docs = table("documents.tsv", ["id", *LANGS])
    questions = table("questions.tsv", ["question_id", "status", *LANGS])
    evidence = table("evidence.tsv", EVIDENCE)
    require(set(docs) == {d.lower() for d in DOCUMENTS}, "Document IDs")
    require({"Q01", "Q02", "Q03"} <= questions.keys(), "Missing initial question")
    require(ORG + "words-and-conditions" in read("CITATION.cff"), "Citation URL")
    links = 0
    for page in ROOT.glob("*.md"):
        body = read(page)
        for target in re.findall(r"\]\(([^)]+)\)", body):
            check_link(target, page)
            links += 1
    for lang, suffix in LANGS.items():
        for doc in DOCUMENTS:
            expected = (f"{doc}{suffix}.md" if doc in ("README", "INDEX")
                        else f"{doc}.md#{lang}")
            require(docs[doc.lower()][lang] == expected, expected)
            check_link(expected)
        home = read(f"README{suffix}.md")
        index = read(f"INDEX{suffix}.md")
        for end in LANGS.values():
            require(f"](README{end}.md)" in home, f"README languages {lang}")
            require(f"](INDEX{end}.md)" in index, f"INDEX languages {lang}")
        for repo in SIBLINGS:
            require(f"]({ORG}{repo}/blob/main/README{suffix}.md)" in home, repo)
        require(set(re.findall(r"^## (Q\d+) · ", index, re.M)) == questions.keys(), lang)
        for qid, row in questions.items():
            require(re.fullmatch(r"Q\d{2,}", qid) and row["status"] == "open", qid)
            expected = f"INDEX{suffix}.md#{qid.lower()}"
            require(row[lang] == expected and f"]({expected})" in home, expected)
            check_link(expected)
        report = f"MENTIONS.md#{lang}"
        require(f"]({report})" in home and f"]({report})" in index, report)
        check_link(f"MENTIONS.md#review-{lang}")
    for entry in evidence.values():
        require(entry["question_id"] in questions, entry["evidence_id"])
        require(not urlsplit(entry["review_record"]).scheme, entry["review_record"])
        check_link(entry["review_record"])
    print(f"{len(LANGS)} editions, {links} links, {len(questions)} questions, "
          f"{len(evidence)} reviewed evidence records")


if __name__ == "__main__":
    main()
