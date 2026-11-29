# Penalty Direction Prediction

The expanded sample does not resolve an adaptive-versus-population log-loss difference.

485 evaluable attempts from 169 returning takers; population log-loss 0.9673, adaptive 0.9688; adaptive minus population +0.0016, conditional player-cluster 95% interval [-0.0057, +0.0103].

![Pre-specified log-loss versus k](reports/v2/log_loss_curve.png)

Offline reproduction after the local source download:

```bash
python -m src.v2.run
```

**Limitations:** The primary sample excludes horizontal Out attempts and missing fields, so it is outcome-conditioned. Source coverage is selective, not a random population sample. Player-cluster intervals hold forecasts fixed and do not reproduce dependence through shared pooled history. Log-loss uses epsilon clipping; pure-individual and always-Left forecasts can assign raw zero probability. The full-sample curve minimum is descriptive, not a prospectively chosen winning k. Source event data are local-only under the verified user agreement; a fresh checkout needs the separate downloader before offline reproduction. Pose results remain unvalidated and were not retrained.

See [the pre-registered protocol](docs/protocol_v2.md), [full v2 report](reports/v2/REPORT.md), and [v2 tables](reports/v2/curve.csv).

## Source access and reproduction

Install the v1 and v2 dependencies, then download the pinned official source once:

```bash
python -m pip install -r requirements.txt -r src/v2/requirements.txt
python -m src.v2.data
python -m src.v2.run
```

The final command is network-free and regenerates every v2 table and figure from the locally saved inputs. Source event CSVs, match-level inventories, per-attempt predictions and download caches are excluded from Git under the verified [StatsBomb Public Data User Agreement](https://github.com/statsbomb/open-data/blob/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/LICENSE.pdf), whose sections 1.2.1 and 7 restrict redistribution. Research and public analysis are permitted under its terms. No unrestricted data licence is asserted. A new checkout therefore needs the initial download; this is not a claim that the raw inputs are included.

Data: StatsBomb Open Data. The logo below is the official source-provided attribution mark, not part of a future code licence.

<img src="reports/v2/statsbomb_logo.png" alt="StatsBomb data attribution" width="180">

TODO (author): confirm any permission needed for the already committed v1 event-level CSVs, and choose a code licence. Original-function authorship confirmation remains open. No second event-data provider has been incorporated without a licence and coordinate-convention audit.

## Archived v1 pilot and unvalidated pose work

The following v1 record is frozen: its historical scores and 19 original CSV files are unchanged. Pose-model results are unvalidated after the visual identity/occlusion audit; they are archived, were not extended and were not retrained for v2.

A reproducible exploratory comparison of historical penalty-direction baselines, with a provisional body-cue feasibility audit.

Personal exploratory study. Pilot version 1 completed on 28 November 2026. The repository remains open to updates if additional data or better-validated measurements become available.

**Research question:** does a player's penalty-direction history predict the next attempt better than the available pooled history defined below? A secondary component explores the feasibility of measuring body cues before ball contact.

Start with the [research objective](OBJECTIVE.md) and the [final report](output/pdf/final_report.pdf). The report has an editable [LaTeX source](reports/final_report.tex) and a [plain-text version](reports/final_report.md).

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

The [results CSV](reports/final_results.csv) contains a `status` column. The [experiment status table](reports/experiment_status.csv) distinguishes completed, provisional and unfinished work. The [CSV-derived summary](reports/historical_summary.json) records the descriptive calculations, and the [verification transcript](reports/review_verification.txt) preserves the command outputs.

### Reproduce locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python run_pilot.py --from-csv data/processed/penalties.csv --output-dir output/reproduction/pilot
python -m tools.verify_project --skip-media-audit --output-dir output/reproduction/verification
python -m experiments.check_sensitivity
python -m tools.summarize_historical
```

Reproduction from saved CSV files needs no network after dependency installation.

The commands have distinct scopes. run_pilot.py `--from-csv` reproduces the tournament-only evaluation rows. tools.verify_project recomputes historical predictions for the tournament-only and enriched samples, checks their scores and regenerates final_results.csv in the chosen output directory. It copies saved pose-model summary CSVs rather than recomputing those scores. experiments.check_sensitivity runs the centre-zone checks without network access; its generated files go to data/processed/expanded_history/sensitivity/ and are not committed. The public-checkout command explicitly skips the unpublished-media audit.

Pose-model scores cannot be regenerated from this checkout alone: the experiments require data/raw/pose_feasibility/kicker_pose_keypoints.csv, which is not included. The [Li and Pifer version-1 landing page](https://data.mendeley.com/datasets/brx9bsxnpx/1) confirms this dataset and provides Download All. Download the release, extract kicker_pose_keypoints.csv and place it at that path. This file is required for the pose-model scripts; video auditing additionally requires the separately supplied clips. Obtaining the source does not resolve the pose-quality issues described here.

In the complete local workspace only, `python -m tools.verify_project` additionally checks hashes of 1,478 source files, photos and annotations. Videos, photos and download caches remain local; annotation tools require those media files. `requirements-lock.txt` records the installed closure environment, including optional report tools.

To download the pilot events again, run `python run_pilot.py`. This needs network access and writes to `data/processed`. To rerun the extension, use `python -m experiments.expand_history`; first read its protocol in `docs/protocols`. The historical source revision is pinned.

### Repository structure

- `run_pilot.py`: pilot entry point.
- `src/`: extraction, geometry, historical predictors and evaluation.
- `experiments/`: history extension, sensitivity and exploratory body-cue models.
- `tools/`: image preparation, annotations, auditing and final verification.
- `tests/`: software tests, which do not verify the anatomical identity of detected poses.
- `data/`: published derived tables; original media are retained in the full local workspace.
- `docs/protocols/`, `docs/exploration/`: protocols and intermediate records. The final report takes precedence on scientific status.
- `reports/`: report sources, final results and verification manifests.

The HTML annotation pages remain at the repository root to preserve relative links to local image folders.

### Build the LaTeX report

```bash
python -m pip install -r requirements-report.txt
python -m tools.install_tectonic  # supplied installer supports macOS only
python -m tools.build_report
```

An existing Tectonic installation on PATH also works. The first compilation downloads LaTeX packages. The PDF and visual-review previews are written under `output/pdf/`. Edit `reports/final_report.tex` and rebuild to update the PDF; keep the plain-text report consistent.

### Sources and contributions

Historical event data are provided by **StatsBomb Open Data**: https://github.com/statsbomb/open-data.

<img src="https://raw.githubusercontent.com/statsbomb/open-data/master/img/SB%20-%20Icon%20Lockup%20-%20Colour%20positive.png" alt="StatsBomb" width="200">

Source terms: https://github.com/statsbomb/open-data/blob/master/LICENSE.pdf. Derived tables remain subject to their source conditions; they are not presented as data created in this project. The historical extension uses revision `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`.

Li and Pifer, *EPL Penalty Kick Data Recorded by a Computer Vision Model*, v1: https://doi.org/10.17632/brx9bsxnpx.1. Source licences and separate rights in third-party videos apply.

Questions, hypotheses, annotations and discussed implementation by Mohamed Aziz Mrad. AI assistance included code refactoring in run_pilot.py; drafting the verification and descriptive-summary tools (tools/verify_project.py and tools/summarize_historical.py); executing tests and CSV checks; and editing README and report text. **TODO (author confirmation before application): identify which original predictor and geometry functions were independently written, adapted or AI-assisted; those authorship details have not been independently verified.** Automatic poses come from the published dataset; no pose detector was trained in this project.

### Local image folders

No photo or video folders are included in the public repository. In the full local workspace, `photos_orientation` supplies the manual ankle examples; `photos_orientation_complete` contains the frame-by-frame review sequences; `photos_orientation_late` retains an earlier late-approach export; and `photos_blind` retains the blind-review examples. These review records are kept locally for traceability rather than duplicated in the public release.

Code licence: **TODO: the author must choose a code licence before one is added.** StatsBomb and Li and Pifer source-data terms remain applicable independently of any future code licence.
