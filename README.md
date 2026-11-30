# Penalty-kick direction: how much should a player's own history count?

This project asks whether a player's own past penalty directions improve prediction of their next penalty compared with the average over all players. It blends the player's record with the population distribution, with blend strength k chosen only from earlier available kicks. The analysis was specified in a [protocol](docs/protocol_v2.md) committed before any v2 model was scored, including the **Pre-result licence clarification** and **User-requested amendment before model evaluation** (k=4 default, 20-attempt burn-in and tie preference). The latter amendment preceded model scoring, but source collection had already begun. Committed to this repository before any v2 model was scored; not registered with an external registry.

**The data cannot resolve a difference.** There are **485 evaluated penalties from 169 players who had taken an earlier penalty**. Log-loss is **0.9673 population vs 0.9688 adaptive** (lower is better); the adaptive-minus-population difference is **+0.0016** (positive means the blend is slightly worse), with a conditional player-cluster **95% interval [-0.0057, +0.0103]**, which includes zero.

![Pre-specified log-loss versus k](reports/v2/log_loss_curve.png)

*The horizontal axis shows the tested blend strengths k as discrete grid positions; the vertical axis shows mean epsilon-clipped log-loss, where lower is better. The left panel includes k=0 and the right panel enlarges the positive-k range. The dashed horizontal line marks the population baseline (k=infinity), and the dotted line marks the past-only adaptive rule. The fixed-grid minimum at k=64 in [curve.csv](reports/v2/curve.csv) is descriptive, not a prospectively chosen winner.*

## Reproduce v2

Run commands from the repository root using Python 3. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies, download the pinned source once, then reproduce the analysis:

```bash
pip install -r requirements.txt -r src/v2/requirements.txt
python -m src.v2.data
python -m src.v2.run
```

The v2 source event data are downloaded once into local ignored folders and are not stored in the repository. After that download, the final command runs without network access and reproduces the v2 tables, figures and report. These commands do not train any pose model.

**Limitations**

- **Outcome-conditioned sample:** horizontal Out attempts and attempts with missing required fields are excluded from history and primary evaluation; the results do not cover all penalties taken.
- **Selection effect:** evaluation covers only players with at least one earlier available eligible penalty.
- **Selective coverage:** the source covers selected men's competitions and seasons, not a random sample of all penalties.
- **Conditional interval:** the bootstrap resamples players while holding forecasts fixed. It neither re-runs the choice of k nor rebuilds shared history in each resample, so it may understate uncertainty.
- **Class-definition sensitivity:** under the wide centre zone (38.60 to 41.40), the difference is +0.0058, with interval [+0.0005, +0.0118], favouring the population rule. The original interval includes zero. Both point estimates are positive; what changes is the uncertainty conclusion, not the sign of the point estimate. See [robustness.csv](reports/v2/robustness.csv).
- **Hypothetical power:** the power figure describes an assumed simulation scenario, not this study's actual power.
- **Epsilon clipping:** log-loss clips probabilities below 1e-6 and renormalises; raw individual and always-Left forecasts can assign zero probability to observed outcomes.
- **Unvalidated pose work:** earlier pose-feature results remain archived and were not retrained for v2.

See the [full v2 report](reports/v2/REPORT.md), [protocol](docs/protocol_v2.md), [score curve](reports/v2/curve.csv), and [final PDF report](reports/final_report.pdf).

## Source access and publication scope

The pinned [StatsBomb Public Data User Agreement](https://github.com/statsbomb/open-data/blob/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/LICENSE.pdf) permits public analyses under its terms; sections 1.2.1 and 7 restrict providing source data to third parties. New v2 event inputs, source-record inventories, per-attempt predictions and raw caches are kept local and Git-ignored. No unrestricted data licence is asserted.

**The archived v1 packaging is different:** it retains committed event-level CSVs for offline reproduction. Separate permission for that redistribution has not been verified. The [file-by-file data audit and options](reports/cleanup_audit.md) explain this unresolved inconsistency and what changing the packaging would mean for v1 reproduction. The existing v1 files remain unchanged pending the author's decision. “Local-only source data” describes v2 packaging, not the whole repository.

Data: StatsBomb Open Data. The following official attribution mark is pinned to revision `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb` in [its provenance record](reports/v2/attribution.json).

<img src="https://raw.githubusercontent.com/statsbomb/open-data/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/img/SB%20-%20Icon%20Lockup%20-%20Colour%20positive.png" alt="StatsBomb data attribution" width="180">

## Archived v1 pilot and unvalidated pose work

The following v1 record is frozen: its historical scores and 19 original CSV files are unchanged. Pose-model results are unvalidated after the visual identity/occlusion audit; they are archived, were not extended and were not retrained for v2.

A reproducible exploratory comparison of historical penalty-direction baselines, with a provisional body-cue feasibility audit.

Personal exploratory study. Pilot version 1 completed on 28 November 2026. The repository remains open to updates if additional data or better-validated measurements become available.

**Research question:** does a player's penalty-direction history predict the next attempt better than the available pooled history defined below? A secondary component explores the feasibility of measuring body cues before ball contact.

Start with the [research objective](OBJECTIVE.md) and the [final report](reports/final_report.pdf). The report has an editable [LaTeX source](reports/final_report.tex) and a [plain-text version](reports/final_report.md).

### Results and limitations

| Shared evaluation sample | Population baseline | Individual baseline |
| --- | --- | --- |
| Tournament only, 13 attempts | 7/13 | 6/13 |
| Enriched history, same 13 attempts | 8/13 | 8/13 |
| Enriched history, 21 attempts | 14/21 | 12/21 |

The population baseline predicted Left on all 21 evaluated attempts, so its score equals the share of Left outcomes. Excluding Out attempts conditions the sample on the observed outcome (the extrapolated horizontal goal-line position), so these accuracies do not apply to all penalties taken.

In the saved columns and code, baseline_one is the population baseline and baseline_two is the individual baseline. The enriched pool consists of penalties from the selected StatsBomb open-data matches in the 2018-01-01 to 2022-11-19 window, plus earlier World Cup 2022 attempts available under the availability rule.

Of the evaluated outcomes, 14 are Left, 5 Right and 2 Center. The population rule never predicted Center. The population rule alone is correct on 6 attempts and the individual rule alone on 4; both are correct on 8 and neither on 3. There are 11 direction-prediction disagreements but 10 discordant correctness pairs; one disagreement leaves both rules wrong. The nominal exact two-sided McNemar p-value is 0.75390625. Nominal 95% Wilson intervals are 45.4% to 82.8% for the population score and 36.5% to 75.5% for the individual score. These statistics are nominal and exploratory: attempts are clustered by player and share history, so independence assumptions do not hold. They are not cluster-adjusted evidence of equivalence or general superiority.

The 21 attempts come from 12 players. Messi contributes 7, Mbappé 3, Kane 2, and each of the other 9 players contributes one. Exactly 6 attempts have one prior eligible penalty; scores on these are 4/6 population and 2/6 individual. Shootouts (period 5) account for 9/21 attempts, scoring 7/9 versus 4/9; other periods score 7/12 versus 8/12. Subgroup splits are post hoc and exploratory.

La Liga accounts for 121/242 selected historical matches (50.0%), 35/158 historical penalties (22.15%), and 35/153 eligible historical penalties (22.88%). Only 69/242 selected historical matches contain a penalty. Match shares therefore do not describe penalty shares.

Horizontal classification excludes 3/64 pilot attempts as Out, including a Post outcome at y=35.9. It excludes 5/158 historical attempts as Out. Labels rely on goal-line extrapolation from endpoints short of x=120 for 15/64 pilot and 37/158 historical attempts. Among the evaluated attempts, 1 Off T shot is nevertheless scored by horizontal direction alone; the label is not an on-target judgement.

The individual baseline scores lower under the original centre-zone definition, but under the wide zone (38.60 to 41.40) the two rules tie at 11/21 versus 11/21. The sign of the individual-minus-population score difference therefore depends on the class definition: negative under the original zone and zero under the wide zone. The small, player-clustered, outcome-conditioned sample does not support a general conclusion about either rule.

Historical coverage is selective, and the results are descriptive. Body-cue model scores are **provisional following a failed pose-quality audit** and do not validate biomechanical prediction. Actual foot orientation and foot-to-ball distance have not received a validated quantitative evaluation.

The [results CSV](reports/final_results.csv) contains a `status` column. The [experiment status table](reports/experiment_status.csv) distinguishes completed, provisional and unfinished work. The [CSV-derived summary](reports/historical_summary.json) records the descriptive calculations, and the [verification transcript](reports/v2/verification.txt) preserves the command outputs.

### Reproduce v1 locally

```bash
python -m pip install -r requirements.txt -r src/v2/requirements.txt
python -m pytest -q
python run_pilot.py --from-csv data/processed/penalties.csv --output-dir output/reproduction/pilot
python -m tools.verify_project --skip-media-audit --output-dir output/reproduction/verification
python -m experiments.check_sensitivity > output/reproduction/sensitivity.txt
python -m tools.summarize_historical > output/reproduction/historical_summary.json
```

Activate the virtual environment created above first. Reproduction from the committed v1 CSV files needs no network after dependency installation; their unresolved redistribution status is described above. Installing both dependency lists supports the complete v1/v2 test suite.

The commands have distinct scopes. run_pilot.py `--from-csv` reproduces the tournament-only evaluation rows. tools.verify_project recomputes historical predictions for the tournament-only and enriched samples, checks their scores and regenerates final_results.csv in the chosen output directory. It copies saved pose-model summary CSVs rather than recomputing those scores. experiments.check_sensitivity runs the centre-zone checks without network access; its generated files go to data/processed/expanded_history/sensitivity/ and are not committed. The public-checkout command explicitly skips the unpublished-media audit. The sensitivity listing contains player IDs and the historical summary includes event-level details. Those two commands save their detailed output under the ignored local reproduction folder rather than adding more source-identifying records to the published verification transcript.

Pose-model scores cannot be regenerated from this checkout alone: the experiments require data/raw/pose_feasibility/kicker_pose_keypoints.csv, which is not included. The [Li and Pifer version-1 landing page](https://data.mendeley.com/datasets/brx9bsxnpx/1) confirms this dataset and provides Download All. Download the release, extract kicker_pose_keypoints.csv and place it at that path. This file is required for the pose-model scripts; video auditing additionally requires the separately supplied clips. Obtaining the source does not resolve the pose-quality issues described here.

In the complete local workspace only, `python -m tools.verify_project` additionally checks hashes of 1,478 source files, photos and annotations. Videos, photos and download caches remain local; annotation tools require those media files. `requirements-lock.txt` records the installed closure environment, including optional report tools.

To download the pilot events again, run `python run_pilot.py`. This needs network access and writes to `data/processed`. To rerun the extension, use `python -m experiments.expand_history`; first read its protocol in `docs/protocols`. The historical source revision is pinned.

### Repository structure

- `run_pilot.py`: pilot entry point.
- `src/`: v1 extraction, geometry, historical predictors and evaluation.
- `src/v2/`: sequential shrinkage, inference, source downloader and v2 tests.
- `docs/protocol_v2.md`: pre-specified v2 design and pre-result amendments.
- `reports/v2/`: v2 report, aggregate tables, figures and verification records.
- `experiments/`: history extension, sensitivity and exploratory body-cue models.
- `tools/`: source/pose auditing, report building and final verification.
- `tools/annotation/point_picker.html`: optional image-point annotation tool; open it locally and choose your own image.
- `tests/`: software tests, which do not verify the anatomical identity of detected poses.
- `data/`: archived v1 tables, including event-level records; original media stay local. See the publication-scope caveat above.
- `docs/protocols/`, `docs/exploration/`: protocols and intermediate records. The final report takes precedence on scientific status.
- `reports/`: report sources, final results and verification manifests.

The unused guided demo and obsolete image-export utilities were removed; the generic annotation tool loads user-selected images without requiring bundled media.

### Build the LaTeX report

```bash
python -m pip install -r requirements-report.txt
python -m tools.install_tectonic  # supplied installer supports macOS only
python -m tools.build_report
```

An existing Tectonic installation on PATH also works. The first compilation downloads LaTeX packages. The final PDF is written to `reports/final_report.pdf`; generated visual-review previews stay under the ignored `output/pdf/visual_review/` folder. Edit `reports/final_report.tex` and rebuild to update the PDF; keep the plain-text report consistent.

### Sources and contributions

Historical event data are provided by **StatsBomb Open Data**, at revision `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`. Source terms and attribution are described above.

Li and Pifer, *EPL Penalty Kick Data Recorded by a Computer Vision Model*, v1: https://doi.org/10.17632/brx9bsxnpx.1. Source licences and separate rights in third-party videos apply.

The author formulated the research questions, wrote the original v1 code and performed the manual annotations. AI tools (ChatGPT/Codex) were used to implement the v2 pipeline and tests, optimise code, run verification and automation, and edit the text. Automatic pose landmarks come from the published source. This is a personal study comprising the v1 pilot and the v2 shrinkage analysis, without a claim of an established biomechanical result, a newly trained neural network or operational goalkeeper performance.

### Local image folders

No photo or video folders are included in the public repository. In the full local workspace, `photos_orientation` supplies the manual ankle examples; `photos_orientation_complete` contains the frame-by-frame review sequences; `photos_orientation_late` retains an earlier late-approach export; and `photos_blind` retains the blind-review examples. These review records are kept locally for traceability rather than duplicated in the public release.
