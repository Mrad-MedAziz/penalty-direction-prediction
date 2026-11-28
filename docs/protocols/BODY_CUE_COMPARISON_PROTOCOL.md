# Individual versus combined body cue experiment

Recorded before computing this experiment's scores. This exploratory experiment
uses the existing Li/Pifer version 1 dataset, not the StatsBomb historical sample.
It follows earlier outcome-known scouting and the torso sign-rule experiment;
therefore it is not a preregistered independent confirmation study.

Primary sample: camera C only, one row per kick. One track, one numeric contact
marker, latest observed frame at least 3 frames before the marker. Same fixed
selection rule for all kicks; never pick based on accuracy or outcome. All cue
sets use the identical complete-case sample. Require source footedness L/R and
finite shoulders, hips, support knee, both ankles; shoulders above hips. Markers,
replay timing and source L/R viewpoint are not independently verified.

Cue groups, all in image space:
1. Torso: signed shoulder-midpoint versus hip-midpoint lean from image vertical.
2. Pelvis projection: anatomical left-to-right hip-line vertical difference and
   hip separation, each divided by projected torso length. NOT true hip rotation.
3. Supporting-leg geometry: support ankle offsets from hip midpoint / torso length;
   knee-to-ankle segment orientation; ankle separation / torso length; supporting
   knee-to-ankle length / torso length. The non-kicking side is chosen from source
   footedness. These are NOT heel-to-toe orientation or foot-to-ball distance.

Models: majority-only comparator; each of the three cue groups separately;
combined additive cues; combined cues with pairwise interaction terms. Fixed
L2-regularized logistic regression C=1, lbfgs, max_iter=5000, without tuning or
feature selection. Use identical leave-one-kick-out folds. Standardization and
interaction preprocessing are fitted on each training fold only. Majority ties
follow C,L,R. Report all three target classes including Centre. Also repeat fixed
frame delays 5 and 7 as sensitivity checks, keeping the primary kick IDs fixed
where possible and reporting missing features rather than substituting kicks.

User hypotheses incorporated: body lean; relative leg placement; projected body
scale normalization; combined/interactive cue interpretation. Hypotheses NOT
tested: measured anatomical leg length, true hip rotation, foot yaw, head direction,
and foot-to-ball distance. No claim that body geometry forces a direction.

Group the evaluation by kick, not frame or view. Player identities are missing,
so an unseen-player claim is impossible. Camera C is a coarse view category;
projection and tracking errors remain. These are scores against source labels,
not verified real-world goalkeeper anticipation accuracy. Do not compare directly
with the pilot's different population/sample or the 142-kick descriptive study.
