# V2 protocol: chronological shrinkage of penalty-direction histories

Status: pre-specified before any v2 penalty extraction, model scoring, inference or power simulation. This document is committed alone on `v2-shrinkage` before implementation or results. Source-reference and licence inspection are permitted preparation, not outcome analysis. The original v1 analysis, scores and 19 committed CSVs remain unchanged.

## Primary question and scope

How much does individual history help relative to the available pooled distribution, and at what shrinkage strength? The primary result is the full prequential log-loss-versus-k curve, not a retrospectively selected winner. A separate adaptive, past-only choice of k supplies a paired comparison with the population reference. Curve minima selected after seeing all evaluation outcomes are descriptive only.

## Frozen data source, window and inclusion rules

- Use StatsBomb Open Data revision `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`, obtained from the official repository's master ref before this protocol is committed.
- Include all listed men's competition/seasons with matches dated **2000-01-01 through 2026-11-28 inclusive**. This retains comparability with the men's v1 pilot; no claim about women's penalties follows. Include regulation, extra-time and shootout penalties.
- Inventory every eligible competition/season, including those with no penalties. Read every in-window match's events. Select Shot events whose shot type is Penalty; deduplicate by event ID and match ID. Conflicting duplicates are errors rather than extra observations.
- Missing/invalid match metadata, IDs, player IDs, event order or coordinates are audited. An eligible attempt requires a valid match date, kickoff ordering field, event index, player ID, and finite forward start/end coordinates. Optional descriptive fields are not exclusion criteria. Keep raw-extracted rows and exclusion reasons in v2 outputs.
- Use v1 geometry unchanged: extrapolate linearly to x=120; taker's Left is smaller y; Center is 38.95 through 41.05 inclusive; horizontal goalposts are 36 and 44 inclusive. Height is ignored. Out and missing-field cases enter neither history nor primary evaluation. Thus the primary sample is conditioned on a post-shot horizontal label, not all penalties or only on-target penalties.
- The primary evaluation contains eligible attempts with at least one earlier available eligible attempt by the same player. First attempts still update history after prediction. Report players and attempts with at least 1, 3 and 5 available prior attempts. Print a prominent limitation if fewer than **150** primary attempts are evaluable; do not stop collection once that threshold is met.
- Do not include another provider without verifying its actual licence and compatible direction derivation first. No second provider is pre-approved; if none is verified, use StatsBomb only and record other-source harmonisation/licensing as not performed/TODO.
- Record source revision, attribution/terms, match coverage, exclusions, players, competitions, seasons, and source-file provenance. Network failures receive three retries; unresolved in-scope retrieval failures stop the primary analysis rather than silently changing its coverage. Cached source files may be reused only when revision provenance matches.

## Information availability and chronological validation

Sort by `(match_date, kick_off, match_id, index, event_id)`. For every attempt, available history consists of earlier calendar days plus earlier attempts in its own match; **no other same-day match contributes**, regardless of kickoff. All probabilities and k choices are produced before adding the current label. Day-level buffers and match-level prefixes implement this rule.

For each grid k, accumulate log-loss only from earlier available, returning-taker evaluation attempts. Use the fixed default **k=4** while fewer than **20 earlier evaluation attempts are available** (burn-in). Once at least 20 are available, select the k with the lowest cumulative available log-loss. Numerical ties within 1e-12 of the minimum prefer k=4 if it is tied; otherwise choose the tied finite k closest to 4 in absolute distance, then the smaller k if needed; infinity wins only if it is the sole minimum or no finite candidate is tied. Other same-day matches contribute neither history, validation loss nor burn-in count. Predictions are made before adding the current attempt, so the first 20 evaluable attempts with no unavailable same-day contributions use k=4. Earlier evaluation outcomes may update later choices; this is prequential validation, not a random split or tuning on the full sample.

## Fixed model family and metrics

Class order is Left, Center, Right. Let player counts be n_d with N total, and pooled available counts be m_d with M total. Set

`p_pop(d) = (m_d + 0.5) / (M + 3*0.5)`

and, for finite k and N>0,

`p_k(d) = (n_d + k*p_pop(d)) / (N+k)`.

The fixed grid is **0, 0.5, 1, 2, 4, 8, 16, 32, 64, infinity**. k=0 is the raw individual empirical distribution; infinity is p_pop. If N=0, all k use p_pop (such attempts are outside primary scoring). Include a raw always-Left reference and uniform reference. Accuracy argmax ties use the fixed class order; this does not redefine either v1 baseline.

Population smoothing alone does not prevent zero probabilities at k=0 or in always-Left. For finite numerical log-loss, clip every model's probability vector below **epsilon=1e-6**, then renormalise; apply this scoring convention identically to every method. Export/count zero raw probabilities assigned to realised outcomes and label the log-loss as epsilon-clipped. Keep raw probabilities for Brier score and accuracy, and unit-test the exact raw k limits. This numerical convention is not evidence that a zero raw forecast was well calibrated.

Primary metric: mean negative natural log probability of the observed class after that fixed clipping. Secondary metrics: multiclass Brier score `sum_d(p_d-1[y=d])**2` (not divided by the number of classes), and accuracy. Use identical evaluable rows for all methods within a scenario. Publish the full curve and adaptive comparison; do not choose the final headline model using the full-sample curve's minimum.

## Cluster bootstrap

Use **2,000** paired player-cluster bootstrap replicates, resampling unique evaluated player IDs with replacement and retaining all scored attempts for each draw. Predictions and their prior histories are held fixed. Report 2.5th and 97.5th percentile intervals for adaptive-minus-population mean log-loss and secondary metrics. Attempt weighting follows the original overall score, not equal weighting of player means.

These intervals are conditional, exploratory uncertainty summaries: player resampling does not reproduce dependence through shared population history or selection of covered competitions. Do not interpret an interval containing zero as proof of equivalence. Use seed 20261129 with separate deterministic random streams for bootstrap, permutations and power simulations.

## Pre-specified permutation diagnostics and serial dependence

Use **999** permutations per diagnostic and Monte Carlo p-values `(1 + # permuted statistics >= observed)/(999+1)`. The three diagnostics below are pre-specified secondary tests; report raw p-values and Holm-adjusted p-values across this family, together with exchangeability assumptions. They are not confirmatory evidence of strategic randomisation.

1. **Within-player ordering/performance:** shuffle eligible directions within each player, keep the observed chronological population probability path fixed, recompute individual histories and past-only adaptive k selection, and compare population-minus-adaptive log-loss improvement. This preserves each player's direction frequencies. It tests ordering-related performance conditional on fixed population forecasts, **not whether stable individual preferences exist**; it is not a fully regenerated population process.
2. **Serial independence:** use each attempt's most recent available prior direction for the same player, obeying the same-day rule. Pool the resulting 3x3 transition counts. Use Pearson's contingency statistic with zero-margin cells omitted and compare with within-player shuffled directions on the same availability edges. This preserves player marginals, avoiding an unconditioned pooled test that could mistake different player habits for serial dependence. Report Cramer's V with a player-cluster percentile interval (2,000 draws). Career/time variation may violate within-player exchangeability; failure to reject is not evidence that kickers intentionally randomise.
3. **Between-player heterogeneity:** among players with at least two eligible attempts, compute the player-by-direction Pearson statistic and Cramer's V. Shuffle labels across player rows **within calendar-year blocks**, preserving player appearance counts and yearly pooled marginals, and recompute the statistic. Report a player-cluster percentile interval for V (2,000 draws). Remaining competition, opponent and selection differences are not controlled; this is descriptive association, not player causation or proof of predictive improvement.

## Power analysis: explicitly hypothetical heterogeneity

This is a design simulation, not guessed football data or a post hoc estimate of the observed study's power. Use an assumed population distribution `(Left=.50, Center=.20, Right=.30)`. Assign half of players Left probability `.50+delta` and half `.50-delta`, for delta **.05, .10, .20**; split the remaining mass between Center and Right in the fixed 2:3 ratio. Conditional attempts are independent with fixed player propensities.

Consider **20, 50, 100, 200, 500 players**, each with **2, 5, 10, 20 attempts**. For each design, calibrate a 5% heterogeneity test using 2,000 null simulations with identical player Left probability .50. The statistic is the sum across players of squared Left-count deviations from the known null mean divided by its known binomial variance. Reject strictly above the empirical null 95th percentile, to handle discreteness conservatively. Estimate alternative rejection rates from 2,000 simulations per delta; report Monte Carlo standard errors and the null rejection rate.

Report the smallest tested number of players and total penalties reaching **80%** estimated power **separately for each delta and attempts-per-player design**, or "not reached on the grid". Compare the available count/distribution with those scenarios without claiming the simulation is the actual study's power. It measures detection of propensity heterogeneity, not power for a five-point accuracy gain or a particular log-loss improvement. Attempt count alone is insufficient without repeat observations per player.

## Pre-specified robustness

Use the same k grid, scoring, validation and availability rules. Report adaptive-minus-population log-loss intervals and score curves for these separate checks, not an unplanned full factorial search:

- Narrow centre 39.30-40.70, original 38.95-41.05, wide 38.60-41.40. Recompute labels and histories for each.
- Original labels with Messi (5503) and Mbappe (3009) excluded from **both** history and evaluation; report the changed sample explicitly.
- Shootout (period 5) and other periods: score subsets of the original primary prediction stream; histories and adaptive tuning retain all available primary attempts rather than tuning after seeing each subgroup.
- Out as a fourth class: include valid horizontal Out attempts in history and evaluation, smooth the population over four classes, use the same grid and clipping, and report that evaluation eligibility changes. Missing-field cases remain excluded.

These are pre-specified robustness analyses, not independent confirmations. Report where the observed comparison changes without selecting the most favourable scenario.

## Optional online-learning extension

Step 6 is optional and is **not planned for this version**. No follow-the-leader/exponential-weights/regret results will be introduced without a new, separately committed protocol amendment before computing them. The requested shrinkage pipeline itself remains sequential prediction.

## Preservation, tests, outputs and presentation

Put new implementation and unit tests under `src/v2/`; outputs, saved derived CSV inputs, inventories, figures, summaries and verification logs under `reports/v2/`. Large raw-download caches may live in `reports/v2/.cache/` and remain ignored. The data-download command is separate from the single network-free command that regenerates every v2 result from saved derived CSVs.

Test exact raw k=0/infinity limits, simplex probabilities, zero-history handling, epsilon scoring, no current-attempt leakage, no same-day history or tuning leakage, and same-match prefixes. Rerun all four original verification commands and save their full output to `reports/v2/verification.txt`. Check byte hashes for all 19 original committed CSV files before and after. Do not retrain or extend any pose model; retain original media and annotations. Move existing unvalidated pose discussion/results into clearly labelled archive/appendix sections rather than deleting it.

Lead README with a supported headline, log-loss-versus-k figure, sample size and one offline reproduction command; put limitations immediately afterwards. Add a short v2 section to both report sources, rebuild the PDF and inspect every page. Leave the original-function authorship and code-licence TODOs open. Licence/metadata verification failures and any protocol deviations must be explicit in the final report; do not replace them with invented facts.

## Pre-result licence clarification

The pinned LICENSE.pdf was inspected after the initial protocol commit and before any v2 extraction or result. Its Public Data User Agreement permits research and public analysis/conclusions but sections 1.2.1 and 7 restrict redistribution of source data. Therefore new event-level input CSVs, match inventories identifying source records, per-attempt forecasts and raw caches remain local and Git-ignored under reports/v2/inputs/, reports/v2/predictions/ and reports/v2/.cache/. Publish aggregate analytical tables, figures, summaries and provenance hashes only. No unrestricted or Creative Commons licence is asserted for StatsBomb data. The one-command offline analysis requires the locally saved input CSV; a fresh checkout must first run the separate downloader against the official pinned source.

This clarification changes publication packaging, not data inclusion or any statistical design. Existing v1 CSVs remain unmodified by instruction. TODO (author): verify any separate permission needed for redistribution of those already committed v1 files; this work does not establish that permission. Other public event datasets are not incorporated without a completed licence/convention audit.

## User-requested amendment before model evaluation

The user fixed default k=4, a burn-in of 20 available earlier evaluated attempts, and ties towards k=4. This amendment was committed before any v2 prediction, model score, bootstrap, permutation or power result was computed. Source-downloader implementation and collection had begun under the existing pre-registered data rules; those are not represented as having begun after this amendment. All other statistical and inclusion rules are unchanged.
