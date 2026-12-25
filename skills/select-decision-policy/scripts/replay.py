"""Compare binary policies on fully labeled, action-independent outcomes.

Top-k assumes all scores in a period are known before any action is due."""
import argparse
import csv
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
import sys


def number(value):
    try:
        result = Decimal(value)
    except (InvalidOperation, TypeError):
        raise ValueError(f"invalid number {value!r}") from None
    if not result.is_finite():
        raise ValueError("expected a finite number")
    return result


def read_cases(stream):
    reader = csv.DictReader(stream)
    if sorted(reader.fieldnames or []) != ["id", "label", "period", "score"]:
        raise ValueError("expected exactly period,id,score,label")
    periods = defaultdict(list)
    seen = set()
    for row in reader:
        if None in row or any(not (x or "").strip() for x in row.values()):
            raise ValueError(f"missing or extra data at line {reader.line_num}")
        key = row["id"].strip()
        if key in seen or row["label"] not in ("0", "1"):
            raise ValueError(f"duplicate decision or invalid label at line {reader.line_num}")
        seen.add(key)
        periods[row["period"].strip()].append((key, number(row["score"]), int(row["label"])))
    if not seen:
        raise ValueError("empty input")
    return periods


def compare(periods, capacity, fp, fn, thresholds, floor=None):
    if capacity < 0 or min(fp, fn) < 0:
        raise ValueError("costs and capacity must be nonnegative")
    policies = [("none", lambda i, score: False), ("top-k", lambda i, score: i < capacity)]
    policies.extend((f">={t}", lambda i, score, t=t: score >= t) for t in thresholds)
    if floor is not None:
        policies.append((f"top-k>={floor}", lambda i, score: i < capacity and score >= floor))
    ordered = [sorted(rows, key=lambda row: (row[1].copy_negate(), row[0]))
               for rows in periods.values()]
    for name, take in policies:
        counts = Counter()
        overload = []
        for rows in ordered:
            actions = 0
            for i, (_, score, label) in enumerate(rows):
                act = take(i, score)
                actions += act
                counts[act, label] += 1
            overload.append(max(0, actions - capacity))
        false, missed = counts[True, 0], counts[False, 1]
        yield dict(policy=name, actions=false + counts[True, 1], fp=false, fn=missed,
                   loss=fp * false + fn * missed, total_overflow=sum(overload),
                   worst_overflow=max(overload))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", help="CSV with period,id,score,label")
    parser.add_argument("--fp", type=number, required=True, help="false alarm cost")
    parser.add_argument("--fn", type=number, required=True, help="missed positive cost")
    parser.add_argument("--capacity", type=int, required=True, help="slots per period")
    parser.add_argument("--thresholds", nargs="+", type=number, required=True)
    parser.add_argument("--floor", type=number, help="also compare capped selection with this inclusive minimum score")
    args = parser.parse_args()
    try:
        with open(args.cases, newline="", encoding="utf-8-sig") as stream:
            periods = read_cases(stream)
        results = list(compare(periods, args.capacity, args.fp, args.fn, args.thresholds, args.floor))
    except (OSError, ValueError, csv.Error, ArithmeticError) as exc:
        parser.error(str(exc))
    out = csv.DictWriter(sys.stdout, fieldnames=list(results[0]))
    out.writeheader()
    out.writerows(results)


if __name__ == "__main__":
    main()
