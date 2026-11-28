> Journal intermédiaire conservé pour traçabilité. Le rapport final dans reports/ fait autorité sur le statut des résultats. Les essais de posture restent provisoires après l’audit visuel.

# Historical coverage extension results

## Question and protocol

Does adding observed pre-tournament penalties provide enough player history to
make the World Cup 2022 comparison more informative? The original pilot remains
unchanged. This is an exploratory extension, motivated by sparse pilot history;
it is not an independent confirmation experiment.

The rules in EXPANDED_PROTOCOL.md were written before downloading historical
samples or inspecting expanded accuracy. The fixed window is 1 January 2018 to
19 November 2022. Labels, prediction algorithms, tie-breaking, and availability
rules are unchanged. Only World Cup 2022 attempts are scored.

## Data coverage

Source: StatsBomb Open Data, repository commit
`4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`.

- 392 available men's matches fall in the window.
- 242 have at least one of the 51 World Cup sample takers in a lineup.
- All 242 selected event files were retrieved; no retrieval errors occurred.
- They contain 158 penalty shots, including 153 eligible horizontal directions.
- Only 8 of the 51 target takers have earlier eligible penalties in these sources.

All penalties in the selected matches enter population history, not only attempts
by target players. This is a lineup-based search for target-player coverage, not
a representative population sample. A player in a lineup need not have played.

| World Cup taker | Earlier eligible penalties observed |
| --- | ---: |
| Lionel Messi | 16 |
| Cristiano Ronaldo | 5 |
| Marcelo Brozović | 1 |
| Neymar | 6 |
| Sergio Busquets | 1 |
| Luka Modrić | 4 |
| Harry Kane | 6 |
| Kylian Mbappé | 6 |

These counts are observed coverage, not career totals. Player ID consistency is
assumed within the source. No name-based fuzzy matching is used.

## Comparisons

| Evaluation sample and history | Population baseline | Player baseline |
| --- | ---: | ---: |
| Original 13 observations, tournament-only history | 7/13 (53.8%) | 6/13 (46.2%) |
| Same original 13 observations, enriched history | 8/13 (61.5%) | 8/13 (61.5%) |
| All 21 returning-taker observations after enrichment | 14/21 (66.7%) | 12/21 (57.1%) |

The expanded coverage makes eight additional World Cup attempts evaluable as
returning-taker observations. Both predictors are compared on exactly the same
rows within each comparison. Results across 13 and 21 observations cannot be
interpreted as a clean accuracy improvement: both history and sample membership
changed. The paired 13-row comparison isolates membership, but remains small and
was not an untouched test set for developing the overall project.

## What the results support

External historical coverage can be retrieved automatically and linked to the
World Cup sample using player IDs. It increases the number of usable player-history
observations, but does not remove sparsity: only eight takers gain pre-tournament
coverage. Personal history still does not demonstrate superiority to the population
baseline on the expanded sample. This is not evidence that personal information
has no value; it is a result for these specific history-counting predictors.

The larger sample includes repeated players and dependent attempts. Differences
are descriptive; no causal or statistical-significance claim is made. Coverage
is uneven, includes different competitions and contexts, and emphasizes players
well represented in open data. Changing the window or selecting another rule
after seeing these results would require reporting that additional exploration.

## Verification and reproduction

From the project folder, activate .venv, install requirements.txt, and run:

```sh
python -m pytest -q
python -m experiments.expand_history
```

The script leaves the pilot files unchanged and writes only under
`data/raw/expanded_history/` and `data/processed/expanded_history/`.
The first run requires internet access. Later runs reuse compressed source JSON
files and the pinned repository commit. Tests cover raw-event extraction,
chronological history eligibility, fallback, ties, and target-only evaluation.
All 37 tests pass. Output checks verified unique historical IDs, the fixed date
window, no historical/World Cup event overlap, correctness flags, denominators,
accuracy counts, and the unchanged pilot SHA-256 digest.

Outputs:

- historical_penalties.csv: historical penalty records and labels.
- player_coverage.csv: all 51 target takers and their historical eligible counts.
- match_coverage.csv: candidate matches, lineup overlap, selection, retrieval status.
- world_cup_predictions.csv: predictions for all 64 original World Cup penalties.
- comparison.csv: 21 evaluated World Cup attempts and correctness flags.
- original_pilot_rows.csv: the original 13 evaluated attempts with enriched history.
- results.json: numerical summary, source commit, window, and pilot digest.
- errors.json: retrieval failures, empty for this run.

The original geometric and outcome limitations still apply. Post-miss switching,
video/body-position cues, goalkeeper behaviour, and neural models remain untested.
