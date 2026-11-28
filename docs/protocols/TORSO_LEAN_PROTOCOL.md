# Exploratory torso lean experiment

Recorded before computing the experiment's predictions and accuracy.

Question: Does apparent image-plane torso lean predict the opposite shot side?
This is hypothesis-generating work motivated by outcome-known visual scouting,
not an independent confirmation study or physical biomechanics measurement.

Data: Li and Pifer, DOI 10.17632/brx9bsxnpx.1, the already downloaded pose table
and source videos. Use rear/central camera label C only. One row per distinct kick.
Choose the latest observed frame at least three decoded frames before the single
contact marker in that camera sequence. Source markers and replay speeds are not
independently validated. The same convention is used for all included kicks.
Require one track, one numeric contact marker, finite shoulder and hip points,
a valid torso vector and a pre-marker candidate frame. Do not select on outcome.

Cue: shoulder midpoint minus hip midpoint, using raw pixel keypoints 5,6,11,12.
With image Y upward: lean = atan2(shoulder_x-hip_x, hip_y-shoulder_y), degrees.
Positive means shoulders lean toward image right relative to hips. This is not
physical trunk lean, gravity calibration, hip rotation, or an anatomical angle.
Require shoulders above hips and torso length >0.

Primary rule: lean >0 predicts source class L; lean <0 predicts source class R.
Exactly zero abstains. No tuned "too much lean" threshold. Keep Centre outcomes;
the binary rule cannot predict them and they count as incorrect in primary scoring.
Also show an explicitly secondary L/R-only diagnostic, not a replacement result.

Comparator: leave-one-kick-out majority class, with fixed tie order C,L,R. Each
kick's true label is excluded from its comparator's training counts. No model
or threshold fitting. Report an inverted-sign diagnostic only as a diagnostic,
not a newly selected winner. Source L/R viewpoint is not explicitly documented
in the inspected material: report scores against source labels, not verified
shooter-view accuracy. Image right/left may differ from physical pitch direction.

Report eligibility/exclusion counts, exact predictions, per-kick measurements,
accuracy, majority-class results, and sensitivity to selecting three, five and
seven frames before the source contact marker. Three frames is primary. Do not
pick a delay based on resulting accuracy. Keep the older pilot and outputs intact.

Missing player identities prevent an unseen-player evaluation. Cameras, repeated
players, label convention, timing, viewpoint selection and pose quality limit any
conclusion. Source pose points are third-party estimates, not applicant-created
tracking or validated ground truth. No neural network or causal claim is made.
