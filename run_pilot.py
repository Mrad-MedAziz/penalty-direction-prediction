"""Run or reproduce the World Cup 2022 historical-direction pilot."""
import argparse
import ast
import warnings
from pathlib import Path

import pandas as pd
from statsbombpy import sb
from statsbombpy.api_client import NoAuthWarning

from src.evaluation import add_previous_penalties, comparison_table, evaluate_predictions
from src.extract_penalties import load_penalties, save_penalties
from src.geometry import classify_direction, estimate_direction

ROOT = Path(__file__).resolve().parent


def add_columns(penalties):
    """Add geometry labels to an in-memory penalty table in place."""
    if penalties.empty:
        penalties["y_goal"] = None
        penalties["direction"] = None
        return
    penalties["y_goal"] = penalties.apply(
        lambda penalty: estimate_direction(
            penalty["location"], penalty["shot_end_location"]
        ),
        axis=1,
    )
    penalties["direction"] = penalties["y_goal"].map(
        lambda y: classify_direction(y, 38.95, 41.05)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-csv", type=Path, help="Reproduce from saved coordinates without network")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "data/processed")
    args = parser.parse_args()
    warnings.filterwarnings("ignore", category=NoAuthWarning)

    if args.from_csv:
        penalties = pd.read_csv(args.from_csv)
        for column in ("location", "shot_end_location"):
            penalties[column] = penalties[column].map(
                lambda value: ast.literal_eval(value) if isinstance(value, str) else value
            )
        penalties = penalties.sort_values(
            ["match_date", "kick_off", "match_id", "index"], kind="stable"
        ).reset_index(drop=True)
    else:
        matches = sb.matches(competition_id=43, season_id=106)
        matches = matches.sort_values(["match_date", "kick_off"], kind="stable")
        penalties = load_penalties(sb, matches["match_id"].tolist())
        penalties = penalties.merge(
            matches[["match_id", "match_date", "kick_off"]],
            on="match_id", how="left", sort=False, validate="many_to_one",
        )

    add_columns(penalties)
    penalties = add_previous_penalties(penalties)
    print(f"Penalty rows: {len(penalties)}")
    print(f"Returning-taker observations: {(penalties['previous_penalties'] > 0).sum()}")
    for baseline, result in evaluate_predictions(penalties).items():
        if result["total"]:
            print(f"{baseline}: {result['correct']}/{result['total']} ({result['accuracy_percent']:.1f}%)")
        else:
            print(f"{baseline}: no eligible observations to evaluate")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    save_penalties(penalties, args.output_dir / "penalties.csv")
    save_penalties(comparison_table(penalties), args.output_dir / "comparison.csv")


if __name__ == "__main__":
    main()
