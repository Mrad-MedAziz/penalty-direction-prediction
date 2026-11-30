# Penalty Direction Prediction
## Player history, shrinkage and archived body cues

Final report - v1 pilot completed 28 November 2026; v2 update 29 November 2026

## Research question and summary

### Objective

Assess whether a player's previously observed penalty directions predict their next penalty better than the available pooled history defined below. As a secondary exploratory question, examine whether images before ball contact provide measurable body cues.

### Summary

The main experiment is a descriptive pilot study implemented in Python. It uses the 64 penalties from the men's 2022 World Cup available in StatsBomb Open Data. The population baseline predicts the most frequent direction in the available overall history. On the enriched evaluation sample it predicted Left on all 21 attempts, so its score equals the share of Left outcomes. The individual baseline uses the taker's own history, falling back to the population baseline when necessary. Both methods are evaluated on the same attempts by players with at least one earlier eligible observation. Excluding Out attempts conditions the sample on the observed outcome (the extrapolated horizontal goal-line position), so these accuracies do not apply to all penalties taken.

| History and evaluation sample | Population baseline | Individual baseline |
| --- | --- | --- |
| Tournament only, 13 attempts | 7/13 (53.8%) | 6/13 (46.2%) |
| Enriched history, same 13 attempts | 8/13 (61.5%) | 8/13 (61.5%) |
| Enriched history, 21 eligible attempts | 14/21 (66.7%) | 12/21 (57.1%) |

Additional history increases coverage without resolving the comparative value of the two rules. Comparing the 21-attempt result with the 13-attempt result does not isolate a model improvement: the evaluation population also changes. The comparison on the same 13 attempts separates this change in sample composition.

In the saved columns and code, baseline_one is the population baseline and baseline_two is the individual baseline. The enriched pool consists of penalties from the selected StatsBomb open-data matches in the 2018-01-01 to 2022-11-19 window, plus earlier World Cup 2022 attempts available under the availability rule.

Of the evaluated outcomes, 14 are Left, 5 Right and 2 Center. The population rule never predicted Center. The population rule alone is correct on 6 attempts and the individual rule alone on 4; both are correct on 8 and neither on 3. There are 11 direction-prediction disagreements but 10 discordant correctness pairs; one disagreement leaves both rules wrong. The nominal exact two-sided McNemar p-value is 0.75390625. Nominal 95% Wilson intervals are 45.4% to 82.8% for the population score and 36.5% to 75.5% for the individual score. These statistics are nominal and exploratory: attempts are clustered by player and share history, so independence assumptions do not hold. They are not cluster-adjusted evidence of equivalence or general superiority.

### Sample composition

The 21 attempts come from 12 players. Messi contributes 7, Mbappé 3, Kane 2, and each of the other 9 players contributes one. Exactly 6 attempts have one prior eligible penalty; scores on these are 4/6 population and 2/6 individual. Shootouts (period 5) account for 9/21 attempts, scoring 7/9 versus 4/9; other periods score 7/12 versus 8/12. Subgroup splits are post hoc and exploratory.

### Status of the two study components

- Historical prediction: calculations reproduced from saved files; descriptive results established for this sample.
- Video exploration: manual measurements and exploratory model trials. The audit identified incorrect or unverifiable poses, so the development scores do not reliably validate cues from the taker.
- Foot orientation and foot-to-ball distance: no validated quantitative experiment across the image dataset. The manual examples do not support a prediction accuracy estimate.

### Main conclusion

The individual baseline scores lower under the original centre-zone definition, but under the wide zone (38.60 to 41.40) the two rules tie at 11/21 versus 11/21. The sign of the individual-minus-population score difference therefore depends on the class definition: negative under the original zone and zero under the wide zone. The small, player-clustered, outcome-conditioned sample does not support a general conclusion about either rule. This does not establish the general superiority of the population baseline or the absence of information in individual habits. The video work primarily shows that landmark quality and observation timing must be checked before comparing models.

## Historical method and verification

### Data and geometry

Matches are ordered by date and kickoff time, then penalties by their event index. Each row retains its match, player and period, including penalty shootouts. Extraction selects shots whose type is Penalty.

From the starting point (x0, y0) and observed endpoint (x1, y1), the horizontal goal-line coordinate is estimated using the following linear extrapolation.

$$
\hat{y}_{\mathrm{goal}}=y_0+(120-x_0)\frac{y_1-y_0}{x_1-x_0}.
$$

If x1 is less than or equal to x0, or coordinates are missing or non-finite, no estimate is used. Linear extrapolation does not reconstruct the actual ball trajectory.

Directions use the taker's viewpoint: Left corresponds to smaller y values and Right to larger values. The centre zone spans 38.95 to 41.05. Values outside 36 to 44 are labelled Out. Height is ignored: Out means horizontally wide, not above the crossbar. These boundaries are expressed in the source's standardised coordinate grid.

Horizontal classification excludes 3/64 pilot attempts as Out, including a Post outcome at y=35.9. It excludes 5/158 historical attempts as Out. Labels rely on goal-line extrapolation from endpoints short of x=120 for 15/64 pilot and 37/158 historical attempts. Among the evaluated attempts, 1 Off T shot is nevertheless scored by horizontal direction alone; the label is not an on-target judgement.

### Available history and evaluation

Attempts labelled Out (horizontally wide shots and the post attempt classified outside the horizontal frame) are excluded from both history and evaluation, as are attempts with missing directions or missing player IDs. Reported accuracy therefore applies only to eligible returning-taker attempts whose extrapolated goal-line position falls within the horizontal frame (36 to 44), not to all penalties taken. For each attempt, available history includes earlier days and earlier attempts in the same match; other matches on the same day are excluded. Predictions are generated before adding the current attempt. Frequency ties are resolved using the most recently observed tied direction in the retained order.

Accuracy is the number of correct predictions divided by the number of evaluated attempts. Both methods use the same denominator and require non-missing predictions. There is no random training/test split for this component: history grows sequentially.

For each evaluated attempt, available history contains 153 eligible pre-tournament penalties, plus 3 to 60 earlier eligible World Cup attempts under the availability rule. The same historical attempts recur across predictions; these per-attempt history sizes are not independent samples. The summary script prints the composition for every evaluated row.

### Extending historical coverage

A fixed window from 1 January 2018 to 19 November 2022 was defined before calculating the enriched-history results. Of 392 available men's matches, 242 listed at least one of the tournament's 51 takers in their lineups. Their events supplied 158 penalties, including 153 eligible attempts. Eight takers therefore have observed pre-tournament history. Every penalty from the selected matches contributes to the population history, including penalties by players outside these eight takers.

La Liga accounts for 121/242 selected historical matches (50.0%), 35/158 historical penalties (22.15%), and 35/153 eligible historical penalties (22.88%). Only 69/242 selected historical matches contain a penalty. Match shares therefore do not describe penalty shares.

The source files are retained and tied to the following StatsBomb revision:

`4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`

No retrieval failures were recorded. Coverage is selective: a missing observation does not mean a player had never previously taken a penalty.

### Sensitivity and scope

| Centre zone, same 21 attempts | Population | Individual |
| --- | --- | --- |
| Narrow: 39.30 to 40.70 | 14/21 | 12/21 |
| Original: 38.95 to 41.05 | 14/21 | 12/21 |
| Wide: 38.60 to 41.40 | 11/21 | 11/21 |

Under the wide zone (38.60 to 41.40), the two rules tie at 11/21 versus 11/21. The negative individual-minus-population difference under the original zone becomes zero under the wide zone, so its sign depends on the class definition. The 21 attempts come from 12 players: Messi contributes seven, Mbappé three, Kane two, and nine other players one each. These observations are not independent repetitions. Exploratorily excluding Messi and Mbappé from scoring alone gives 8/11 versus 5/11; the history is unchanged. None of these small subgroups supports a general or causal conclusion. The narrow, original and wide zones label 2, 2 and 5 evaluated attempts Center, respectively; these counts are checked by experiments.check_sensitivity.

## Archived pose work (unvalidated)

This archived component is not extended in v2. Its existing scores remain unvalidated after the visual audit; no pose model was retrained.

### Source and candidate cues

A second dataset, separate from StatsBomb, contains 4,396 pose rows from 88 penalties and 101 camera sequences. Shoulder, hip, knee and ankle coordinates are published estimates from Li and Pifer, rather than output from a detector trained in this project. Multiple views can correspond to the same kick.

The trials used one rear/central C view per kick and a pose observed at least three frames before the source contact marker. Delays of five and seven frames were also examined. The delay-5 and delay-7 trials contain 31 and 32 kicks, respectively, versus 33 for delay 3. These are different kick sets, not matched comparisons of timing effects. The marker's alignment with actual contact, slow-motion playback speed and the exact viewpoint of the L/R labels were not fully verified.

Three feature groups were compared separately and together: apparent torso lean; the projected hip line; and non-kicking-leg geometry, with the support side selected using the source's footedness label. Distances are normalised by projected torso length. These features are not a three-dimensional hip rotation, a physical anatomical length or the heel-to-toe axis of the foot.

### Development scores: provisional after audit

For the initial 33 complete kicks, each model was trained on the other 32 before predicting the held-out kick. Standardisation and interactions were fitted within training folds only. Logistic regression used C = 1 without a parameter search. The tree was limited to depth two and at least five training examples per leaf. Views and frames of the same kick were not split across training and test; missing player identities prevent a guaranteed separation by player.

| Cues | Logistic regression | Shallow tree |
| --- | --- | --- |
| Torso | 16/33 | 15/33 |
| Projected hips | 11/33 | 13/33 |
| Leg geometry | 14/33 | 10/33 |
| Combined | 12/33 | 13/33 |

The majority baseline scores 17/33. Logistic regression with pairwise interactions scores 12/33. None of these trials exceeds that baseline, but they do not establish that body cues are uninformative.

### Why these scores are not validated

A visual pose-overlay audit identified the goalkeeper instead of the taker in source kick 74. Other images contain obscured legs or uncertain correspondences. Kicks 9, 57, 74 and 97 were flagged for conservative exclusion. The remaining 29 cases are a provisionally reviewed subset, not validated ground truth; no new score on those 29 cases is claimed.

The software tests did not detect these semantic errors. They check calculations and evaluation separation, not the actual identity of the joints. Previous results remain archived for traceability and carry a provisional status in the final summary.

### Manual annotations and hypotheses

Manual clicks supported image-plane vector calculations. The foot comparison between photos three and five of sequence three was excluded because the landmarks in photo three were not sufficiently identifiable. Kick 95 is a worked example with a known outcome. Blind trial 01 was recorded before its label was revealed, but remains unscored until viewpoint and timing are confirmed. None of these examples validates a prediction rule.

## Completion, reproduction and future work

### Completed work

The historical pipeline extracts events, estimates directions, builds histories without the current attempt, generates both predictions and exports their comparisons. The history extension, centre-boundary sensitivity and export checks are documented. The final report explicitly separates these results from provisional video trials.

The frozen v1 suite contains 46 software tests covering geometry, missing data, extraction, history separation, tie-breaking, shared evaluation samples and body-feature properties. An additional check reproduces the historical scores, checks identifiers and archived data, and verifies preservation of 1,478 source files, images and annotations in the full local workspace.

### Reproducing the main results

Create a Python environment and install the dependencies from requirements.txt and src/v2/requirements.txt for the combined test suite. The requirements-lock.txt file records the installed closure environment, including optional report tools. Reproduction from the published CSV files does not require network access after dependency installation.

```text
source .venv/bin/activate
python -m pytest -q
python run_pilot.py \
  --from-csv data/processed/penalties.csv \
  --output-dir output/reproduction/pilot
python -m tools.verify_project --skip-media-audit \
  --output-dir output/reproduction/verification
python -m experiments.check_sensitivity \
  > output/reproduction/sensitivity.txt
python -m tools.summarize_historical \
  > output/reproduction/historical_summary.json
```

The commands have distinct scopes. run_pilot.py `--from-csv` reproduces the tournament-only evaluation rows. tools.verify_project recomputes historical predictions for the tournament-only and enriched samples, checks their scores and regenerates final_results.csv in the chosen output directory. It copies saved pose-model summary CSVs rather than recomputing those scores. experiments.check_sensitivity runs the centre-zone checks without network access; its generated files go to data/processed/expanded_history/sensitivity/ and are not committed. The public-checkout command explicitly skips the unpublished-media audit.

Pose-model scores cannot be regenerated from this checkout alone: the experiments require data/raw/pose_feasibility/kicker_pose_keypoints.csv, which is not included. The [Li and Pifer version-1 landing page](https://data.mendeley.com/datasets/brx9bsxnpx/1) confirms this dataset and provides Download All. Download the release, extract kicker_pose_keypoints.csv and place it at that path. This file is required for the pose-model scripts; video auditing additionally requires the separately supplied clips. Obtaining the source does not resolve the pose-quality issues described here. In the complete local workspace, omitting `--skip-media-audit` also checks all 1,478 protected files. Research scripts are in experiments/, image tools in tools/, and protocols and intermediate notes in docs/. The final table is reports/final_results.csv. Its status column distinguishes reproduced historical calculations from provisional pose scores. Original source data and annotations have been preserved.

### Proposed future work, not completed

Further work should independently verify label conventions, tracked-person identity and the last admissible pre-contact observation. It should define heel, toe and ball-centre landmarks, retain unmeasurable cases in the audit record, and evaluate a fixed rule on new kicks. Separating players between training and evaluation would address generalisation. Side changes after a miss, interactions between ball distance and lean, and temporal pose features remain exploratory hypotheses.

### Relation to published research

El Kailani and colleagues report supporting-foot alignment with ball trajectory in 89.44% of 142 penalties, compared with 49.29% for the torso and 33.80% for the head. Their descriptions at the moment of the kick and compatibility rates are not held-out classification accuracies. The study motivates the question but does not validate this project's measurements or results [3]. The percentages and sample size were rechecked against the journal abstract and the paper's Tables 1-3.

### Contributions, sources and scope

The author formulated the research questions, wrote the original v1 code and performed the manual annotations. AI tools (ChatGPT/Codex) were used to implement the v2 pipeline and tests, optimise code, run verification and automation, and edit the text. Automatic pose landmarks come from the published source. This is a personal study comprising the v1 pilot and the v2 shrinkage analysis, without a claim of an established biomechanical result, a newly trained neural network or operational goalkeeper performance.

## V2: pre-specified shrinkage analysis

The expanded sample does not resolve an adaptive-versus-population log-loss difference. 485 evaluable attempts from 169 returning takers; population log-loss 0.9673, adaptive 0.9688; adaptive minus population +0.0016, conditional player-cluster 95% interval [-0.0057, +0.0103].

The primary sample excludes horizontal Out attempts and missing fields, so it is outcome-conditioned. Evaluation includes only players with an earlier available eligible penalty, and coverage is selective rather than a random population sample. Player-cluster intervals hold forecasts fixed: they neither re-run the choice of k nor rebuild the shared history, so they may understate uncertainty. Log-loss clips probabilities below 1e-6 and renormalises; raw individual and always-Left forecasts can assign zero probability to observed outcomes. The fixed-grid minimum at k=64 is descriptive, not a prospectively chosen winner. The power simulation is hypothetical, not the actual study power. V2 source event data stay local; the archived v1 CSV redistribution question remains unresolved. Pose results remain unvalidated and were not retrained.

Under the wide centre zone (38.60 to 41.40), adaptive-minus-population log-loss is +0.0058, with a conditional player-cluster 95% interval [+0.0005, +0.0118], favouring the population rule. The original interval includes zero. Both point estimates are positive; the uncertainty conclusion changes with the class definition, rather than the point-estimate sign.

The v2 protocol was committed before any v2 model was scored, with the pre-result licence clarification and the user-requested amendment fixing k=4, a 20-attempt burn-in and tie preference. Source collection had begun before the latter amendment; scoring had not.

See the [full v2 report](v2/REPORT.md), [score curve](v2/curve.csv) and [protocol](../docs/protocol_v2.md) for cohort/exclusion counts, robustness, the pre-specified permutation diagnostics and hypothetical power scenarios.

Data: StatsBomb Open Data.

![StatsBomb data attribution](v2/statsbomb_logo.png)


[1] StatsBomb Open Data. https://github.com/statsbomb/open-data. The historical revision is specified in Section 2.3. Source usage and attribution conditions apply.

[2] Li, F. and Pifer, N. D. EPL Penalty Kick Data Recorded by a Computer Vision Model, version 1. https://doi.org/10.17632/brx9bsxnpx.1. The dataset states a CC BY 4.0 licence; separate rights may apply to third-party videos.

[3] Ghazi El Kailani, Khaled Atiyat, Omar A'mir, Mersal Al-Mersal, Musallam Alrosan, Reem Alshammary, Assefa Tarawneh, Adel El Kailani, and Osama Abdel Fattah. A predictive model of penalty-kick direction based on body posture and kinematic indicators. Journal of Physical Education and Sport, 2025, 25(11), 2412-2417. https://doi.org/10.7752/jpes.2025.11267.
