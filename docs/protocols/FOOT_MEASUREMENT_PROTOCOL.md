# Foot landmark and source-pose audit

This QA stage follows the earlier model results. Decisions below are made on
image visibility/pose alignment, not prediction correctness. Preserve earlier
outputs but mark them provisional/superseded for clean taker-pose interpretation.

Exclude source kicks 9, 57, 74, 97 from a common-cohort screening pass:
- 9: target lower legs/feet occluded by another player; pose legs uncheckable.
- 57: taker and goalkeeper overlap around the feet; leg landmarks uncheckable.
- 74: pose points are on the goalkeeper rather than the penalty taker.
- 97: crowded/overlapping bodies; target-specific lower-limb correspondence unclear.

Keep the other 29 as a provisional visually screened cohort, not validated ground
truth. Reuse all features, source label classes and exact model parameters from
the prior protocols, including depth-2/min-leaf-5 trees. No parameter tuning.
The fold definitions change only because the four excluded rows are absent.

Foot distances: annotate visible ball centres in the fixed selected source frames
without viewing outcome labels. Where full heel and toe endpoints cannot be
resolved, do not invent a foot axis. Ankle-to-ball distance, using the source's
non-kicking ankle estimate, is explicitly a proxy for foot position. It is NOT
heel/toe-to-ball clearance. Normalize by same-frame torso length, not by real-world
anatomical length. Manually placed ball points are approximate visual estimates.
Retain visibility/confidence flags. Test the extra distance feature on the same
screened rows only if all required ball points are available; otherwise report
the exact shared subset and don't compare across denominators as an improvement.

Literal supporting heel/toe direction requires new, individually verified points.
Published COCO ankle coordinates cannot replace toe and heel landmarks. Source
footedness, timing, projection and missing player IDs remain limitations.
