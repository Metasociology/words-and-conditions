# SPDX-License-Identifier: Apache-2.0
"""Reproduce the survey arithmetic from two published rows, without microdata."""

import csv
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("evidence_id event first second combined percent_reported "
          "respondents no_event_named base").split()


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def read_counts():
    with (ROOT / "mentions.tsv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t", strict=True)
        require(reader.fieldnames == FIELDS, "Unexpected columns")
        rows = list(reader)
    require([r["evidence_id"] for r in rows] == ["E01", "E02"], "Survey rows")
    for row, event in zip(rows, ("World War II", "Vietnam War"), strict=True):
        require(None not in row and all(row.values()), "Malformed row")
        require(row["event"] == event, "Event order")
        for key in FIELDS[2:]:
            if key != "percent_reported":
                row[key] = int(row[key])
                require(row[key] >= 0, key)
        require(row["first"] + row["second"] == row["combined"], event)
        require(row["respondents"] - row["no_event_named"] == row["base"] > 0,
                "Population base")
        value = Decimal(100 * row["combined"]) / row["base"]
        require(value.quantize(Decimal("0.1")) == Decimal(row["percent_reported"]),
                "Reported percentage")
    for key in ("respondents", "no_event_named", "base"):
        require(rows[0][key] == rows[1][key], "Different survey bases")
    return rows


def bounds(a, b, first_shared, second_shared):
    """Range of distinct people for fixed overlaps in the two positions.

    Assume at most one count for each event per person. The two possible
    cross-position intersections occupy disjoint cells. Each can vary
    independently while the unused counts remain in one-event cells.
    """
    k, w = first_shared, second_shared
    require(0 <= k <= min(a["first"], b["first"]), "First-position overlap")
    require(0 <= w <= min(a["second"], b["second"]), "Second-position overlap")
    total = a["combined"] + b["combined"]
    require(total <= a["base"], "This calculation assumes enough respondents")
    x = min(a["first"] - k, b["second"] - w)
    y = min(a["second"] - w, b["first"] - k)
    return total - k - w - x - y, total - k - w


def possible_counts(a, b, exclusive_first):
    result = set()
    last_k = 0 if exclusive_first else min(a["first"], b["first"])
    for k in range(last_k + 1):
        for w in range(min(a["second"], b["second"]) + 1):
            low, high = bounds(a, b, k, w)
            result.update(range(low, high + 1))
    return result


def main():
    a, b = read_counts()
    require((a["respondents"], a["no_event_named"], a["base"]) ==
            (1410, 157, 1253), "Published sample")
    require([(r["first"], r["second"]) for r in (a, b)] ==
            [(267, 100), (145, 131)], "Published position totals")
    broad = possible_counts(a, b, False)
    narrow = possible_counts(a, b, True)
    require(broad == set(range(367, 644)), "Unrestricted positions")
    require(narrow == set(range(412, 644)), "Exclusive first position")
    require(bounds(a, b, 0, 0) == (412, 643), "Exclusive in both positions")
    require(bounds(a, b, 1, 0) == (411, 642), "First overlap example")
    require(bounds(a, b, 0, 1) == (413, 642), "Second overlap example")
    for row in (a, b):
        print(row["event"], row["combined"], "/", row["base"],
              row["percent_reported"] + "%")
    print("Conditional counts, one count per person per event")
    print("Both positions unrestricted:", min(broad), "to", max(broad))
    print("Exclusive first position:", min(narrow), "to", max(narrow))
    print("The actual overlap is unknown.")


if __name__ == "__main__":
    main()
