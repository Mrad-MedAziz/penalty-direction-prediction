# Cleanup and StatsBomb data audit — approved baseline proposal

The sections below record the pre-approval snapshot. Approved cleanup execution is recorded at the end; historical statements about changes not yet made refer to that snapshot.

Audited on 30 November 2026, branch `cleanup`, based on `main` commit `8cc7b077d08f285eff9638abbb0e70a3e610ff1c`. Inventory: **118 tracked files**, obtained with `git ls-files` before adding this audit. This audit is the only new repository file. No existing file has been edited, moved or deleted; no model or score has been recomputed; no commit or history rewrite has been made.

The last instruction in the request stops work at the audit/proposal. The earlier README, contribution, report, fresh-clone verification and commit requests are therefore queued until approval; they have not been silently applied. The later request places the final PDF with the other reports: the proposed target is `reports/final_report.pdf`.

## 1. Classification and dependency method

**CLUTTER: 7**, **DUPLICATE: 2**, **ESSENTIAL: 107**, **GENERATED: 2**. Each tracked file receives one primary category. Essential means it supports reading, running, attribution, provenance or verification—not that every file is required for the primary score calculation. Clutter means no tracked caller/link/test or role in published numerical reproduction was found; standalone private annotation utilities can still have personal value, which is stated rather than presumed.

References were checked using tracked-text path/name searches and Python AST import resolution, then reviewed for runtime reads/writes in `tools/verify_project.py`, `tools/build_report.py`, `src/v2/run.py`, the experiments and tests. A producer is not a consumer. Hash-manifest membership and changelog listings alone do not establish runtime necessity. No-reference findings concern tracked files only: private notebooks, bookmarks and local media may still use these paths.

There are **no tracked `.aux`, `.log`, `.out`, cache folders or visual-review PNGs** to remove. Existing `.gitignore` rules already cover these. The committed final PDF is generated but essential as the readable report; its Markdown and TeX counterparts have distinct reading/editing/build roles and are retained. Their intentional content overlap is not a reason to delete the final report.

## 2. StatsBomb content and redistribution audit

### Exact agreement inspected

[StatsBomb Public Data User Agreement at the pinned revision](https://github.com/statsbomb/open-data/blob/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/LICENSE.pdf), downloaded from the official raw file at the same revision. Verified PDF SHA-256: `a5462e69aeb71a39268b760b110c5c2190a2e0cee3015ba976f66bd71f6c2bb4`. Page 1, section 1.2.1 restricts modifying and providing source data to third parties; page 4, section 7 asserts StatsBomb ownership and limits redistribution without express written consent. The introduction permits sharing analyses and conclusions. This distinguishes analytical outputs from redistributed source records; being derived or labelled does not by itself make a source event row aggregate-only. No separate written permission or author compliance/registration was verified. This is a factual packaging audit, not a finding that every aggregate is independently licensed.

### All 19 original v1 CSVs

The set is exactly the 19 paths recorded by `reports/v2/v1_csv_hashes.json`; all 19 hashes match at audit time. Pose CSVs belong to the separate Li/Pifer source, not StatsBomb. “Identifiable aggregate” is kept distinct from event rows: aggregation by named player does not remove the player ID.

| Original v1 CSV | Rows | Content class and source evidence | Reproduction role |
| --- | ---: | --- | --- |
| `data/processed/body_cue_comparison/predictions_delay_3.csv` | 33 | Kick/frame-level labels, features and/or predictions; Li/Pifer pose source, not StatsBomb. | Archived pose provenance; inputs to the decision-tree script where applicable, not primary StatsBomb history. |
| `data/processed/body_cue_comparison/predictions_delay_5.csv` | 31 | Kick/frame-level labels, features and/or predictions; Li/Pifer pose source, not StatsBomb. | Archived pose provenance; inputs to the decision-tree script where applicable, not primary StatsBomb history. |
| `data/processed/body_cue_comparison/predictions_delay_7.csv` | 32 | Kick/frame-level labels, features and/or predictions; Li/Pifer pose source, not StatsBomb. | Archived pose provenance; inputs to the decision-tree script where applicable, not primary StatsBomb history. |
| `data/processed/body_cue_comparison/primary_exclusions.csv` | 3 | Kick-level exclusion rows (`kick_id`, reason); Li/Pifer pose source, not StatsBomb. | Archived pose provenance; inputs to the decision-tree script where applicable, not primary StatsBomb history. |
| `data/processed/body_cue_comparison/primary_features.csv` | 33 | Kick/frame-level labels, features and/or predictions; Li/Pifer pose source, not StatsBomb. | Archived pose provenance; inputs to the decision-tree script where applicable, not primary StatsBomb history. |
| `data/processed/body_cue_comparison/primary_folds.csv` | 33 | Kick-level train/test IDs; Li/Pifer pose source, not StatsBomb. | Archived pose provenance; inputs to the decision-tree script where applicable, not primary StatsBomb history. |
| `data/processed/body_cue_comparison/summary.csv` | 18 | Aggregate model counts/accuracy; Li/Pifer pose source, not StatsBomb. | Archived unvalidated pose evidence; verify_project copies summary.csv only, not a model retraining. |
| `data/processed/comparison.csv` | 13 | StatsBomb event-level rows: event ID, match/player IDs, coordinates, outcomes and derived directions/predictions. | v1 history/target/evaluation evidence. Core readers use penalties.csv, historical_penalties.csv and the two comparison.csv files; other tables document the saved evaluation streams. |
| `data/processed/decision_tree/predictions.csv` | 33 | Kick/frame-level labels, features and/or predictions; Li/Pifer pose source, not StatsBomb. | Archived pose provenance; inputs to the decision-tree script where applicable, not primary StatsBomb history. |
| `data/processed/decision_tree/summary.csv` | 9 | Aggregate model counts/accuracy; Li/Pifer pose source, not StatsBomb. | Archived unvalidated pose evidence; verify_project copies summary.csv only, not a model retraining. |
| `data/processed/expanded_history/comparison.csv` | 21 | StatsBomb event-level rows: event ID, match/player IDs, coordinates, outcomes and derived directions/predictions. | v1 history/target/evaluation evidence. Core readers use penalties.csv, historical_penalties.csv and the two comparison.csv files; other tables document the saved evaluation streams. |
| `data/processed/expanded_history/historical_penalties.csv` | 158 | StatsBomb event-level rows: event ID, match/player IDs, coordinates, outcomes and derived directions/predictions. | v1 history/target/evaluation evidence. Core readers use penalties.csv, historical_penalties.csv and the two comparison.csv files; other tables document the saved evaluation streams. |
| `data/processed/expanded_history/match_coverage.csv` | 392 | Source-identifying match rows (`match_id`, date/kickoff, competition/season IDs, target_player_ids); not anonymous aggregate-only. | Read by tools/summarize_historical.py for coverage; generated by experiments.expand_history. |
| `data/processed/expanded_history/original_pilot_rows.csv` | 13 | StatsBomb event-level rows: event ID, match/player IDs, coordinates, outcomes and derived directions/predictions. | v1 history/target/evaluation evidence. Core readers use penalties.csv, historical_penalties.csv and the two comparison.csv files; other tables document the saved evaluation streams. |
| `data/processed/expanded_history/player_coverage.csv` | 51 | Player-level aggregate with `player_id`, name and prior count; no event rows/coordinates, but source identifiers remain. | Coverage evidence; not read by verify_project for the historical scores. |
| `data/processed/expanded_history/world_cup_predictions.csv` | 64 | StatsBomb event-level rows: event ID, match/player IDs, coordinates, outcomes and derived directions/predictions. | v1 history/target/evaluation evidence. Core readers use penalties.csv, historical_penalties.csv and the two comparison.csv files; other tables document the saved evaluation streams. |
| `data/processed/penalties.csv` | 64 | StatsBomb event-level rows: event ID, match/player IDs, coordinates, outcomes and derived directions/predictions. | v1 history/target/evaluation evidence. Core readers use penalties.csv, historical_penalties.csv and the two comparison.csv files; other tables document the saved evaluation streams. |
| `reports/experiment_status.csv` | 6 | Aggregate experiment/status or method/cohort scores; no event, match or player records. | Published status/results; regenerated by verify_project. |
| `reports/final_results.csv` | 21 | Aggregate experiment/status or method/cohort scores; no event, match or player records. | Published status/results; regenerated by verify_project. |

Summary of the 19: **6 StatsBomb event-row CSVs, 1 source-identifying match table, 1 player-ID aggregate, 9 separate-source pose CSVs and 2 aggregate results/status CSVs**. Removing “all 19” would also remove unrelated pose and aggregate evidence; that is not a targeted response to the StatsBomb issue.

### Other committed files carrying or reporting StatsBomb-derived material

| File | Event-level, identifiable, or aggregate-only? | Consequence |
| --- | --- | --- |
| `OBJECTIVE.md` | Aggregate scores and study scope only; no event/player/match IDs or event rows. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `README.md` | Analytical prose/tables, plus an isolated Post example at y=35.9; no bulk event table. Thus not literally devoid of event-specific values. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `docs/exploration/EXPANDED_RESULTS.md` | Aggregate coverage/scores including named-player prior counts; no source IDs or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `docs/exploration/SENSITIVITY_RESULTS.md` | Aggregate sensitivity and named-player concentration summaries; no event rows/coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `docs/protocol_v2.md` | Design, conventions and explicit Messi/Mbappé source player IDs 5503/3009 as exclusion selectors; no observed event table. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `output/pdf/final_report.pdf` | Rendered representation of the same report, including that isolated coordinate example. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/final_report.md` | Analytical prose/tables plus the same isolated Post example at y=35.9; not a source event table. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/final_report.tex` | TeX representation of the same analytical report and isolated coordinate example. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/historical_summary.json` | Mixed: 21 per-attempt event IDs/history counts, player-ID summaries, plus two identified shot examples with y_goal and outcome. Not aggregate-only. | Needs consideration alongside v1 CSVs if choosing source-record removal. |
| `reports/protected_files_before_cleanup.json` | Source-record-identifying metadata: local StatsBomb match JSON filenames and hashes among 1,478 paths; not event payloads/coordinates, but match IDs occur in filenames. | Needs consideration alongside v1 CSVs if choosing source-record removal. |
| `reports/review_verification.txt` | Aggregate historical scores and player-level counts with StatsBomb player IDs; no complete event rows/coordinates. | Needs consideration alongside v1 CSVs if choosing source-record removal. |
| `reports/v2/CHANGELOG.md` | File-level change descriptions; not source event data. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/REPORT.md` | Aggregate coverage, score grids, transition table, intervals, diagnostics and hypothetical power; no per-event source rows. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/attribution.json` | Logo source URL, hash and purpose; attribution metadata, not event data. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/competition_seasons.csv` | Competition/season-level counts and competition/season IDs only; no match/player/event IDs or event rows. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/curve.csv` | Model/scenario-level score/count/interval aggregates; no event/player/match rows or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/curve_Out_fourth_class.csv` | Model/scenario-level score/count/interval aggregates; no event/player/match rows or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/curve_narrow.csv` | Model/scenario-level score/count/interval aggregates; no event/player/match rows or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/curve_non_shootout.csv` | Model/scenario-level score/count/interval aggregates; no event/player/match rows or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/curve_shootout.csv` | Model/scenario-level score/count/interval aggregates; no event/player/match rows or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/curve_wide.csv` | Model/scenario-level score/count/interval aggregates; no event/player/match rows or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/curve_without_Messi_Mbappe.csv` | Model/scenario-level score/count/interval aggregates; no event/player/match rows or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/log_loss_curve.pdf` | Plots of model/scenario aggregate metrics and intervals; no source event/player/match rows or coordinate plots. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/log_loss_curve.png` | Plots of model/scenario aggregate metrics and intervals; no source event/player/match rows or coordinate plots. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/offline_reproduction.txt` | Aggregate primary model scores and progress; no per-attempt rows/IDs. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/permutation_tests.json` | Aggregate diagnostics and 3x3 transition counts; no individual transition rows or IDs. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/power.csv` | Hypothetical simulated aggregates, not StatsBomb observations. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/reproduction_check.json` | Hashes of aggregate files/figures and offline-check record; not event data. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/robustness.csv` | Model/scenario-level score/count/interval aggregates; no event/player/match rows or coordinates. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/robustness.png` | Plots of model/scenario aggregate metrics and intervals; no source event/player/match rows or coordinate plots. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/source_summary.json` | Aggregate inventory/exclusions, source revision/input hash and terms; no player/match/event row inventory. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/summary.json` | Aggregate sample/threshold counts, k counts, metrics, design/environment and source input hash; no player/match/event rows. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/v1_csv_hashes.json` | Paths and SHA-256 hashes of published v1 CSVs; not the data contents or source IDs. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `reports/v2/verification.txt` | Aggregate historical scores and player-level counts with StatsBomb player IDs; no complete event rows/coordinates. | Needs consideration alongside v1 CSVs if choosing source-record removal. |
| `reports/verification.json` | Aggregate verification scores/counts/status only. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `src/v2/run.py` | Analysis/report-generation code and scenario names; does not embed the actual event input rows. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `src/v2/sequential.py` | Code includes the same two real player-ID exclusion selectors; not an extracted event table. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |
| `tools/summarize_historical.py` | Code includes two real player-ID selectors; writes event-bearing historical_summary.json when run, rather than embedding those event rows in the script. | Keep the distinction between analysis, provenance and redistribution; no automatic removal proposed. |

The remaining tracked files are code, synthetic test fixtures, dependency manifests, empty placeholders, pose-source evidence or design notes rather than additional StatsBomb event extracts. A synthetic geometry test containing 35.9 is a boundary fixture, not a copied event record. The guided HTML demo embeds Li/Pifer ankle coordinates, not StatsBomb pitch coordinates. The source downloader and history-extension code describe how to retrieve events; that does not mean their files contain source events.

### README consistency finding and options (no decision made)

**The current packaging is inconsistent with a repository-wide reading of the cited restriction.** The narrower statement that *new v2* event inputs are local-only matches the tracked v2 artifacts. The v1 promise to reproduce offline from committed CSVs is operationally supported precisely because v1 source event rows are committed. The README separately acknowledges source conditions but does not establish permission for that v1 redistribution. Calling these files derived tables does not resolve the conflict. Its v2 report statement that only aggregate analysis is committed is false if read as applying to the entire repository, and needs explicit v2 scope. The pinned agreement has no verified v1 exemption here.

| Option for the author | Changes to public packaging | Effect on v1 reproduction |
| --- | --- | --- |
| Obtain/verify written StatsBomb permission and retain v1 records | Keep the 19 originals unchanged; record the verified permission scope and make the README v1/v2 distinction explicit. | Existing committed-CSV offline reproduction remains intact. Permission has not been verified. |
| Publish aggregates only for v1, with one-time local source acquisition | On approval, stop tracking source-bearing v1 tables/JSON and consider ID-bearing metadata; keep protected originals privately byte-identical. Add pinned v1 reconstruction/local-input instructions and adapt the verifier to the chosen local paths. | Fresh clones need a download or separately permitted local inputs before v1 recomputation. Reconstructing the exact original selected cohort must be implemented and checked; the existing current-source pilot command alone is not proof of exact reconstruction. |
| Publish aggregates and archive numerical v1 results without event-level reproduction | On approval, keep score tables, code/protocol and aggregate verification, remove source records from the current tree and clearly limit the claim. | A fresh clone can read the frozen results but cannot independently recompute v1 event-level scores without private/permitted inputs. |
| Retain the current tree while seeking clarification | No data change yet; narrow wording and disclose the unresolved v1 permission. | Offline v1 reproduction stays available, but the redistribution concern remains unresolved; a wording fix is not permission. |

No option is selected. The no-deletion/19-file preservation instruction rules out executing the second or third option without a new explicit authorization. Moving data within a public repository does not cure redistribution. Also, **a normal deletion commit does not erase earlier published history**; without history rewriting, old source data remain reachable. If permission requires removal from historical commits, that is a separate conflict with the current no-rewrite instruction, not something this audit can silently solve. The separate pose-data licence was not established in this StatsBomb audit.

## 3. Complete tracked-file inventory

Every one of the 118 baseline tracked paths appears once below. For all GENERATED, DUPLICATE and CLUTTER paths, the table names the referring files (or explicitly says none), likely breakage and a proposed action. Nothing in this table is an instruction already executed.

| Tracked file | Class | Reason / references | Effect and proposed action after approval |
| --- | --- | --- | --- |
| `.gitignore` | ESSENTIAL | Protects local source/media/cache paths and excludes build artifacts. | Retain. |
| `OBJECTIVE.md` | ESSENTIAL | States the v1 objective; README links it. Needs v1 label and v2 protocol link after approval. | Label this v1 and link the v2 protocol, or introduce v2 first, after approval. |
| `README.md` | ESSENTIAL | Project landing page, reproduction instructions and attribution. | Retain. |
| `data/processed/.gitkeep` | ESSENTIAL | Empty placeholder also listed in the private-media protection manifest; removing it requires deliberately updating that audit, even though the directory has other tracked files. | Retain. |
| `data/processed/body_cue_comparison/STATUS.md` | ESSENTIAL | Status warning beside unvalidated pose results; protects against treating these CSVs as validated findings. | Retain. |
| `data/processed/body_cue_comparison/predictions_delay_3.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/body_cue_comparison/predictions_delay_5.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/body_cue_comparison/predictions_delay_7.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/body_cue_comparison/primary_exclusions.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/body_cue_comparison/primary_features.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/body_cue_comparison/primary_folds.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/body_cue_comparison/summary.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/comparison.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/decision_tree/STATUS.md` | ESSENTIAL | Status warning beside unvalidated pose results; protects against treating these CSVs as validated findings. | Retain. |
| `data/processed/decision_tree/predictions.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/decision_tree/summary.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/expanded_history/comparison.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/expanded_history/historical_penalties.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/expanded_history/match_coverage.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/expanded_history/original_pilot_rows.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/expanded_history/player_coverage.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/expanded_history/world_cup_predictions.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/processed/penalties.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `data/raw/.gitkeep` | ESSENTIAL | Retains the public raw-data destination without source content; also hash-protected by the private-media manifest. | Retain. |
| `docs/exploration/BODY_CUE_RESULTS.md` | ESSENTIAL | Archived intermediate record with status caveats and experiment-specific detail; already separated from final reports. Move only if consolidating the archive, not delete as an exact duplicate. | Keep in the existing exploration archive; no cosmetic move needed. |
| `docs/exploration/DECISION_TREE_RESULTS.md` | ESSENTIAL | Archived intermediate record with status caveats and experiment-specific detail; already separated from final reports. Move only if consolidating the archive, not delete as an exact duplicate. | Keep in the existing exploration archive; no cosmetic move needed. |
| `docs/exploration/EXPANDED_RESULTS.md` | ESSENTIAL | Archived intermediate record with status caveats and experiment-specific detail; already separated from final reports. Move only if consolidating the archive, not delete as an exact duplicate. | Keep in the existing exploration archive; no cosmetic move needed. |
| `docs/exploration/RESEARCH_NOTES.md` | ESSENTIAL | Archived intermediate record with status caveats and experiment-specific detail; already separated from final reports. Move only if consolidating the archive, not delete as an exact duplicate. | Keep in the existing exploration archive; no cosmetic move needed. |
| `docs/exploration/SENSITIVITY_RESULTS.md` | ESSENTIAL | Archived intermediate record with status caveats and experiment-specific detail; already separated from final reports. Move only if consolidating the archive, not delete as an exact duplicate. | Keep in the existing exploration archive; no cosmetic move needed. |
| `docs/protocol_v2.md` | ESSENTIAL | Committed v2 design and two pre-result amendments; preserve its chronology. | Retain. |
| `docs/protocols/BODY_CUE_COMPARISON_PROTOCOL.md` | ESSENTIAL | Archived experiment protocol; preserves timing/eligibility/rule provenance rather than merely repeating results. | Retain. |
| `docs/protocols/DECISION_TREE_PROTOCOL.md` | ESSENTIAL | Archived experiment protocol; preserves timing/eligibility/rule provenance rather than merely repeating results. | Retain. |
| `docs/protocols/EXPANDED_PROTOCOL.md` | ESSENTIAL | Archived experiment protocol; preserves timing/eligibility/rule provenance rather than merely repeating results. | Retain. |
| `docs/protocols/FOOT_MEASUREMENT_PROTOCOL.md` | ESSENTIAL | Archived experiment protocol; preserves timing/eligibility/rule provenance rather than merely repeating results. | Retain. |
| `docs/protocols/SENSITIVITY_PROTOCOL.md` | ESSENTIAL | Archived experiment protocol; preserves timing/eligibility/rule provenance rather than merely repeating results. | Retain. |
| `docs/protocols/TORSO_LEAN_PROTOCOL.md` | ESSENTIAL | Archived experiment protocol; preserves timing/eligibility/rule provenance rather than merely repeating results. | Retain. |
| `experiments/__init__.py` | ESSENTIAL | Package marker for the documented module/import structure. | Retain. |
| `experiments/check_sensitivity.py` | ESSENTIAL | Archived experiment implementation; preserve for historical result traceability and test imports. Not a request to rerun pose training. | Retain. |
| `experiments/expand_history.py` | ESSENTIAL | Archived experiment implementation; preserve for historical result traceability and test imports. Not a request to rerun pose training. | Retain. |
| `experiments/experiment_body_cues.py` | ESSENTIAL | Archived experiment implementation; preserve for historical result traceability and test imports. Not a request to rerun pose training. | Retain. |
| `experiments/experiment_decision_tree.py` | ESSENTIAL | Archived experiment implementation; preserve for historical result traceability and test imports. Not a request to rerun pose training. | Retain. |
| `experiments/experiment_torso_lean.py` | ESSENTIAL | Archived experiment implementation; preserve for historical result traceability and test imports. Not a request to rerun pose training. | Retain. |
| `guided_ankles.html` | CLUTTER | No tracked file links to this page; its five built-in examples require untracked photos_orientation/sequence_03/photo_*.jpg. | Removing it loses this optional guided demo; no Python imports, tests or verify_project consumer. The generic point picker remains. Remove after approval, or archive only if the author still uses it. |
| `output/pdf/final_report.pdf` | ESSENTIAL | Readable final report linked by README; move to reports/final_report.pdf and update links/build path after approval. | Move to reports/final_report.pdf; update README, tools/build_report.py, v2 changelog and any other exact path references. Keep source md/tex files. |
| `point_picker.html` | ESSENTIAL | Generic image-point annotation tool; referenced by the complete/late exporter guidance; opens user-selected images without bundled media. | Move to tools/annotation/point_picker.html only with updated generated guidance references; it loads user-selected images, so the generic tool needs no bundled-image rewrite. |
| `reports/experiment_status.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `reports/final_report.md` | ESSENTIAL | Readable report text linked by README; must remain in sync with TeX. | Retain. |
| `reports/final_report.tex` | ESSENTIAL | Editable source used by tools/build_report.py; distinct build role despite repeating report prose. | Retain. |
| `reports/final_results.csv` | ESSENTIAL | Protected original v1 CSV; keep byte-identical at its current path. Content/source classification is in section 2. | Retain. |
| `reports/historical_summary.json` | ESSENTIAL | README-linked descriptive summary; also exposes event-level records, not an aggregate-only file. | Retain. |
| `reports/protected_files_before_cleanup.json` | ESSENTIAL | tools/verify_project.py reads it unconditionally, even with --skip-media-audit; 1,478 path/hash records support the private-media audit. | Keep at its current path unless tools/verify_project.py is deliberately updated. Moving the manifest or altering protected paths can break the private-media hash audit. |
| `reports/review_verification.txt` | DUPLICATE | README.md links it; output overlaps reports/v2/verification.txt (46 tests at v1 review versus 62 after v2). Not byte-identical. | Removing it breaks the README verification link and loses the earlier review transcript, but not any runtime import or score input. Consolidate links on reports/v2/verification.txt; remove the older transcript only after approval. |
| `reports/v2/CHANGELOG.md` | ESSENTIAL | File-level provenance record for the v2 extension, including outputs and code. | Retain. |
| `reports/v2/REPORT.md` | ESSENTIAL | Full v2 methods/results, linked by README; not interchangeable with the short v2 section in the main report. | Retain. |
| `reports/v2/attribution.json` | ESSENTIAL | Provenance URL and checksum of the official attribution logo. | Retain. |
| `reports/v2/competition_seasons.csv` | ESSENTIAL | Aggregate competition/season coverage and penalty counts; no match/player/event rows. | Retain. |
| `reports/v2/curve.csv` | ESSENTIAL | Aggregate fixed-grid/reference/adaptive metrics for the primary scenario; generated by src/v2/run.py, preserved as published evidence. | Retain. |
| `reports/v2/curve_Out_fourth_class.csv` | ESSENTIAL | Aggregate fixed-grid/reference/adaptive metrics for Out_fourth_class; generated by src/v2/run.py, preserved as published evidence. | Retain. |
| `reports/v2/curve_narrow.csv` | ESSENTIAL | Aggregate fixed-grid/reference/adaptive metrics for narrow; generated by src/v2/run.py, preserved as published evidence. | Retain. |
| `reports/v2/curve_non_shootout.csv` | ESSENTIAL | Aggregate fixed-grid/reference/adaptive metrics for non_shootout; generated by src/v2/run.py, preserved as published evidence. | Retain. |
| `reports/v2/curve_shootout.csv` | ESSENTIAL | Aggregate fixed-grid/reference/adaptive metrics for shootout; generated by src/v2/run.py, preserved as published evidence. | Retain. |
| `reports/v2/curve_wide.csv` | ESSENTIAL | Aggregate fixed-grid/reference/adaptive metrics for wide; generated by src/v2/run.py, preserved as published evidence. | Retain. |
| `reports/v2/curve_without_Messi_Mbappe.csv` | ESSENTIAL | Aggregate fixed-grid/reference/adaptive metrics for without_Messi_Mbappe; generated by src/v2/run.py, preserved as published evidence. | Retain. |
| `reports/v2/installed_environment.txt` | ESSENTIAL | Recorded full v2 environment, including SciPy/Matplotlib absent from the older v1 closure lock. | Retain. |
| `reports/v2/log_loss_curve.pdf` | DUPLICATE | src/v2/run.py::_plot writes it; reports/v2/CHANGELOG.md lists it. README and v2 REPORT embed the PNG instead. | No score input, test or README image needs it; removal loses the vector export. The next run recreates it. Optional removal: retain the linked PNG; ignore the PDF export or change only export packaging after approval. |
| `reports/v2/log_loss_curve.png` | ESSENTIAL | Headline figure embedded in README and v2 REPORT; retain. | Retain. |
| `reports/v2/offline_reproduction.txt` | GENERATED | reports/v2/CHANGELOG.md lists this historical network-disabled run log; reports/v2/reproduction_check.json records the matching hashes separately. No runtime reader. | No tests or analysis inputs break. This log is unique evidence of that old run, not byte-regenerable evidence of the same run. Keep unless the hash/verification records are sufficient for the author; if removed, update the changelog reference. Do not fabricate a replacement old log. |
| `reports/v2/permutation_tests.json` | ESSENTIAL | Three aggregate permutation diagnostics and transition counts, not an event table. | Retain. |
| `reports/v2/power.csv` | ESSENTIAL | Hypothetical simulation design/results, not observed football event data. | Retain. |
| `reports/v2/reproduction_check.json` | ESSENTIAL | Recorded offline guard and matched aggregate/PNG hashes; distinguishes verification from analytical results. | Retain. |
| `reports/v2/robustness.csv` | ESSENTIAL | Aggregate scenario sample sizes, paired differences and conditional intervals. | Retain. |
| `reports/v2/robustness.png` | ESSENTIAL | Different figure embedded in v2 REPORT, showing scenario uncertainty; not a duplicate of the main curve. | Retain. |
| `reports/v2/source_summary.json` | ESSENTIAL | Pinned source revision, aggregate coverage/exclusions, provenance hash and source terms. | Retain. |
| `reports/v2/statsbomb_logo.png` | ESSENTIAL | Pinned official attribution image embedded in README and TeX/PDF. | Retain. |
| `reports/v2/summary.json` | ESSENTIAL | Machine-readable primary sample, selection frequencies, metrics, uncertainty and fixed design. | Retain. |
| `reports/v2/v1_csv_hashes.json` | ESSENTIAL | Integrity baseline for exactly the 19 protected v1 CSVs; src/v2/data.py rewrites it from current tracked CSVs during source acquisition; keep a separate original baseline when verifying preservation. | Retain. |
| `reports/v2/verification.txt` | ESSENTIAL | Canonical recorded four-command verification after v2 (62 tests), required by docs/protocol_v2.md. | Retain. |
| `reports/verification.json` | GENERATED | tools/verify_project.py writes this summary; no tracked file reads it. README discusses the verification workflow but does not link this JSON. | No runtime consumer breaks. Re-running verify_project with its default output directory recreates it. Remove after approval and ignore the generated default-path output; retain final_results.csv and experiment_status.csv unchanged. |
| `requirements-lock.txt` | ESSENTIAL | Snapshot of v1 closure environment; not a complete replacement for src/v2/requirements.txt. | Retain as v1 provenance; do not claim it locks the full v2 environment. |
| `requirements-report.txt` | ESSENTIAL | PyMuPDF and requests needed for optional report build/visual rendering. | Retain. |
| `requirements.txt` | ESSENTIAL | v1 runtime/test dependencies; README and archived experiments use it. | Retain. |
| `run_pilot.py` | ESSENTIAL | v1 entry point; imported by tests/test_pipeline.py and experiments/expand_history.py, so leave at root for now. | Retain. |
| `src/__init__.py` | ESSENTIAL | Package marker for the documented module/import structure. | Retain. |
| `src/baselines.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/evaluation.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/extract_penalties.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/geometry.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/v2/__init__.py` | ESSENTIAL | Package marker for the documented module/import structure. | Retain. |
| `src/v2/config.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/v2/data.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/v2/inference.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/v2/models.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/v2/requirements.txt` | ESSENTIAL | Direct v2 dependencies; install together with requirements.txt for all tests. | Retain. |
| `src/v2/run.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/v2/sequential.py` | ESSENTIAL | Runtime extraction, geometry, prediction or inference implementation; used by the entry points and/or tests. | Retain. |
| `src/v2/test_models.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `src/v2/test_sequence.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tests/test_baselines.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tests/test_body_cues.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tests/test_evaluation.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tests/test_expanded_history.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tests/test_geometry.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tests/test_history.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tests/test_pipeline.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tests/test_torso_lean.py` | ESSENTIAL | Synthetic software tests; retain to verify behavior without retraining pose models. | Retain. |
| `tools/__init__.py` | ESSENTIAL | Package marker for the documented module/import structure. | Retain. |
| `tools/analyze_ankles.py` | CLUTTER | No tracked caller, import or named documentation link. Reads local-only sequence_03/all_points.csv. | No tracked tests or reproduction command break; loses optional manual ankle summary CLI. Remove after approval unless manual work still needs this command. |
| `tools/audit_pose_data.py` | ESSENTIAL | Implements the source identity/quality audit supporting archived pose limitations; no public-media reproduction claim. | Retain. |
| `tools/build_report.py` | ESSENTIAL | Compiles reports/final_report.tex and renders the PDF; update output paths only with the proposed PDF move. | Retain. |
| `tools/draw_axes.py` | CLUTTER | No tracked caller, import or named documentation link. Operates on local image folders. | No tests or score reproduction break; loses optional batch axis drawing. point_picker already draws axes interactively. Remove after approval unless batch image export is still wanted. |
| `tools/inspect_pose_source.py` | ESSENTIAL | Source-inspection CLI referenced by docs/exploration/BODY_CUE_RESULTS.md; depends on external pose data. | Retain. |
| `tools/install_tectonic.py` | ESSENTIAL | macOS compiler installer linked by README and tools/build_report.py. | Retain. |
| `tools/prepare_complete_sequences.py` | CLUTTER | No tracked caller/import/named link; creates local media and instructions referring to point_picker.html. | No score reproduction breaks; loses complete-sequence export and its generated guidance. Remove after approval unless retaining the manual-video workflow. |
| `tools/prepare_foot_review.py` | CLUTTER | No tracked caller/import/named link. Reads primary_features.csv and unpublished source pose/media files. | No current result reproduction breaks; loses optional foot-review frame selection. Remove after approval unless continuing the unvalidated annotation work. |
| `tools/prepare_late_photos.py` | CLUTTER | No tracked caller/import/named link; reads local photos_orientation and generates a separate late export. | No tests or score reproduction break; loses earlier late-frame export. Remove after approval; no reason to retain an unused alternate exporter. |
| `tools/review_foot_landmarks.py` | CLUTTER | No tracked caller/import/named link. Reads local sequence_03 point files and writes review images. | No tests or score reproduction break; loses optional local landmark overlays. Remove after approval unless those private reviews are still needed. |
| `tools/summarize_historical.py` | ESSENTIAL | README/report CSV-only descriptive summary CLI; currently writes event-bearing historical_summary.json. | Retain. |
| `tools/verify_project.py` | ESSENTIAL | Recomputes v1 historical scores and copies archived pose summaries; reads the protection manifest before checking --skip-media-audit. | Retain. |

### Explicit runtime constraints on cleanup

- The 19 protected CSVs are all ESSENTIAL by the requested preservation rule, including regenerated/overlapping tables; this does not establish redistribution permission. Their paths/hashes are left unchanged.
- `tools.verify_project` reads `reports/protected_files_before_cleanup.json` before checking `--skip-media-audit`, reads the pilot/history/two comparison inputs, and reads both pose summary.csv tables. Removing the manifest or those tables breaks the public verifier.
- `experiments.experiment_torso_lean`, `experiment_body_cues`, `experiment_decision_tree`, `expand_history` and `run_pilot.py` participate in import/test dependencies; no wholesale deletion of experiments or moving run_pilot.py is proposed. No pose rerun is planned.
- The v2 downloader rewrites v1_csv_hashes.json from the current tracked CSVs and asserts that 19 non-v2 CSVs exist. Do not treat that rewritten manifest as independent proof of preservation: compare against the saved pre-change baseline too. Changing which CSVs are tracked requires an explicit packaging change to the downloader, not just a new README sentence.
- The HTML pages share generic point-picking code but are not exact duplicates: guided_ankles.html adds embedded pose marks and references missing private example photos. Keep point_picker; guided demo is the unused candidate.
- For removed utilities, any later request to recover the manual workflow can use Git history. This is a reason deletion is reversible, not a reason to keep unused files indefinitely.

## 4. Proposed target structure (not applied)

```text
README.md
OBJECTIVE.md                  # v1 label + v2 protocol link, or v2-first overview
requirements.txt              # v1 runtime/tests
requirements-lock.txt         # frozen v1 environment record
requirements-report.txt       # optional PDF build requirements
run_pilot.py                  # retained root import/entry point
.gitignore
src/                          # v1 code plus src/v2/ and v2 dependencies/tests
experiments/                  # retain historical/sensitivity + imported pose modules
tests/
data/                         # 19 originals stay at their existing paths pending data decision
docs/
  protocol_v2.md
  protocols/                  # existing archived v1/pose protocols
  exploration/                # existing exploratory notes; no gratuitous new archive
reports/
  cleanup_audit.md
  final_report.md
  final_report.tex
  final_report.pdf            # moved here from output/pdf/
  final_results.csv
  experiment_status.csv
  historical_summary.json     # retention/publication depends on the data decision
  protected_files_before_cleanup.json
  v2/                         # report, aggregate tables, linked figures, provenance/checks
    verification.txt          # canonical v1 command transcript after v2
    reproduction_check.json
    installed_environment.txt
    ...                       # all numerical evidence retained, except approved redundant export
    readme_verification.txt   # future fresh-clone check, not created during this audit
tools/
  annotation/
    point_picker.html
  ...                         # verifier, summarizer, report builder/installer, source/pose audit
output/                       # generated local outputs only after approved PDF move
```


No `LICENSE` file will be invented or added. Existing source terms/attribution stay visible in README and provenance metadata. No additional root notes file is necessary just to make the root look fuller.

### Concrete approval choices

| Choice | Proposed change | Required companion edits |
| --- | --- | --- |
| PDF placement | Move output/pdf/final_report.pdf to reports/final_report.pdf. | Update builder destination and README/changelog references. Keep previews generated/ignored; future rebuilds must not leave an old tracked PDF. |
| Generic annotation tool | Move point_picker.html to tools/annotation/point_picker.html. | Update the two media exporters if retained. If those exporters are removed, describe the optional annotation tool once in documentation. |
| Unused manual workflow | Remove guided_ankles.html and the six CLUTTER Python utilities listed above, if the author no longer needs them. | None are imported by tests or the primary reproduction path. The guided demo currently lacks its private photos in public clones. Do not add a new archive solely to keep unused copies. |
| Duplicate curve export | Optionally remove reports/v2/log_loss_curve.pdf and ignore its regeneration. | Keep PNG; update changelog; the analysis can still produce a local vector export without committing it. |
| Repeated verification | Optionally remove reports/review_verification.txt; keep canonical reports/v2/verification.txt. | Update README link and changelog if referenced; acknowledge historical 46-vs-62 test context in the retained record rather than claiming identical transcripts. |
| Generated default summary | Optionally remove reports/verification.json and ignore that exact path. | No consumer; keep all 19 CSV files unchanged. |
| Offline rerun transcript | Retain by default because it records a distinct network-disabled run; remove only if explicitly approved. | If removed, keep reproduction_check.json and verification.txt; update changelog reference. |
| Event-data publication | Choose one of section 2 options separately. | Could change v1 reproduction and conflicts with 19-file preservation if source files are untracked; no default decision. |

No numerical table/CSV will be changed by a cosmetic move or documentation edit. No new hypothesis, training or score tuning is proposed.

## 5. Earlier requested README/report edits: checked, not yet applied

- Keep the requested v2-first title/context/result/figure/reproduction/limitations structure. The stored fixed-grid minimum is `k=64`, log-loss `0.9642899205867503`; it is descriptive, not a prospective winner.
- The protocol lists two amendments: **Pre-result licence clarification** (publication packaging, after original protocol but before v2 extraction/results) and **User-requested amendment before model evaluation** (k=4, 20 earlier available evaluations, tie preference; source collection had already begun). Describe that timing accurately. Use pre-specified, with the requested one-time external-registry disclaimer; also update generated prose strings in src/v2/run.py or a rerun will reintroduce older wording.
- The stored wide-zone difference is **+0.005766277467783799**, interval **[0.0005368049347918382, 0.011813898514018296]**. It favours the population rule because higher adaptive loss is worse. **The point-estimate sign does not flip**: both original and wide differences are positive. What changes is whether the interval includes zero. The requested phrase saying the sign depends on the class definition would be inaccurate for these v2 outputs; use the actual distinction instead. The older v1 accuracy contrast ties under its wide definition; that is a separate result.
- Update the exact requested author/ChatGPT/Codex disclosure in README and both report sources together and align generated report prose so reruns do not restore conflicting disclosure. Keep the personal-study sentence; change no scientific values.
- Keep one logo and one pinned licence URL in README; remove the duplicate master-branch logo/link only after approval. The source provenance JSON may still record its own pinned URL; the one-link constraint concerns README.
- Label the local CSV reproduction section explicitly v1; include src/v2 requirements where all 62 tests are claimed. Keep the report md/tex/PDF in sync, with a visual check of every rebuilt page. These edits are pending, not claimed complete.

### Read-only integrity/link/ancestry checks already performed

| Check | Audit result |
| --- | --- |
| Original v1 CSV hashes | All 19 match reports/v2/v1_csv_hashes.json. |
| Current README relative links/images | All 13 existing explicit local Markdown/HTML targets resolve on disk. This does not validate private images referenced inside the HTML demo. |
| Build clutter tracked | No tracked aux/log/out, cache directory or visual-review page PNG. |
| Literal old protocol commit IDs | fd2a8b4, 69d1c1a and 0559205 are **not reachable from main**. They remain local objects, but that is not main ancestry. |
| Current corresponding commits | 5e4148481b926ecca551894ccf43513267857abc (initial protocol), a87d858853d9372a0bb768a380a794b48e167acb (licence clarification), b2e2e0a4395c0fe1389efbeca3e7f39a872a2473 (default/burn-in amendment) are reachable from main, before the v2 result commit. |
| Reason for changed commit IDs | Earlier user-approved message renames changed descendant commit IDs; no rewrite is performed for this task. Update documentation to current reachable IDs instead of claiming the old IDs pass. Restoring old ancestry would be a separate history operation and is not proposed. |
| Fresh clone/new environment/every README command | **Not run during this audit-only phase.** No verification transcript is fabricated; all full checks await approval and the final README text. |

## 6. Verification plan after approval

1. Implement only selected moves/removals and the approved README/report packaging changes. Update direct links and runtime paths, and add only genuinely generated outputs to .gitignore. Leave all 19 original CSVs byte-identical.
2. Copy/clone the candidate branch into a new temporary directory and create a new virtual environment. Run each executable README code block exactly as written, in order; distinguish it from optional commands mentioned in prose. Record OS/tool/network prerequisites. The report compiler installer currently supports macOS only. A fresh v2 reproduction must first download the pinned source; caches from the current checkout do not count as a fresh-clone pass.
3. Save exact command, exit status and output to reports/v2/readme_verification.txt. Run the four v1 checks (pytest, pilot CSV entry point, verify_project with --skip-media-audit, sensitivity), plus the v2 source/download/reproduction blocks and optional PDF-build block if retained in README. Do not run archived pose model training.
4. Verify unchanged v1 scores 7/13 vs 6/13, 8/13 vs 8/13, 14/21 vs 12/21 and all 19 SHA-256 values. Compare published aggregate v2 numerical tables/hashes without changing result values; handle PDF binary build metadata separately. Check every README relative path/image and visually inspect every page of the relocated rebuilt PDF.
5. Report old-ID ancestry failures plainly and cite the current corresponding reachable protocol commits; do not rewrite history.
6. Show the author the proposed commit message and wait for approval before making the commit, in line with the standing preference. A possible message is **Update documentation and project layout**; it has not been committed or approved.

## 7. Open decisions and uncertainty

- Which section 2 data-publication option the author selects; separate StatsBomb written permission and registration/compliance have not been verified. No conclusion about permission for the existing v1 source files is guessed.
- Whether private manual-media workflows still need any of the seven CLUTTER paths. No tracked dependency proves that they do; no private-use search outside this project was performed.
- Whether to retain the optional vector figure and distinct offline log; those are presentation/provenance choices, not scientific result changes.
- Whether to amend the requested v2 wide-zone sentence as explained above; the stored numbers do not support a sign flip.
- Fresh-clone command success remains untested until the approved candidate README and structure exist.
- No removal, move, README change, PDF rebuild, numerical recomputation, commit, push or history rewrite has been performed as part of this audit. Only the requested branch and this audit document are created.

## 8. Approved cleanup execution

The author approved the proposal. Applied moves: final PDF to reports/final_report.pdf, generic point picker to tools/annotation/point_picker.html. Removed the seven CLUTTER paths, reports/review_verification.txt, reports/verification.json and the redundant tracked vector curve PDF. The distinct offline_reproduction.txt log is retained. All 19 original CSVs remain at their original paths; no source-data publication option was selected. README/report wording and build/link paths were updated as proposed. The approved commit message is **Update documentation and project layout**. Fresh-clone results are recorded separately in reports/v2/readme_verification.txt.

### Verification outcome after approval

All four final README command blocks passed in a fresh local clone with the candidate patch applied, a new virtual environment and no inherited source inputs/cache. All 2,616 matches were downloaded from the pinned official source; 1,026 penalties and 485 evaluated attempts were reproduced. All 62 tests and the v1 checks passed: 7/13 versus 6/13, 8/13 versus 8/13, and 14/21 versus 12/21. Every original CSV is byte-identical. The v2 numerical tables/analysis fields and both PNG figures match the baseline. All 18 explicit README relative-link/image occurrences resolve. The PDF was rebuilt in reports/ and all seven pages visually checked; its fresh-build render is identical. Exact final commands/output and the three expected old-commit ancestry failures are recorded in v2/readme_verification.txt.

The baseline data-publication options remain undecided; no event-level source file was removed or edited. The generic point picker is retained at its new path; the six unused private-media utilities and guided demo were removed. The canonical v2 verification and distinct offline-run log remain. No pose model was retrained and main was not changed.
