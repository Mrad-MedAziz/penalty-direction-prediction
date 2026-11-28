"""Summarise published CSVs without fitting models or changing source files.

McNemar and Wilson calculations are nominal, exploratory summaries only:
attempts are clustered by player and share history, violating independence.
"""
from pathlib import Path
import ast
import json
from math import comb, sqrt
from statistics import NormalDist

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DIRECTIONS = ('Left', 'Center', 'Right')
DEPENDENCE_NOTE = (
    'Nominal and exploratory only: attempts are clustered by player and share '
    'history; independence assumptions do not hold. These are not '
    'cluster-adjusted intervals or a cluster-adjusted significance test.'
)


def eligible(frame):
    return frame.direction.isin(DIRECTIONS) & frame.player_id.notna()


def score(frame, column):
    correct = int(frame[column].eq(frame.direction).sum())
    return {'correct': correct, 'total': len(frame),
            'accuracy_percent': correct / len(frame) * 100 if len(frame) else None}


def scores(frame):
    return {'population': score(frame, 'baseline_one_prediction'),
            'individual': score(frame, 'baseline_two_prediction')}


def nominal_wilson(correct, total):
    """Two-sided 95% Wilson interval; no adjustment for dependent attempts."""
    if total == 0:
        return None
    z = NormalDist().inv_cdf(0.975)
    proportion = correct / total
    denominator = 1 + z*z/total
    centre = (proportion + z*z/(2*total))/denominator
    half = z*sqrt(proportion*(1-proportion)/total + z*z/(4*total*total))/denominator
    return [centre-half, centre+half]


def nominal_exact_mcnemar(population_only, individual_only):
    """Exact two-sided conditional binomial calculation on discordant pairs."""
    discordant = population_only + individual_only
    if discordant == 0:
        return 1.0
    tail = sum(comb(discordant, k) for k in range(min(population_only, individual_only)+1))
    return min(1.0, 2*tail/(2**discordant))


def summarize():
    pilot = pd.read_csv(ROOT/'data/processed/penalties.csv')
    historical = pd.read_csv(ROOT/'data/processed/expanded_history/historical_penalties.csv')
    evaluated = pd.read_csv(ROOT/'data/processed/expanded_history/comparison.csv')
    coverage = pd.read_csv(ROOT/'data/processed/expanded_history/match_coverage.csv')
    original = pd.read_csv(ROOT/'data/processed/comparison.csv')
    assert pilot.id.is_unique and historical.id.is_unique and evaluated.id.is_unique
    assert set(evaluated.id) <= set(pilot.id)
    assert eligible(evaluated).all()
    population_correct = evaluated.baseline_one_prediction.eq(evaluated.direction)
    individual_correct = evaluated.baseline_two_prediction.eq(evaluated.direction)
    paired = {
        'population_only_correct': int((population_correct & ~individual_correct).sum()),
        'individual_only_correct': int((~population_correct & individual_correct).sum()),
        'both_correct': int((population_correct & individual_correct).sum()),
        'neither_correct': int((~population_correct & ~individual_correct).sum()),
        'prediction_disagreements': int(evaluated.baseline_one_prediction.ne(evaluated.baseline_two_prediction).sum()),
        'discordant_correctness_pairs': int((population_correct != individual_correct).sum()),
        'prediction_disagreements_both_wrong': int((evaluated.baseline_one_prediction.ne(evaluated.baseline_two_prediction) & ~population_correct & ~individual_correct).sum()),
    }
    assert sum(paired[k] for k in ('population_only_correct', 'individual_only_correct', 'both_correct', 'neither_correct')) == len(evaluated)
    inference = {'caveat': DEPENDENCE_NOTE,
                 'nominal_exact_two_sided_mcnemar_p': nominal_exact_mcnemar(
                     paired['population_only_correct'], paired['individual_only_correct']),
                 'nominal_95_percent_wilson': {
                     name: nominal_wilson(result['correct'], result['total'])
                     for name, result in scores(evaluated).items()}}
    player_table = []
    for (player_id, player), group in evaluated.groupby(['player_id', 'player']):
        player_table.append({'player_id': int(player_id), 'player': player,
                             'attempts': len(group), **scores(group),
                             'min_prior_penalties': int(group.previous_penalties.min()),
                             'max_prior_penalties': int(group.previous_penalties.max())})
    player_table.sort(key=lambda x: (-x['attempts'], x['player']))
    history_rows = []
    observed_history_ids, observed_world_cup_ids = set(), set()
    for _, row in evaluated.iterrows():
        earlier_history = historical[eligible(historical) & (
            historical.match_date.lt(row.match_date)
            | (historical.match_id.eq(row.match_id) & historical['index'].lt(row['index'])))]
        earlier_world_cup = pilot[eligible(pilot) & (
            pilot.match_date.lt(row.match_date)
            | (pilot.match_id.eq(row.match_id) & pilot['index'].lt(row['index'])))]
        player_prior = int(earlier_history.player_id.eq(row.player_id).sum()
                           + earlier_world_cup.player_id.eq(row.player_id).sum())
        assert player_prior == int(row.previous_penalties)
        history_rows.append({'id': row.id, 'player': row.player,
                             'historical_eligible': len(earlier_history),
                             'earlier_world_cup_eligible': len(earlier_world_cup),
                             'player_prior_penalties': player_prior})
        observed_history_ids.update(earlier_history.id)
        observed_world_cup_ids.update(earlier_world_cup.id)
    selected = coverage[coverage.selected.astype(str).str.lower().eq('true')]
    la_liga = historical.competition_name.eq('La Liga')
    historical_eligible = eligible(historical)
    def share(numerator, denominator):
        return {'numerator': int(numerator), 'denominator': int(denominator),
                'percent': numerator/denominator*100 if denominator else None}
    source_counts = {}
    for name, frame in [('pilot', pilot), ('historical', historical)]:
        short = frame.shot_end_location.map(lambda x: ast.literal_eval(x)[0] < 120)
        source_counts[name] = {'attempts': len(frame), 'eligible': int(eligible(frame).sum()),
                               'end_x_below_120': int(short.sum()),
                               'valid_labels_with_end_x_below_120': int((short & frame.direction.notna()).sum()),
                               'out': int(frame.direction.eq('Out').sum())}
    post_out = pilot[pilot.shot_outcome.eq('Post') & pilot.direction.eq('Out')]
    off_target = evaluated[evaluated.shot_outcome.eq('Off T')]
    delay_summary = pd.read_csv(ROOT/'data/processed/body_cue_comparison/summary.csv')
    delays = {}
    primary_kicks = None
    for delay in sorted(delay_summary.delay_frames.unique()):
        predictions = pd.read_csv(ROOT/f'data/processed/body_cue_comparison/predictions_delay_{delay}.csv')
        kick_ids = set(predictions.kick_id)
        if primary_kicks is None:
            primary_kicks = kick_ids
        totals = delay_summary[delay_summary.delay_frames.eq(delay)].total.unique()
        assert len(totals) == 1 and totals[0] == len(kick_ids)
        delays[str(int(delay))] = {'kicks': len(kick_ids),
                                   'same_kick_set_as_delay_3': kick_ids == primary_kicks}
    without_stars = evaluated[~evaluated.player_id.isin([5503, 3009])]
    prior_one = evaluated[evaluated.previous_penalties.eq(1)]
    shootouts = evaluated[evaluated.period.eq(5)]
    others = evaluated[~evaluated.period.eq(5)]
    out = {
        'evaluated_attempts': len(evaluated), 'evaluated_players': evaluated.player_id.nunique(),
        'outcome_counts': {key: int(evaluated.direction.eq(key).sum()) for key in DIRECTIONS},
        'population_prediction_counts': {key: int(evaluated.baseline_one_prediction.eq(key).sum()) for key in DIRECTIONS},
        'historical_scores': {'pilot': scores(original),
                              'enriched_same_pilot_ids': scores(evaluated[evaluated.id.isin(original.id)]),
                              'enriched': scores(evaluated)},
        'paired_correctness': paired, 'nominal_inference': inference,
        'players': player_table,
        'post_hoc_exploratory_subgroups': {
            'exactly_one_prior_penalty': {'attempts': len(prior_one), **scores(prior_one)},
            'shootout_period_5': {'attempts': len(shootouts), **scores(shootouts)},
            'other_periods': {'attempts': len(others), **scores(others)},
            'excluding_messi_mbappe_from_scoring_only': {'attempts': len(without_stars), **scores(without_stars)}},
        'available_history_composition': {
            'rule': 'Eligible earlier days plus earlier event indices in the same match; other same-day matches excluded.',
            'historical_window': ['2018-01-01', '2022-11-19'],
            'counts_are_per_evaluated_attempt_not_disjoint_samples': True,
            'distinct_historical_attempts_used_across_evaluated_rows': len(observed_history_ids),
            'distinct_earlier_world_cup_attempts_used_across_evaluated_rows': len(observed_world_cup_ids),
            'per_attempt': history_rows},
        'la_liga_shares': {
            'selected_historical_matches': share(selected.competition_name.eq('La Liga').sum(), len(selected)),
            'all_historical_penalties': share(la_liga.sum(), len(historical)),
            'eligible_historical_penalties': share((la_liga & historical_eligible).sum(), historical_eligible.sum()),
            'selected_matches_containing_a_penalty': share(selected.match_id.isin(historical.match_id).sum(), len(selected)),
            'candidate_matches': len(coverage)},
        'source_label_counts': source_counts,
        'pilot_post_out_rows': post_out[['id', 'player', 'shot_outcome', 'y_goal', 'direction']].to_dict('records'),
        'evaluated_off_target_rows': off_target[['id', 'player', 'shot_outcome', 'y_goal', 'direction']].to_dict('records'),
        'pose_delay_kick_sets': delays,
    }
    return out


def main():
    print(json.dumps(summarize(), indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
