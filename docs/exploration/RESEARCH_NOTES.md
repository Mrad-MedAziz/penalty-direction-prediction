> Journal intermédiaire conservé pour traçabilité. Le rapport final dans reports/ fait autorité sur le statut des résultats. Les essais de posture restent provisoires après l’audit visuel.

# Exploratory body position hypotheses

These notes record ideas developed after viewing example outcomes. They are not
validated findings and do not alter the completed historical-baseline experiments.

## Supporting foot direction and position

Hypothesis: pre-contact supporting-foot orientation and its position relative to
the ball may jointly contain information about shot direction. Their association
may depend on the stage of the plant and on player characteristics.

The applicant observed that some players appear to place the supporting foot
closer to the ball than others, and suggested that body proportions could affect
how a given spacing relates to shot mechanics. The specific claims about Haaland
are impressions from selected clips, not an established player-specific rule.

## Separate what is observed from what is inferred

- Position: supporting heel/toe location relative to ball centre in the image.
- Orientation: heel-to-toe segment angle relative to an approximate goal reference.
- Timing: foot still moving, apparently planted, or uncertain.
- Visibility: heel, toe, ball and body scale reference identifiable or uncertain.
- Body proportions: cannot be established from pixel spacing alone.
- Mechanistic explanations (confidence, flexibility, reach, inability to shoot to
  the other side) remain speculative without suitable additional evidence.

Raw image pixels are not comparable across cameras or zoom levels. A future
analysis might normalize spacing by a consistently defined body segment within
the same frame. This does not remove perspective distortion or turn a 2D leg
length into measured anatomical reach. No normalized-distance result is produced
until the reference segment is annotated and its visibility is checked.

## What the examples currently establish

- Sequence 3 demonstrated annotation and coordinate conversion, but ambiguous
  kicking-foot landmarks prevented a validated temporal orientation comparison.
- Kick 95 was an outcome-known worked example, not a predictive test.
- Trial 01: final user prediction Left; simple image-angle sign rule Right;
  source label R. It remains unscored pending confirmation of the source viewpoint
  convention and pre-contact timing. Short projected foot length adds uncertainty.

## How to examine more samples

Use the same candidate-frame selection convention: three decoded frames before
the source contact marker. This is only an initial visual-review convention;
markers and replay speeds are not verified physical timestamps.

Before learning an outcome, record visible cues, plant status, a prediction or
Uncertain, and whether this event was already familiar. Keep all cases, including
uncertain and unmeasurable ones. Do not replace a difficult example with a clearer
one and then report only the successful cases. If frame selection or prediction
rules change during exploration, document the change and reserve new examples
for subsequent testing. No accuracy claim is planned for these exploration images.

Future training/evaluation must keep all frames and views of each kick together;
player-disjoint testing requires player IDs not supplied in the pose table.

## Sequence 3 supporting-foot observation

The applicant reports that the supporting foot is close to the ball and points
left before a leftward shot. The exact frame has not yet been specified, and
supporting heel/toe landmarks have not been annotated for that claim. Earlier
sequence 3 heel/toe clicks concerned the kicking foot, not the supporting foot.
This is an outcome-known visual observation consistent with the hypothesis,
not an independent predictive success or a validated direction measurement.

## Additional body lean and kicking-foot rotation observations

The applicant proposes that body lean, supporting-foot orientation, foot position
relative to the ball, and apparent kicking-leg/foot rotation may interact. They
report inspecting extra kicks 15 and 102, view C, and original sequence 4 (kick 6,
view L). During discussion the proposed prediction for kick 102 changed between
Right and Left before asking for the label; no unambiguous locked blind prediction
is recorded. The source label for kick 102, view C, is L.

These are exploratory descriptions developed while viewing known or uncertain
outcomes. They are not added to predictive accuracy counts. Use anatomical hip
rotation or abductor terminology only if operationally defined and actually
measured; an image-plane foot angle alone does not identify muscle action or 3D
hip rotation. No single body lean or supporting-foot pose is assumed to force a
shot direction. Keep shooter, goalkeeper, and image viewpoints distinct.

## End of visual scouting: apparent trunk lean hypothesis

The applicant hypothesizes that sufficiently large apparent trunk lean to one
side may predict a shot to the opposite side, with supporting-foot spacing and
kicking-foot orientation as possible interacting cues. They report apparent
examples in sequences 1, 3, 4, 5 and kick 95. These are outcome-known impressions,
not measured or independently scored predictions. They found kick 102 difficult
to reconcile and some other views unsuitable for judging the cues.

No 100-percent rule is supported. "Too much lean" has no specified angle or
threshold. References to long legs, short stature, or inability to rotate are
unmeasured possible explanations, not established causes or grounds for excluding
a player. Known source labels (including Centre for kick 15) must be checked
rather than replacing them with impressions of shot side.

A future experiment would operationalize apparent trunk lean from consistent
shoulder/hip landmarks, specify camera and frame eligibility before outcome
revelation, freeze a prediction rule, retain uncertain/unmeasurable cases, and
test on new independent kicks. Image angles alone do not establish physical lean
or 3D biomechanics. A threshold chosen using these outcomes would require a
separate held-out evaluation. Current video work is a measurement-feasibility
and hypothesis-generation extension, not a validated biomechanical predictor.
