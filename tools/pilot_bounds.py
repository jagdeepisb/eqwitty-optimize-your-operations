"""Describe assigned binary outcomes in matched blocks. Run on a local JSON file."""
import argparse
from fractions import Fraction
import json
from pathlib import Path


def arm_interval(counts):
    if not isinstance(counts, list) or len(counts) != 3:
        raise ValueError("Use [on time, known late, unresolved] for each assigned arm.")
    if any(type(n) is not int or n < 0 for n in counts):
        raise ValueError("Assigned counts must be nonnegative integers.")
    assigned = sum(counts)
    if assigned == 0:
        raise ValueError("An empty arm has no defined rate.")
    success, _, unresolved = counts
    return Fraction(success, assigned), Fraction(success + unresolved, assigned)


def compare_pairs(record):
    """Return exact lower/upper percentage-point differences, equally weighting pairs."""
    if not isinstance(record, dict) or set(record) != {"minimum_gain_pp", "pairs"}:
        raise ValueError("Supply minimum_gain_pp and pairs.")
    hurdle = record["minimum_gain_pp"]
    if type(hurdle) is not int or not -100 <= hurdle <= 100:
        raise ValueError("Set an integer percentage-point hurdle between -100 and 100.")
    pairs = record["pairs"]
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("Supply at least one prespecified matched pair.")
    results = {}
    for pair in pairs:
        if not isinstance(pair, dict) or set(pair) != {"id", "current", "policy"}:
            raise ValueError("Each pair requires id, current and policy.")
        label = pair["id"]
        if not isinstance(label, str) or not label.strip() or label != label.strip() or label in results or not label.isprintable():
            raise ValueError("Pair identifiers must be nonempty, trimmed and distinct.")
        c_lo, c_hi = arm_interval(pair["current"])
        p_lo, p_hi = arm_interval(pair["policy"])
        results[label] = (100 * (p_lo - c_hi), 100 * (p_hi - c_lo))
    low, high = [sum(column) / len(results) for column in zip(*results.values())]
    if low >= hurdle:
        status = "reaches hurdle for every completion of observed outcomes"
    elif high < hurdle:
        status = "below hurdle for every completion of observed outcomes"
    else:
        status = "depends on unresolved outcomes"
    return results, low, high, status


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON field")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        pairs, low, high, status = compare_pairs(json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=unique_fields))
    except (OSError, ValueError, RecursionError) as exc:
        parser.exit(2, f"Input error: {exc}\n")
    for label, (left, right) in pairs.items():
        print(f"{label}: [{left}, {right}] pp")
    print(f"Equal-pair mean: [{low}, {high}] pp; {status}.")
    print("Observed binary-outcome bounds. Check assignment, sampling uncertainty and guardrails separately.")


if __name__ == "__main__":
    main()
