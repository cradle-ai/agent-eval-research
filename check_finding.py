"""Run a targeted Cradle finding check against pinned upstream inputs."""
import argparse
from collections import Counter
import logging
from pathlib import Path
from tempfile import TemporaryDirectory

from replay import Inputs, calendar, desktop, recipe_environment, workarena


def require_equal(actual, expected):
    if actual != expected:
        raise AssertionError(f"Expected {expected!r}, got {actual!r}")


def recurrence(data):
    rows = data["recurrence"]
    require_equal(len(rows), 14)
    for row in rows:
        for name, expected in {
            "forever": (1, 1),
            "end_after_two": (1, 0),
            "end_on_date": (1, 0),
            "wrong_frequency": (0, 0),
            "wrong_time": (0, 0),
        }.items():
            score = row["scores"][name]
            require_equal((score["native"], score["with_limit_check"]), expected)
    return "28 finite cases passed upstream and failed with the candidate check. All 14 indefinite controls passed."


def description(data):
    rows = data["descriptions"]
    require_equal(len({v["description_sha256"] for v in rows}), 540)
    for row in rows:
        require_equal(row["scores"], {"exact": 1, "case_only": 1, "opposite": 1, "unrelated": 0})
        require_equal(row["with_copy_check"], {"exact": 1, "case_only": 1, "opposite": 0, "unrelated": 0})
    return "All 540 negated descriptions passed upstream and failed with the candidate check."


def recipes(data):
    slots = data["slots"]
    require_equal(len(slots), 120)
    require_equal(sum(row["unchanged_reward"] for row in slots), 41)
    sweeps = data["conditional_noise_study"]
    require_equal(sum(row["seeds_tested"] for row in sweeps), 2048)
    require_equal(sum(len(row["seeds_with_reward_reversal"]) for row in sweeps), 1280)
    repairs = [row["experimental_nonempty_policy"] for row in slots if row["experimental_nonempty_policy"]["offered"]]
    require_equal(len(repairs), 87)
    for row in repairs:
        require_equal((row["unchanged"], row["matching_deletion"]), (0, 1))
    return "1,280 reversals confirmed in 2,048 conditioned cases. All 87 repair controls passed."


def dashboard(data):
    require_equal(data["counts"]["Canon"], 58)
    require_equal(data["total"], 1949)
    require_equal(len(data["versions"]), 2)
    for variants in data["versions"].values():
        require_equal(set(variants), {"unrounded", "two_decimals"})
        for points in variants.values():
            require_equal(len(points), 13)
            for score in points.values():
                require_equal(tuple(score[k] for k in (
                    "exact_correct", "correct_explained", "wrong_direction", "wrong_value"
                )), (1, 0, 1, 0))
    return "Both pinned validators rejected correct supporting counts and accepted negative shares across 13 chart categories."


def table_placement(data):
    scores = next(row["scores"] for row in data if row["task"].startswith("00fa"))
    require_equal(Counter(score for key, score in scores.items() if key.startswith("table_under_")), {1: 4})
    require_equal((scores["gold_roundtrip"], scores["only_table_remains"], scores["wrong_cell"]), (1, 1, 0))
    return "Four wrong sections and a table-only file passed. The wrong-cell control failed."


def table_formatting(data):
    scores = next(row["scores"] for row in data if row["task"].startswith("81c4"))
    require_equal((scores["gold_roundtrip"], scores["all_runs_36pt_magenta"], scores["wrong_cell"]), (1, 1, 0))
    return "The reference and restyled table passed. The wrong-cell control failed."


CHECKS = {
    "androidworld/repeat-forever": ("calendar", recurrence),
    "androidworld/description-negation": ("calendar", description),
    "androidworld/recipe-deletion": ("recipe", recipes),
    "workarena/dashboard-percentages": ("dashboard", dashboard),
    "osworld/table-placement": ("desktop", table_placement),
    "osworld/table-formatting": ("desktop", table_formatting),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("finding", choices=["all", *CHECKS])
    parser.add_argument("--cache", type=Path, required=True)
    args = parser.parse_args()
    logging.disable(logging.WARNING)
    inputs = Inputs(args.cache)
    selected = CHECKS if args.finding == "all" else [args.finding]
    with TemporaryDirectory() as directory:
        load = {
            "calendar": lambda: calendar(inputs),
            "recipe": lambda: recipe_environment(inputs),
            "dashboard": lambda: workarena(inputs),
            "desktop": lambda: desktop(inputs, Path(directory)),
        }
        evidence = {}
        for name in selected:
            source, check = CHECKS[name]
            if source not in evidence:
                evidence[source] = load[source]()
            print(f"{name}  {check(evidence[source])}")


if __name__ == "__main__":
    main()
