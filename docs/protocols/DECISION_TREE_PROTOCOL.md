# Fixed shallow decision tree comparison

Recorded before running this comparison. It follows prior exploratory model results;
it is not independent confirmation and adds to the number of models examined.

Use the existing primary 33-kick feature table and exact saved leave-one-kick-out
folds from the body-cue experiment. Three-class labels include Centre. No new
sample selection, labels, landmarks, frame offsets, or feature engineering.

Test torso, pelvis projection, supporting-leg geometry separately, then all eight
features together. These retain the same anatomical/projection limitations as
BODY_CUE_RESULTS.md; no foot yaw or ball distance is newly measured.

Fixed DecisionTreeClassifier: max_depth=2, min_samples_leaf=5, random_state=42,
default Gini criterion and unweighted classes. No tuning or selection by score.
Trees can model conditional thresholds without explicit interaction products.
Compare exact correct/total and accuracy against existing logistic regression and
held-out majority predictions on the identical kicks. Save all predictions.

Any tree fitted on all data is only a description of the training sample; its
rules must not be presented as independently validated physical laws. No model
is selected for deployment. Source timing/viewpoint and player-ID limitations
remain. Keep all earlier experiment outputs intact.
