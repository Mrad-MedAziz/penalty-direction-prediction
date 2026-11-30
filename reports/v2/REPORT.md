# V2: pre-specified chronological shrinkage analysis

The expanded sample does not resolve an adaptive-versus-population log-loss difference.

485 evaluable attempts from 169 returning takers; population log-loss 0.9673, adaptive 0.9688; adaptive minus population +0.0016, conditional player-cluster 95% interval [-0.0057, +0.0103].

## Design and provenance

The primary object is the fixed score-versus-k curve. Adaptive k uses only earlier available returning-taker losses; k=4 is fixed until 20 such evaluations are available. Ties prefer four, then closest finite k, then smaller k. No other same-day match contributes history, tuning losses or burn-in count. Predictions precede the current outcome.

Source revision: `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`. Protocol commits are recorded separately in the Git history, before v2 model scoring. The source window and all grids remain those specified in docs/protocol_v2.md.

## Sample and exclusions

```json
{
  "matches": 2616,
  "matches_with_penalty": 655,
  "extracted_penalties": 1026,
  "observed_match_dates": [
    "2003-08-16",
    "2024-07-15"
  ],
  "observed_penalty_dates": [
    "2003-08-16",
    "2024-07-14"
  ],
  "eligible_attempts": 998,
  "eligible_players": 513,
  "competitions_with_penalties": 11,
  "seasons_with_matches": 47,
  "exclusions": {
    "eligible": 998,
    "Out": 19,
    "missing_required_fields": 9
  },
  "revision": "4b73468fc5b0f1950f9f66fada70ad3a4f9327cb"
}
```

Players/attempts meeting available-prior thresholds:

| Minimum prior attempts | Players | Evaluated attempts |
| --- | --- | --- |
| 1 | 169 | 485 |
| 3 | 44 | 236 |
| 5 | 21 | 160 |

## Fixed family and references

| model       |   attempts |   log_loss |   brier |   accuracy |   zero_raw_realised_probability |
|:------------|-----------:|-----------:|--------:|-----------:|--------------------------------:|
| k=0         |        485 |    4.70026 | 0.86447 |    0.47010 |                             151 |
| k=0.5       |        485 |    1.24456 | 0.73175 |    0.46804 |                               0 |
| k=1         |        485 |    1.12590 | 0.67976 |    0.46804 |                               0 |
| k=2         |        485 |    1.04609 | 0.63745 |    0.46804 |                               0 |
| k=4         |        485 |    1.00005 | 0.61120 |    0.48247 |                               0 |
| k=8         |        485 |    0.97736 | 0.59837 |    0.48247 |                               0 |
| k=16        |        485 |    0.96788 | 0.59332 |    0.46392 |                               0 |
| k=32        |        485 |    0.96473 | 0.59187 |    0.48247 |                               0 |
| k=64        |        485 |    0.96429 | 0.59189 |    0.47629 |                               0 |
| population  |        485 |    0.96725 | 0.59427 |    0.46598 |                               0 |
| always_left |        485 |    7.17837 | 1.03918 |    0.48041 |                             252 |
| uniform     |        485 |    1.09861 | 0.66667 |    0.48041 |                               0 |
| adaptive    |        485 |    0.96880 | 0.59417 |    0.49072 |                               0 |

![Curve](log_loss_curve.png)

The raw k=0 estimator is the individual empirical frequency and infinity is the smoothed available pool. Brier score and accuracy use raw forecasts. Log-loss clips below 1e-6 and renormalises for every method. Zero-realised-probability counts expose forecasts affected by that numerical convention. The majority direction reference is always Left; the other fixed reference is uniform.

Adaptive selection frequencies (not a single hindsight winner):

```json
{
  "k=32": 175,
  "k=64": 136,
  "k=16": 120,
  "k=8": 34,
  "k=4": 20
}
```

## Conditional uncertainty

```json
{
  "log_loss": {
    "adaptive_minus_population": 0.001550260834292305,
    "conditional_player_cluster_95_interval": [
      -0.005712302596256853,
      0.010283024376173176
    ]
  },
  "brier": {
    "adaptive_minus_population": -9.962737362789719e-05,
    "conditional_player_cluster_95_interval": [
      -0.005682389713587285,
      0.006481358586198891
    ]
  },
  "accuracy": {
    "adaptive_minus_population": 0.024742268041237112,
    "conditional_player_cluster_95_interval": [
      -0.0167918356532904,
      0.05950555713878597
    ]
  },
  "players": 169,
  "attempts": 485
}
```

The primary sample excludes horizontal Out attempts and missing fields, so it is outcome-conditioned. Evaluation includes only players with an earlier available eligible penalty, and coverage is selective rather than a random population sample. Player-cluster intervals hold forecasts fixed: they neither re-run the choice of k nor rebuild the shared history, so they may understate uncertainty. Log-loss clips probabilities below 1e-6 and renormalises; raw individual and always-Left forecasts can assign zero probability to observed outcomes. The fixed-grid minimum at k=64 is descriptive, not a prospectively chosen winner. The power simulation is hypothetical, not the actual study power. V2 source event data stay local; the archived v1 CSV redistribution question remains unresolved. Pose results remain unvalidated and were not retrained.

## Pre-specified robustness

| scenario             |   attempts |   players |   population_log_loss |   adaptive_log_loss |   adaptive_minus_population |   lower_95 |   upper_95 |
|:---------------------|-----------:|----------:|----------------------:|--------------------:|----------------------------:|-----------:|-----------:|
| original             |        485 |       169 |               0.96725 |             0.96880 |                     0.00155 |   -0.00571 |    0.01028 |
| narrow               |        485 |       169 |               0.93321 |             0.93557 |                     0.00236 |   -0.00228 |    0.00673 |
| wide                 |        485 |       169 |               1.01599 |             1.02175 |                     0.00577 |    0.00054 |    0.01181 |
| without_Messi_Mbappe |        394 |       167 |               0.98476 |             0.98910 |                     0.00434 |   -0.00253 |    0.01087 |
| Out_fourth_class     |        497 |       174 |               1.04843 |             1.05192 |                     0.00350 |   -0.00131 |    0.00837 |
| shootout             |         74 |        59 |               0.99162 |             1.00526 |                     0.01364 |   -0.00252 |    0.03726 |
| non_shootout         |        411 |       131 |               0.96287 |             0.96224 |                    -0.00063 |   -0.00998 |    0.01203 |

![Robustness](robustness.png)

Narrow/wide/four-class scenarios recompute labels and histories. Without-star excludes Messi and Mbappé from history as well as scoring. Shootout splits score the primary forecast stream rather than tuning after seeing each subgroup. Samples differ; these are not independent confirmations.

Observed robustness conclusions: original: interval includes zero; narrow: interval includes zero; wide: higher adaptive log-loss; without_Messi_Mbappe: interval includes zero; Out_fourth_class: interval includes zero; shootout: interval includes zero; non_shootout: interval includes zero. These conditional intervals do not establish general superiority.

## Permutation diagnostics and serial dependence

```json
{
  "within_player_ordering_performance": {
    "permutation_p": 0.597,
    "holm_adjusted_p": 0.597,
    "permutations": 999,
    "population_minus_adaptive_log_loss": -0.001550260834292305,
    "interpretation": "Conditional ordering diagnostic; preserves player marginals and holds observed population forecasts fixed. Not a test for all stable individual preferences."
  },
  "serial_dependence": {
    "permutation_p": 0.095,
    "holm_adjusted_p": 0.28500000000000003,
    "permutations": 999,
    "pearson_statistic": 5.48758007544112,
    "cramers_v": 0.0752150187585333,
    "conditional_cluster_95_interval": [
      0.04109241435727895,
      0.15648981928905847
    ],
    "transitions": 485,
    "transition_table": [
      [
        122,
        22,
        94
      ],
      [
        25,
        3,
        17
      ],
      [
        86,
        27,
        89
      ]
    ],
    "interpretation": "Within-player exchangeability null; non-rejection does not establish deliberate randomisation."
  },
  "between_player_heterogeneity": {
    "permutation_p": 0.126,
    "holm_adjusted_p": 0.28500000000000003,
    "permutations": 999,
    "pearson_statistic": 371.4788232764413,
    "cramers_v": 0.5329213981181492,
    "conditional_cluster_95_interval": [
      0.4794890789189844,
      0.5874689833220387
    ],
    "players": 169,
    "attempts": 654,
    "interpretation": "Year-blocked permutation; source/competition/opponent confounding remains."
  }
}
```

The within-player ordering/performance diagnostic preserves player marginals and holds the observed pooled forecast path fixed. It cannot test whether all stable individual preferences exist. The serial test also preserves player marginals. The between-player test shuffles labels within calendar years; opponent and competition differences remain uncontrolled. These are pre-specified secondary diagnostics; raw and Holm-adjusted p-values are shown. Cramer V is a finite-sample descriptive association measure; its bootstrap interval is not the permutation null distribution. Failure to reject does not establish strategic randomisation.

## Hypothetical power, not the actual study power

Assumed population (L,C,R)=(.50,.20,.30), half of players shifted by +delta in Left and half by -delta; residual mass is allocated in 2:3 C:R ratio. The test uses the exact marginal Left counts, so simulation of unused C/R assignments is unnecessary. The null threshold is calibrated separately for every design. These assumptions are not estimated football facts. The exercise detects propensity heterogeneity, not a five-point accuracy gain or a particular log-loss improvement.

| Left propensity effect | Attempts per player | Smallest tested players reaching 80% | Total penalties | Estimated power | Monte Carlo SE |
| --- | --- | --- | --- | --- | --- |
| 0.05 | 2 | Not reached on grid | - | - | - |
| 0.05 | 5 | Not reached on grid | - | - | - |
| 0.05 | 10 | Not reached on grid | - | - | - |
| 0.05 | 20 | 500 | 10000 | 0.8730 | 0.0074 |
| 0.1 | 2 | Not reached on grid | - | - | - |
| 0.1 | 5 | 500 | 2500 | 0.8590 | 0.0078 |
| 0.1 | 10 | 200 | 2000 | 0.9620 | 0.0043 |
| 0.1 | 20 | 50 | 1000 | 0.9260 | 0.0059 |
| 0.2 | 2 | 500 | 1000 | 0.9755 | 0.0035 |
| 0.2 | 5 | 50 | 250 | 0.9300 | 0.0057 |
| 0.2 | 10 | 20 | 200 | 0.9615 | 0.0043 |
| 0.2 | 20 | 20 | 400 | 1.0000 | 0.0000 |

The smallest tested design reaching 80% estimated power for delta=.05 uses 10000 penalties; this dataset has 998 eligible attempts. The available total falls short of that scenario threshold. Unequal real player histories, source selection and temporal variation prevent treating that scenario as the actual study power.

Full simulation grid: power.csv. Values near 80% have Monte Carlo uncertainty; no interpolation or universal required sample size is claimed.

## Reproduction, rights and open items

One network-free command from the saved local input CSVs: `python -m src.v2.run`. A new checkout first installs src/v2/requirements.txt and runs `python -m src.v2.data` against the pinned official source. Inputs, event inventories, raw caches and per-attempt forecasts are deliberately not redistributed. Only aggregate v2 analysis is committed; the archived v1 source-record packaging is a separate unresolved issue described in the cleanup audit.

Permission for redistribution of the already committed v1 source records and source-agreement registration/compliance have not been verified. The file-by-file audit in ../cleanup_audit.md lists the options; no other event provider was included without a completed licence/convention audit.

The author formulated the research questions, wrote the original v1 code and performed the manual annotations. AI tools (ChatGPT/Codex) were used to implement the v2 pipeline and tests, optimise code, run verification and automation, and edit the text. Automatic pose landmarks come from the published source. This is a personal study comprising the v1 pilot and the v2 shrinkage analysis, without a claim of an established biomechanical result, a newly trained neural network or operational goalkeeper performance.

Optional online-learning/regret baselines were not planned or run. They would require a separately committed protocol amendment. Pose work is archived and unvalidated; no new pose model was trained.
