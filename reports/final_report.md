# Penalty Direction Prediction
## Player history and the feasibility of body cues

Final report - version 1 - 28 November 2026

## Research question and summary

### Objective

Assess whether a player's previously observed penalty directions predict their next penalty better than the population history available at the same time. As a secondary exploratory question, examine whether images before ball contact provide measurable body cues.

### Summary

The main experiment is a descriptive pilot study implemented in Python. It uses the 64 penalties from the men's 2022 World Cup available in StatsBomb Open Data. The population baseline predicts the most frequent direction in the available overall history. The individual baseline uses the taker's own history, falling back to the population baseline when necessary. Both methods are evaluated on the same attempts by players with at least one earlier eligible observation.

| History and evaluation sample | Population baseline | Individual baseline |
| --- | --- | --- |
| Tournament only, 13 attempts | 7/13 (53.8%) | 6/13 (46.2%) |
| Enriched history, same 13 attempts | 8/13 (61.5%) | 8/13 (61.5%) |
| Enriched history, 21 eligible attempts | 14/21 (66.7%) | 12/21 (57.1%) |

Additional history increases coverage but does not establish an advantage for the individual baseline. Comparing the 21-attempt result with the 13-attempt result does not isolate a model improvement: the evaluation population also changes. The comparison on the same 13 attempts separates this change in sample composition.

### Status of the two study components

- Historical prediction: calculations reproduced from saved files; descriptive results established for this sample.
- Video exploration: manual measurements and exploratory model trials. The audit identified incorrect or unverifiable poses, so the development scores do not reliably validate cues from the taker.
- Foot orientation and foot-to-ball distance: no validated quantitative experiment across the image dataset. The manual examples do not support a prediction accuracy estimate.

### Main conclusion

Personalisation by simple direction counts does not improve performance in this sample. This does not establish the general superiority of population history or the absence of information in individual habits. The video work primarily shows that landmark quality and observation timing must be checked before comparing models.

## Historical method and verification

### Data and geometry

Matches are ordered by date and kickoff time, then penalties by their event index. Each row retains its match, player and period, including penalty shootouts. Extraction selects shots whose type is Penalty.

From the starting point (x0, y0) and observed endpoint (x1, y1), the horizontal goal-line coordinate is estimated using the following linear extrapolation.

If x1 is less than or equal to x0, or coordinates are missing or non-finite, no estimate is used. Linear extrapolation does not reconstruct the actual ball trajectory.

Directions use the taker's viewpoint: Left corresponds to smaller y values and Right to larger values. The centre zone spans 38.95 to 41.05. Values outside 36 to 44 are labelled Out. Height is ignored: Out means horizontally wide, not above the crossbar. These boundaries are expressed in the source's standardised coordinate grid.

### Available history and evaluation

Attempts labelled Out, with missing directions or with missing player IDs are excluded from history. For each attempt, available history includes earlier days and earlier attempts in the same match; other matches on the same day are excluded. Predictions are generated before adding the current attempt. Frequency ties are resolved using the most recently observed tied direction in the retained order.

Accuracy is the number of correct predictions divided by the number of evaluated attempts. Both methods use the same denominator and require non-missing predictions. There is no random training/test split for this component: history grows sequentially.

### Extending historical coverage

A fixed window from 1 January 2018 to 19 November 2022 was defined before calculating the enriched-history results. Of 392 available men's matches, 242 listed at least one of the tournament's 51 takers in their lineups. Their events supplied 158 penalties, including 153 eligible attempts. Eight takers therefore have observed pre-tournament history. Every penalty from the selected matches contributes to the population history, including penalties by players outside these eight takers.

The source files are retained and tied to the following StatsBomb revision:

`4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`

No retrieval failures were recorded. Coverage is selective: a missing observation does not mean a player had never previously taken a penalty.

### Sensitivity and scope

| Centre zone, same 21 attempts | Population | Individual |
| --- | --- | --- |
| Narrow: 39.30 to 40.70 | 14/21 | 12/21 |
| Original: 38.95 to 41.05 | 14/21 | 12/21 |
| Wide: 38.60 to 41.40 | 11/21 | 11/21 |

The observed advantage is not invariant to the class definitions. The 21 attempts come from 12 players: Messi contributes seven, Mbappe three, Kane two, and nine other players one each. These observations are not independent repetitions. Exploratorily excluding Messi and Mbappe from scoring alone gives 8/11 versus 5/11; the history is unchanged. None of these small subgroups supports a general or causal conclusion.

## Video exploration and quality audit

### Source and candidate cues

A second dataset, separate from StatsBomb, contains 4,396 pose rows from 88 penalties and 101 camera sequences. Shoulder, hip, knee and ankle coordinates are published estimates from Li and Pifer, rather than output from a detector trained in this project. Multiple views can correspond to the same kick.

The trials used one rear/central C view per kick and a pose observed at least three frames before the source contact marker. Delays of five and seven frames were also examined. The marker's alignment with actual contact, slow-motion playback speed and the exact viewpoint of the L/R labels were not fully verified.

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

The suite contains 46 software tests covering geometry, missing data, extraction, history separation, tie-breaking, shared evaluation samples and body-feature properties. An additional check reproduces the historical scores, checks identifiers and archived data, and verifies preservation of 1,478 source files, images and annotations in the full local workspace.

### Reproducing the main results

Create a Python environment and install the dependencies from requirements.txt. The requirements-lock.txt file records the installed closure environment, including optional report tools. Reproduction from the published CSV files does not require network access after dependency installation.

```text
source .venv/bin/activate
python -m pytest -q
python run_pilot.py \
  --from-csv data/processed/penalties.csv \
  --output-dir output/reproduction/pilot
python -m tools.verify_project --skip-media-audit \
  --output-dir output/reproduction/verification
```

The public-checkout command reproduces the CSV results and explicitly skips the unpublished-media audit. In the complete local workspace, omitting --skip-media-audit also checks all 1,478 protected files. Research scripts are in experiments/, image tools in tools/, and protocols and intermediate notes in docs/. The final table is reports/final_results.csv. Its status column distinguishes reproduced historical calculations from provisional pose scores. Original source data and annotations have been preserved.

### Proposed future work, not completed

Further work should independently verify label conventions, tracked-person identity and the last admissible pre-contact observation. It should define heel, toe and ball-centre landmarks, retain unmeasurable cases in the audit record, and evaluate a fixed rule on new kicks. Separating players between training and evaluation would address generalisation. Side changes after a miss, interactions between ball distance and lean, and temporal pose features remain exploratory hypotheses.

### Relation to published research

El Kailani and colleagues report supporting-foot alignment with ball trajectory in 89.44% of 142 penalties, compared with 49.29% for the torso and 33.80% for the head. Their descriptions at the moment of the kick and compatibility rates are not held-out classification accuracies. The study motivates the question but does not validate this project's measurements or results [3].

### Contributions, sources and scope

The project author formulated the questions, developed hypotheses from images, wrote and discussed Python functions, and performed manual annotations. AI assistance was used in the project, including code optimisation, test execution and identifying invalid data. Automatic pose landmarks come from the published source. This is a personal pilot study, without a claim of an established biomechanical result, a newly trained neural network or operational goalkeeper performance.

[1] StatsBomb Open Data. https://github.com/statsbomb/open-data. The historical revision is specified in Section 2.3. Source usage and attribution conditions apply.

[2] Li, F. and Pifer, N. D. EPL Penalty Kick Data Recorded by a Computer Vision Model, version 1. https://doi.org/10.17632/brx9bsxnpx.1. The dataset states a CC BY 4.0 licence; separate rights may apply to third-party videos.

[3] El Kailani and colleagues, 2025. https://doi.org/10.7752/jpes.2025.11267. Primary source consulted for the percentages and definitions.
