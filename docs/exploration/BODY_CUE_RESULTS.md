> Journal intermédiaire conservé pour traçabilité. Le rapport final dans reports/ fait autorité sur le statut des résultats. Les essais de posture restent provisoires après l’audit visuel.

# Body cues separately and together: exploratory results

## What was tested

The question was whether visible body geometry helps classify penalty direction,
and whether combining cues improves performance over using each cue separately.
The applicant's observations motivated torso lean, supporting-leg placement,
projected body proportions, and possible interactions between them.

This experiment uses Li and Pifer's published pose data (version 1,
https://doi.org/10.17632/brx9bsxnpx.1), not new applicant-created pose tracking.
Only rear/central camera category C is used, one observation per distinct kick.
The latest pose row at least three frames before the source contact marker is
selected consistently. Markers, replay timing, and physical camera calibration
remain unverified, so these are candidate pre-contact frames, not certified
real-time anticipation inputs.

BODY_CUE_COMPARISON_PROTOCOL.md was recorded locally before computing this
comparison's scores. It is not a formal preregistration: the hypotheses and dataset
had already been explored. Source L/R viewpoint is not established in the inspected
documentation. Learned models are evaluated against consistent source classes;
physical interpretation of Left/Right still requires verification.

## Cue definitions and limits

| Group | Available measurement | What it does not measure |
| --- | --- | --- |
| Torso | Shoulder-midpoint to hip-midpoint angle from image vertical | Calibrated physical trunk lean |
| Pelvis projection | Hip-line vertical difference and projected hip separation, normalized by torso length | True hip rotation or muscle action |
| Supporting leg | Non-kicking knee/ankle geometry, ankle position relative to hips, ankle separation, projected shank length; distances normalized by torso length | Heel-to-toe foot direction, actual anatomical leg length, or foot-to-ball distance |

The combined additive model receives all eight features. The interaction model
also receives all pairwise feature products. Normalization handles uniform image
translation/scale in the feature calculation; it does not remove perspective.
The supporting side is chosen from source footedness, not guessed from labels.

Heel/toe, ball and head coordinates are not available across the source pose table.
Therefore the supporting-foot orientation, foot-to-ball, and head hypotheses were
NOT quantitatively tested across this sample. Our few manually annotated frames
remain worked examples, not a substitute for those missing measurements.

## Fair model comparison

All models use the identical 33 complete-case kicks, including Centre outcomes:
17 L, 10 R and 6 C. Three of 36 available rear-view kicks are excluded for track,
contact, or missing feature problems, recorded in primary_exclusions.csv.

Each observation is predicted while its entire kick is held out. Each learned
model is a fixed L2-regularized logistic regression (C=1), without hyperparameter
search. Scaling and feature expansion are fitted within the training fold only.
The majority comparator also excludes the held-out label. There are no duplicate
frames or views of a kick across training and evaluation in a fold. Player IDs
are absent, so repeated players may cross folds; this is not an unseen-player test.

| Model | Correct / same 33 kicks | Accuracy |
| --- | --- | --- |
| Majority comparator | 17/33 | 51.5% |
| Torso alone | 16/33 | 48.5% |
| Pelvis projection alone | 11/33 | 33.3% |
| Supporting-leg geometry alone | 14/33 | 42.4% |
| Combined additive cues | 12/33 | 36.4% |
| Combined cues plus pairwise interactions | 12/33 | 36.4% |

Combining these particular features did not improve held-out performance. This
could reflect weak/noisy measurements, insufficient data for the feature count,
an unsuitable model, timing, or lack of useful signal in these specific features.
The experiment does not distinguish those explanations and does not establish
that body cues or cue combinations are inherently useless.

## Frame-choice sensitivity

Fixed offsets of five and seven frames were also reported, not optimized:

| Offset before source marker | Available primary kicks | Majority | Torso | Pelvis | Supporting leg | Combined additive | Combined interactions |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| 3 frames, primary | 33 | 17/33 | 16/33 | 11/33 | 14/33 | 12/33 | 12/33 |
| 5 frames | 31 | 16/31 | 15/31 | 15/31 | 15/31 | 14/31 | 11/31 |
| 7 frames | 32 | 16/32 | 16/32 | 14/32 | 9/32 | 13/32 | 13/32 |

Missing features make the sensitivity samples smaller. These rows are not a
clean fixed-membership comparison of timing alone. Within each row, all models
still share exactly the same kicks. No best offset was selected afterward.

The earlier separate, untrained opposite-lean sign rule scored 15/34 (44.1%)
versus its majority comparator's 18/34 (52.9%). That torso-only sample has one
additional kick and should not be directly ranked against the 33-kick models.
A reverse-sign diagnostic and all offset results are retained in data/processed/
torso_lean/summary.csv; they are not used to choose a winning rule.

## What the cited research actually supports

The 142-kick study reports 127 supporting-foot/trajectory alignments (89.44%),
70 torso alignments (49.29%), and 48 head alignments (33.80%). Its methods describe
head and torso direction at the moment of kicking, relative to the goalkeeper.
These are descriptive compatibility rates; a held-out classifier or a uniform
strictly pre-contact prediction test is not reported. They are not directly
comparable to our earlier-frame cross-validated scores. The head percentage is
also reversed in one discussion passage, so use the abstract and Table 2 for it.

Primary source: El Kailani et al., DOI 10.7752/jpes.2025.11267, author-hosted copy:
https://staff.najah.edu/media/published_research/2025/12/17/%D9%86%D9%85%D9%88%D8%B0%D8%AC_%D8%AA%D9%86%D8%A8%D8%A4%D9%8A_%D9%84%D8%A7%D8%AA%D8%AC%D8%A7%D9%87_%D8%B1%D9%83%D9%84%D8%A9_%D8%A7%D9%84%D8%AC%D8%B2%D8%A7%D8%A1_%D9%8A%D8%B9%D8%AA%D9%85%D8%AF_%D8%B9%D9%84%D9%89_%D9%88%D8%B6%D8%B9%D9%8A%D8%A9_%D8%A7%D9%84%D8%AC%D8%B3%D9%85_%D9%88.pdf

## Conclusions

1. The literature supports investigating body cues, particularly the planted foot;
   it does not justify a 100-percent claim for our visual rules.
2. Neither our simple opposite-lean rule nor the learned individual/combined
   image-pose models beat their majority comparators in the primary samples.
3. Our data do not test the strongest literal heel-to-toe supporting-foot cue at
   scale. Missing reliable landmarks and timing remain central limitations.
4. The study is an exploratory methodological pilot, not a deployment-ready
   goalkeeper system, a causal biomechanical model, or evidence of impossibility.

## Files and reproduction

```sh
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m experiments.experiment_torso_lean
python -m experiments.experiment_body_cues
python -m pytest -q
```

Local source files must first be obtained with inspect_pose_source.py, with the public dataset inventory and local provenance retained under
`data/raw/pose_feasibility/`. New outputs are separate
from the original historical experiment:

- data/processed/torso_lean/: fixed-rule predictions, exclusions, offsets, pose QA.
- data/processed/body_cue_comparison/: cue features, shared evaluation predictions,
  summary.csv, exclusions, fold membership, metadata and package versions.

All 46 tests pass. Additional output checks confirmed unique kicks, disjoint
training/test kick IDs, and summary counts matching saved per-kick predictions.
Manual-click records and original World Cup CSVs were preserved.

## Additional fixed tree comparison

A depth-2 tree with at least five training samples per leaf was subsequently
tested on the identical primary sample and saved folds. No tree beat the 17/33
majority comparator. See [DECISION_TREE_RESULTS.md](DECISION_TREE_RESULTS.md) for
all individual and combined comparisons; the combined tree scored 13/33.
