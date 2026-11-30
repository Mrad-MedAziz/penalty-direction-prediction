# V2 changed-file record

| File | Reason |
| --- | --- |
| `.gitignore` | Keep source inputs, event predictions, caches and inclusion fragments local. |
| `README.md` | Lead with v2 evidence, curve, reproduction and limitations; archive v1 and pose work. |
| `docs/protocol_v2.md` | Pre-specify the design, licence packaging, and user-requested k=4/20-attempt rule. |
| `reports/final_report.pdf` | Rebuild and visually verify every page of the extended report. |
| `reports/final_report.md` | Add the short v2 result and explicitly archive unvalidated pose work. |
| `reports/final_report.tex` | Synchronise the report, preserve section 4.5 and add source attribution. |
| `reports/v2/CHANGELOG.md` | List every changed file and its purpose. |
| `reports/v2/REPORT.md` | Document the complete results, assumptions, robustness and unresolved items. |
| `reports/v2/attribution.json` | Record official source-logo provenance and attribution purpose. |
| `reports/v2/competition_seasons.csv` | Report all in-scope competition/seasons and their penalty counts. |
| `reports/v2/curve.csv` | Save full fixed-grid/reference/adaptive scores for this registered scenario. |
| `reports/v2/curve_Out_fourth_class.csv` | Save full fixed-grid/reference/adaptive scores for this registered scenario. |
| `reports/v2/curve_narrow.csv` | Save full fixed-grid/reference/adaptive scores for this registered scenario. |
| `reports/v2/curve_non_shootout.csv` | Save full fixed-grid/reference/adaptive scores for this registered scenario. |
| `reports/v2/curve_shootout.csv` | Save full fixed-grid/reference/adaptive scores for this registered scenario. |
| `reports/v2/curve_wide.csv` | Save full fixed-grid/reference/adaptive scores for this registered scenario. |
| `reports/v2/curve_without_Messi_Mbappe.csv` | Save full fixed-grid/reference/adaptive scores for this registered scenario. |
| `reports/v2/installed_environment.txt` | Record the actually installed computation environment. |
| `reports/v2/log_loss_curve.pdf` (local export, no longer tracked) | Regenerated vector export; the linked PNG is the retained figure. |
| `reports/v2/log_loss_curve.png` | Render the full pre-specified curve with population and adaptive references. |
| `reports/v2/offline_reproduction.txt` | Preserve the full network-disabled analysis rerun log. |
| `reports/v2/permutation_tests.json` | Save the registered diagnostics with raw and Holm-adjusted p-values. |
| `reports/v2/power.csv` | Save the hypothetical null-calibrated power grid and Monte Carlo errors. |
| `reports/v2/reproduction_check.json` | Record matched aggregate hashes and deterministic figure checks. |
| `reports/v2/robustness.csv` | Record changed cohorts and paired uncertainty across registered checks. |
| `reports/v2/robustness.png` | Visualise conditional paired uncertainty across registered robustness checks. |
| `reports/v2/source_summary.json` | Record verified source provenance, coverage, exclusions and data terms. |
| `reports/v2/statsbomb_logo.png` | Supply the official attribution mark required for published source analysis. |
| `reports/v2/summary.json` | Save computed sample, design and primary uncertainty summaries. |
| `reports/v2/v1_csv_hashes.json` | Record integrity hashes of the 19 original committed CSVs. |
| `reports/v2/verification.txt` | Preserve exact output of the four original verification commands. |
| `src/v2/__init__.py` | Define the isolated v2 package. |
| `src/v2/config.py` | Freeze source revision, dates, grid, smoothing and simulation settings. |
| `src/v2/data.py` | Inventory/download the pinned source and retain source-level data locally. |
| `src/v2/inference.py` | Implement conditional bootstrap, registered permutations and hypothetical power. |
| `src/v2/models.py` | Implement exact raw shrinkage and the common clipped log-loss convention. |
| `src/v2/requirements.txt` | List direct v2 dependencies without changing v1 requirements. |
| `src/v2/run.py` | Reproduce all v2 tables, figures and report offline from local inputs. |
| `src/v2/sequential.py` | Implement past-only histories, burn-in and same-day-safe k selection. |
| `src/v2/test_models.py` | Test simplex, raw limits, clipping, burn-in and tie rules using synthetic fixtures. |
| `src/v2/test_sequence.py` | Test current, future, same-day and same-match information availability. |

## Documentation and layout cleanup (30 November 2026)

- The approved file-by-file inventory, data audit, removals and moves are recorded in `../cleanup_audit.md`.
- `readme_verification.txt` records the fresh-clone README commands, unchanged numerical outputs, link checks and protocol-ancestry results.
- The final PDF is now `../final_report.pdf`; source files stay beside it. The generic point picker is `../../tools/annotation/point_picker.html`.
- Existing numerical evidence and all 19 original CSVs remain unchanged.
