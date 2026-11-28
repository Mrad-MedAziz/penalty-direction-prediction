> Journal intermédiaire conservé pour traçabilité. Le rapport final dans reports/ fait autorité sur le statut des résultats. Les essais de posture restent provisoires après l’audit visuel.

# Centre zone and player concentration checks

All checks use the same expanded historical source data and unchanged predictors.
The primary result files are preserved. See SENSITIVITY_PROTOCOL.md for the centre
boundaries selected before running the sensitivity checks.

| Centre zone | Goal-line y interval | Population | Player history |
| --- | --- | --- | --- |
| Narrow | 39.30 to 40.70 | 14/21 (66.7%) | 12/21 (57.1%) |
| Original | 38.95 to 41.05 | 14/21 (66.7%) | 12/21 (57.1%) |
| Wide | 38.60 to 41.40 | 11/21 (52.4%) | 11/21 (52.4%) |

Both historical and target penalties were relabelled and predictions rebuilt for
each zone. All three comparisons contain the same 21 event IDs. Two target labels
are Center in the narrow and original cases; five are Center in the wide case.
The population advantage is not robust to all three tested class definitions.
These are alternative target definitions, not proof that one boundary is correct.
Do not select the narrow/original zone just because it scores higher.

## Player concentration

The 21 evaluated attempts come from 12 players: Messi contributes 7, Mbappe 3,
Kane 2, and nine other players one each. Messi and Mbappe contribute 10/21 (47.6%).
One evaluated attempt can qualify through an eligible penalty from before the
World Cup, not only through an earlier attempt within the tournament.

At the user's suggestion, an additional exploratory scoring-only exclusion of
Messi and Mbappe gives population 8/11 (72.7%) versus player history 5/11 (45.5%).
Existing histories, labels, and predictions were kept fixed: this is not a rerun
with those players removed from training history. The 11 remaining attempts come
from 10 players and remain too sparse for a general superiority claim. This
post-result subgroup check was not part of the pre-recorded centre-zone protocol.

## Outputs and reproduction

Run `python -m experiments.check_sensitivity` to reproduce centre-zone results and player
counts. Outputs are under `data/processed/expanded_history/sensitivity/`:
summary.csv; narrow_comparison.csv; original_comparison.csv; wide_comparison.csv;
and player_distribution.csv. The extra scoring-only exclusion is saved separately
as without_messi_mbappe_comparison.csv. Source data and primary results are unchanged.
