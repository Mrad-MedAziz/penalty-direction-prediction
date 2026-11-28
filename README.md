# Penalty Direction Prediction

Personal exploratory study. Pilot version 1 completed on 28 November 2026. The repository remains open to updates if additional data or better-validated measurements become available.

**Research question:** does a player's penalty-direction history predict the next attempt better than the population history available at the same time? A secondary component explores the feasibility of measuring body cues before ball contact.

Start with the [research objective](OBJECTIVE.md) and the [final report](output/pdf/final_report.pdf). The report has an editable [LaTeX source](reports/final_report.tex) and a [plain-text version](reports/final_report.md). Its presentation follows the author's numerical-optimisation report, *separable-data*.

## Results and limitations

| Shared evaluation sample | Population baseline | Individual baseline |
| --- | --- | --- |
| Tournament only, 13 attempts | 7/13 | 6/13 |
| Enriched history, same 13 attempts | 8/13 | 8/13 |
| Enriched history, 21 attempts | 14/21 | 12/21 |

The population baseline predicted Left on all 21 evaluated attempts, so its score equals the share of Left outcomes.

The 21 attempts come from 12 players, with selective historical coverage. These are descriptive results. Body-cue model scores are **provisional following a failed pose-quality audit** and do not validate biomechanical prediction. Actual foot orientation and foot-to-ball distance have not received a validated quantitative evaluation.

The [results CSV](reports/final_results.csv) contains a `status` column. The [experiment status table](reports/experiment_status.csv) distinguishes completed, provisional and unfinished work.

## Reproduce locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python run_pilot.py --from-csv data/processed/penalties.csv --output-dir output/reproduction/pilot
python -m tools.verify_project --skip-media-audit --output-dir output/reproduction/verification
```

Reproduction from saved CSV files needs no network after dependency installation. The command above reproduces the published results and explicitly skips the unpublished-media audit. In the complete local workspace only, `python -m tools.verify_project` additionally checks hashes of 1,478 source files, photos and annotations. Videos, photos and download caches remain local; annotation tools require those media files. `requirements-lock.txt` records the installed closure environment, including optional report tools.

To download the pilot events again, run `python run_pilot.py`. This needs network access and writes to `data/processed`. To rerun the extension, use `python -m experiments.expand_history`; first read its protocol in `docs/protocols`. The historical source revision is pinned.

## Repository structure

- `run_pilot.py`: pilot entry point; `list_competitions.py` remains a compatibility wrapper.
- `src/`: extraction, geometry, historical predictors and evaluation.
- `experiments/`: history extension, sensitivity and exploratory body-cue models.
- `tools/`: image preparation, annotations, auditing and final verification.
- `tests/`: software tests, which do not verify the anatomical identity of detected poses.
- `data/`: published derived tables; original media are retained in the full local workspace.
- `docs/protocols/`, `docs/exploration/`: protocols and intermediate records. The final report takes precedence on scientific status.
- `reports/`: report sources, final results and verification manifests.

The HTML annotation pages remain at the repository root to preserve relative links to local image folders.

## Build the LaTeX report

```bash
python -m pip install -r requirements-report.txt
python -m tools.install_tectonic  # supplied installer supports macOS only
python -m tools.build_report
```

An existing Tectonic installation on PATH also works. The first compilation downloads LaTeX packages. The PDF and visual-review previews are written under `output/pdf/`. Edit `reports/final_report.tex` and rebuild to update the PDF; keep the plain-text report consistent.

## Sources and contributions

Historical event data are provided by **StatsBomb Open Data**: https://github.com/statsbomb/open-data.

<img src="https://raw.githubusercontent.com/statsbomb/open-data/master/img/SB%20-%20Icon%20Lockup%20-%20Colour%20positive.png" alt="StatsBomb" width="200">

Source terms: https://github.com/statsbomb/open-data/blob/master/LICENSE.pdf. Derived tables remain subject to their source conditions; they are not presented as data created in this project. The historical extension uses revision `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`.

Li and Pifer, *EPL Penalty Kick Data Recorded by a Computer Vision Model*, v1: https://doi.org/10.17632/brx9bsxnpx.1. Source licences and separate rights in third-party videos apply.

Questions, hypotheses, annotations and discussed implementation by Mohamed Aziz Mrad. AI assistance was used in the project, including code optimisation, test execution and identifying invalid data. Automatic poses come from the published dataset; no pose detector was trained in this project.

## Local image folders

No photo or video folders are included in the public repository. In the full local workspace, `photos_orientation` supplies the manual ankle examples; `photos_orientation_complete` contains the frame-by-frame review sequences; `photos_orientation_late` retains an earlier late-approach export; and `photos_blind` retains the blind-review examples. These review records are kept locally for traceability rather than duplicated in the public release.
