> Journal intermédiaire conservé pour traçabilité. Le rapport final dans reports/ fait autorité sur le statut des résultats. Les essais de posture restent provisoires après l’audit visuel.

# Fixed shallow tree versus logistic regression

The comparison used the same 33 kicks, source labels, primary frames, cue groups,
and saved leave-one-kick-out splits. Each held-out kick was excluded from fitting.
Tree settings were fixed before scoring: depth at most 2, minimum 5 training
examples per leaf, random_state=42. No parameter tuning or additional data.

| Cue group | Logistic regression | Shallow decision tree |
| --- | --- | --- |
| Torso | 16/33 (48.5%) | 15/33 (45.5%) |
| Pelvis projection | 11/33 (33.3%) | 13/33 (39.4%) |
| Supporting-leg geometry | 14/33 (42.4%) | 10/33 (30.3%) |
| Combined additive inputs | 12/33 (36.4%) | 13/33 (39.4%) |

The held-out majority comparator scores 17/33 (51.5%). No tested tree beats it.
The combined tree improves on the combined logistic model by one correct case,
while torso and supporting-leg tree scores are lower than their logistic versions.
These small differences do not establish a generally superior model family.
The data do not support replacing the baseline with this tree.

This is a post-pilot exploratory model comparison, not an untouched confirmation
sample. Trying this additional model increases the opportunity for selection bias;
all scores are retained instead of reporting only the best one. Missing heel/toe,
ball, and head measurements, source contact timing, camera projection, estimated
pose quality, label-viewpoint interpretation, and absent player identities remain
unchanged. No claim about true supporting-foot orientation or physical hip rotation
is made. All 46 existing tests pass; run-time checks also verified identical sample
membership, exclusion of held-out kicks, depth <=2, and at least 5 training examples
in every leaf of every held-out model.

Run `python -m experiments.experiment_decision_tree` after `python -m experiments.experiment_body_cues`.
Outputs: data/processed/decision_tree/summary.csv, predictions.csv, metadata.json,
and illustrative full-sample tree rules. The latter are marked NOT_VALIDATED:
they describe a fit to all rows, not the held-out predictions or physical laws.

See DECISION_TREE_PROTOCOL.md and BODY_CUE_RESULTS.md for the earlier protocol,
feature definitions, and full limitations. Original historical experiment outputs
were not changed.
