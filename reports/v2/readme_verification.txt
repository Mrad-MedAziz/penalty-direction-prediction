Final README command verification — cleanup candidate

Commands are grouped in final README block order, not execution time. The final v1 block was rerun literally in the same fresh environment while the independent source download was running. Its local-output redirects supersede an initial candidate variant that printed event-level history to a private log. Only the final README command/output is included below. No source inputs or source cache were copied from the working checkout.

Fresh clone of local cleanup branch, with the exact uncommitted candidate patch/new files applied before verification; no existing venv, source inputs or source caches copied.
Verification root: /private/tmp/penalty-cleanup-fresh-njxre2if/repository
Started: 2026-11-30 11:33:33 CET
Base commit: 8cc7b077d08f285eff9638abbb0e70a3e610ff1c
README blocks: 4

=== README block 1 ===
python3 -m venv .venv
source .venv/bin/activate

BLOCK_RESULT {"block": 1, "exit_code": 0, "elapsed_seconds": 1.25}

=== README block 2 ===
pip install -r requirements.txt -r src/v2/requirements.txt
python -m src.v2.data
python -m src.v2.run

Collecting statsbombpy (from -r requirements.txt (line 1))
  Using cached statsbombpy-1.22.0-py3-none-any.whl.metadata (63 kB)
Collecting pandas (from -r requirements.txt (line 2))
  Using cached pandas-3.1.1-cp314-cp314-macosx_11_0_arm64.whl.metadata (16 kB)
Collecting pytest (from -r requirements.txt (line 3))
  Using cached pytest-9.2.0-py3-none-any.whl.metadata (7.9 kB)
Collecting requests (from -r requirements.txt (line 4))
  Using cached requests-2.34.2-py3-none-any.whl.metadata (4.8 kB)
Collecting opencv-python-headless (from -r requirements.txt (line 5))
  Using cached opencv_python_headless-5.1.0.95-cp37-abi3-macosx_15_0_arm64.whl.metadata (20 kB)
Collecting scikit-learn (from -r requirements.txt (line 6))
  Using cached scikit_learn-1.9.1-cp314-cp314-macosx_12_0_arm64.whl.metadata (9.3 kB)
Collecting numpy (from -r requirements.txt (line 7))
  Using cached numpy-2.5.5-cp314-cp314-macosx_14_0_arm64.whl.metadata (6.6 kB)
Collecting scipy (from -r src/v2/requirements.txt (line 3))
  Using cached scipy-1.18.1-cp314-cp314-macosx_14_0_arm64.whl.metadata (62 kB)
Collecting matplotlib (from -r src/v2/requirements.txt (line 4))
  Using cached matplotlib-3.11.2-cp314-cp314-macosx_11_0_arm64.whl.metadata (80 kB)
Collecting tabulate (from -r src/v2/requirements.txt (line 6))
  Using cached tabulate-0.10.0-py3-none-any.whl.metadata (40 kB)
Collecting requests-cache (from statsbombpy->-r requirements.txt (line 1))
  Using cached requests_cache-1.3.3-py3-none-any.whl.metadata (9.4 kB)
Collecting inflect (from statsbombpy->-r requirements.txt (line 1))
  Using cached inflect-7.6.0-py3-none-any.whl.metadata (25 kB)
Collecting joblib (from statsbombpy->-r requirements.txt (line 1))
  Using cached joblib-1.6.0-py3-none-any.whl.metadata (6.5 kB)
Collecting python-dateutil>=2.9.0 (from pandas->-r requirements.txt (line 2))
  Using cached python_dateutil-4.0.0-py3-none-any.whl.metadata (7.3 kB)
Collecting iniconfig>=2 (from pytest->-r requirements.txt (line 3))
  Using cached iniconfig-2.3.1-py3-none-any.whl.metadata (2.8 kB)
Collecting packaging>=24 (from pytest->-r requirements.txt (line 3))
  Using cached packaging-26.4-py3-none-any.whl.metadata (3.5 kB)
Collecting pluggy<2,>=1.6 (from pytest->-r requirements.txt (line 3))
  Using cached pluggy-1.7.0-py3-none-any.whl.metadata (5.0 kB)
Collecting pygments>=2.15 (from pytest->-r requirements.txt (line 3))
  Using cached pygments-2.21.0-py3-none-any.whl.metadata (2.5 kB)
Collecting charset_normalizer<4,>=2 (from requests->-r requirements.txt (line 4))
  Using cached charset_normalizer-3.5.3-cp314-cp314-macosx_10_15_universal2.whl.metadata (43 kB)
Collecting idna<4,>=2.5 (from requests->-r requirements.txt (line 4))
  Using cached idna-3.20-py3-none-any.whl.metadata (7.2 kB)
Collecting urllib3<3,>=1.26 (from requests->-r requirements.txt (line 4))
  Using cached urllib3-2.8.0-py3-none-any.whl.metadata (7.4 kB)
Collecting certifi>=2023.5.7 (from requests->-r requirements.txt (line 4))
  Using cached certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)
Collecting narwhals>=2.0.1 (from scikit-learn->-r requirements.txt (line 6))
  Using cached narwhals-2.29.0-py3-none-any.whl.metadata (15 kB)
Collecting threadpoolctl>=3.5.0 (from scikit-learn->-r requirements.txt (line 6))
  Using cached threadpoolctl-3.8.0-py3-none-any.whl.metadata (29 kB)
Collecting contourpy>=1.0.1 (from matplotlib->-r src/v2/requirements.txt (line 4))
  Using cached contourpy-1.4.0-cp314-cp314-macosx_11_0_arm64.whl.metadata (3.8 kB)
Collecting cycler>=0.10 (from matplotlib->-r src/v2/requirements.txt (line 4))
  Using cached cycler-0.12.1-py3-none-any.whl.metadata (3.8 kB)
Collecting fonttools>=4.28.2 (from matplotlib->-r src/v2/requirements.txt (line 4))
  Using cached fonttools-4.69.1-cp314-cp314-macosx_10_15_universal2.whl.metadata (147 kB)
Collecting kiwisolver>=1.3.1 (from matplotlib->-r src/v2/requirements.txt (line 4))
  Using cached kiwisolver-1.5.1-cp314-cp314-macosx_11_0_arm64.whl.metadata (5.2 kB)
Collecting pillow>=9 (from matplotlib->-r src/v2/requirements.txt (line 4))
  Using cached pillow-13.0.0-cp314-cp314-macosx_11_0_arm64.whl.metadata (9.1 kB)
Collecting pyparsing>=3 (from matplotlib->-r src/v2/requirements.txt (line 4))
  Using cached pyparsing-3.3.3-py3-none-any.whl.metadata (5.9 kB)
Collecting cloudpickle>=3.0 (from joblib->statsbombpy->-r requirements.txt (line 1))
  Using cached cloudpickle-3.1.3-py3-none-any.whl.metadata (7.1 kB)
Collecting tzdata (from python-dateutil>=2.9.0->pandas->-r requirements.txt (line 2))
  Using cached tzdata-2026.6-py2.py3-none-any.whl.metadata (1.4 kB)
Collecting jaraco.functools (from inflect->statsbombpy->-r requirements.txt (line 1))
  Using cached jaraco_functools-4.6.0-py3-none-any.whl.metadata (2.9 kB)
Collecting more_itertools>=8.5.0 (from inflect->statsbombpy->-r requirements.txt (line 1))
  Using cached more_itertools-11.2.1-py3-none-any.whl.metadata (42 kB)
Collecting typeguard>=4.0.1 (from inflect->statsbombpy->-r requirements.txt (line 1))
  Using cached typeguard-4.6.1-py3-none-any.whl.metadata (3.8 kB)
Collecting typing_extensions>=4.14.0 (from typeguard>=4.0.1->inflect->statsbombpy->-r requirements.txt (line 1))
  Using cached typing_extensions-4.16.0-py3-none-any.whl.metadata (3.3 kB)
Collecting attrs>=21.2 (from requests-cache->statsbombpy->-r requirements.txt (line 1))
  Using cached attrs-26.1.0-py3-none-any.whl.metadata (8.8 kB)
Collecting cattrs>=22.2 (from requests-cache->statsbombpy->-r requirements.txt (line 1))
  Using cached cattrs-26.2.1-py3-none-any.whl.metadata (8.5 kB)
Collecting platformdirs>=2.5 (from requests-cache->statsbombpy->-r requirements.txt (line 1))
  Downloading platformdirs-4.14.9-py3-none-any.whl.metadata (5.7 kB)
Collecting url-normalize>=2.0 (from requests-cache->statsbombpy->-r requirements.txt (line 1))
  Using cached url_normalize-4.0.0-py3-none-any.whl.metadata (38 kB)
Using cached statsbombpy-1.22.0-py3-none-any.whl (18 kB)
Using cached pandas-3.1.1-cp314-cp314-macosx_11_0_arm64.whl (11.3 MB)
Using cached pytest-9.2.0-py3-none-any.whl (411 kB)
Using cached pluggy-1.7.0-py3-none-any.whl (27 kB)
Using cached requests-2.34.2-py3-none-any.whl (73 kB)
Using cached charset_normalizer-3.5.3-cp314-cp314-macosx_10_15_universal2.whl (388 kB)
Using cached idna-3.20-py3-none-any.whl (69 kB)
Using cached urllib3-2.8.0-py3-none-any.whl (135 kB)
Using cached opencv_python_headless-5.1.0.95-cp37-abi3-macosx_15_0_arm64.whl (25.8 MB)
Using cached scikit_learn-1.9.1-cp314-cp314-macosx_12_0_arm64.whl (8.3 MB)
Using cached numpy-2.5.5-cp314-cp314-macosx_14_0_arm64.whl (5.5 MB)
Using cached scipy-1.18.1-cp314-cp314-macosx_14_0_arm64.whl (20.5 MB)
Using cached matplotlib-3.11.2-cp314-cp314-macosx_11_0_arm64.whl (9.3 MB)
Using cached tabulate-0.10.0-py3-none-any.whl (39 kB)
Using cached certifi-2026.11.20-py3-none-any.whl (127 kB)
Using cached contourpy-1.4.0-cp314-cp314-macosx_11_0_arm64.whl (283 kB)
Using cached cycler-0.12.1-py3-none-any.whl (8.3 kB)
Using cached fonttools-4.69.1-cp314-cp314-macosx_10_15_universal2.whl (3.8 MB)
Using cached iniconfig-2.3.1-py3-none-any.whl (7.6 kB)
Using cached joblib-1.6.0-py3-none-any.whl (306 kB)
Using cached cloudpickle-3.1.3-py3-none-any.whl (22 kB)
Using cached kiwisolver-1.5.1-cp314-cp314-macosx_11_0_arm64.whl (64 kB)
Using cached narwhals-2.29.0-py3-none-any.whl (501 kB)
Using cached packaging-26.4-py3-none-any.whl (140 kB)
Using cached pillow-13.0.0-cp314-cp314-macosx_11_0_arm64.whl (4.9 MB)
Using cached pygments-2.21.0-py3-none-any.whl (1.3 MB)
Using cached pyparsing-3.3.3-py3-none-any.whl (126 kB)
Using cached python_dateutil-4.0.0-py3-none-any.whl (92 kB)
Using cached threadpoolctl-3.8.0-py3-none-any.whl (32 kB)
Using cached inflect-7.6.0-py3-none-any.whl (37 kB)
Using cached more_itertools-11.2.1-py3-none-any.whl (74 kB)
Using cached typeguard-4.6.1-py3-none-any.whl (37 kB)
Using cached typing_extensions-4.16.0-py3-none-any.whl (45 kB)
Using cached jaraco_functools-4.6.0-py3-none-any.whl (11 kB)
Using cached requests_cache-1.3.3-py3-none-any.whl (70 kB)
Using cached attrs-26.1.0-py3-none-any.whl (67 kB)
Using cached cattrs-26.2.1-py3-none-any.whl (74 kB)
Downloading platformdirs-4.14.9-py3-none-any.whl (94 kB)
Using cached url_normalize-4.0.0-py3-none-any.whl (35 kB)
Using cached tzdata-2026.6-py2.py3-none-any.whl (348 kB)
Installing collected packages: urllib3, tzdata, typing_extensions, threadpoolctl, tabulate, pyparsing, pygments, pluggy, platformdirs, pillow, packaging, numpy, narwhals, more_itertools, kiwisolver, iniconfig, idna, fonttools, cycler, cloudpickle, charset_normalizer, certifi, attrs, url-normalize, typeguard, scipy, requests, python-dateutil, pytest, opencv-python-headless, joblib, jaraco.functools, contourpy, cattrs, scikit-learn, requests-cache, pandas, matplotlib, inflect, statsbombpy

Successfully installed attrs-26.1.0 cattrs-26.2.1 certifi-2026.11.20 charset_normalizer-3.5.3 cloudpickle-3.1.3 contourpy-1.4.0 cycler-0.12.1 fonttools-4.69.1 idna-3.20 inflect-7.6.0 iniconfig-2.3.1 jaraco.functools-4.6.0 joblib-1.6.0 kiwisolver-1.5.1 matplotlib-3.11.2 more_itertools-11.2.1 narwhals-2.29.0 numpy-2.5.5 opencv-python-headless-5.1.0.95 packaging-26.4 pandas-3.1.1 pillow-13.0.0 platformdirs-4.14.9 pluggy-1.7.0 pygments-2.21.0 pyparsing-3.3.3 pytest-9.2.0 python-dateutil-4.0.0 requests-2.34.2 requests-cache-1.3.3 scikit-learn-1.9.1 scipy-1.18.1 statsbombpy-1.22.0 tabulate-0.10.0 threadpoolctl-3.8.0 typeguard-4.6.1 typing_extensions-4.16.0 tzdata-2026.6 url-normalize-4.0.0 urllib3-2.8.0

[notice] A new release of pip is available: 26.2.1 -> 26.3
[notice] To update, run: pip install --upgrade pip
Inventorying all listed male competition/seasons at 4b73468fc5b0f1950f9f66fada70ad3a4f9327cb
In-scope matches to inspect: 2616
Matches checked: 100/2616; penalties extracted: 108
Matches checked: 200/2616; penalties extracted: 217
Matches checked: 300/2616; penalties extracted: 314
Matches checked: 400/2616; penalties extracted: 359
Matches checked: 500/2616; penalties extracted: 388
Matches checked: 600/2616; penalties extracted: 409
Matches checked: 700/2616; penalties extracted: 436
Matches checked: 800/2616; penalties extracted: 460
Matches checked: 900/2616; penalties extracted: 482
Matches checked: 1000/2616; penalties extracted: 507
Matches checked: 1100/2616; penalties extracted: 544
Matches checked: 1200/2616; penalties extracted: 568
Matches checked: 1300/2616; penalties extracted: 611
Matches checked: 1400/2616; penalties extracted: 638
Matches checked: 1500/2616; penalties extracted: 658
Matches checked: 1600/2616; penalties extracted: 682
Matches checked: 1700/2616; penalties extracted: 709
Matches checked: 1800/2616; penalties extracted: 728
Matches checked: 1900/2616; penalties extracted: 756
Matches checked: 2000/2616; penalties extracted: 783
Matches checked: 2100/2616; penalties extracted: 804
Matches checked: 2200/2616; penalties extracted: 876
Matches checked: 2300/2616; penalties extracted: 935
Matches checked: 2400/2616; penalties extracted: 966
Matches checked: 2500/2616; penalties extracted: 998
Matches checked: 2600/2616; penalties extracted: 1022
Matches checked: 2616/2616; penalties extracted: 1026
{
  "revision": "4b73468fc5b0f1950f9f66fada70ad3a4f9327cb",
  "start": "2000-01-01",
  "end": "2026-11-28",
  "gender": "male",
  "matches": 2616,
  "penalties": 1026,
  "players_all_nonmissing": 529,
  "competitions": 11,
  "seasons_with_matches": 47,
  "excluded_reasons": {
    "eligible": 998,
    "Out": 19,
    "missing_required_fields": 9
  },
  "labelled_out_including_other_missing_fields": 19,
  "missing_date_match_entries": 0,
  "outside_window_match_entries": 35,
  "retrieval_errors": [],
  "inputs_csv_sha256": "a168bc8a1db35713e077abb81897674896370ecbff475c40be6f45ed8cd48f7d",
  "licence": {
    "name": "StatsBomb Public Data User Agreement",
    "url": "https://github.com/statsbomb/open-data/blob/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/LICENSE.pdf",
    "research_and_public_analysis": "permitted under source terms",
    "sha256": "a5462e69aeb71a39268b760b110c5c2190a2e0cee3015ba976f66bd71f6c2bb4",
    "event_level_redistribution": "restricted by sections 1.2.1 and 7; inputs and predictions kept local",
    "existing_v1_redistribution_permission": "TODO: author confirmation; original files unchanged"
  },
  "other_providers": "Not included: no other-provider licence and coordinate harmonisation audit completed."
}
Primary evaluations: {'attempts': 485, 'players': 169}
      model  attempts  log_loss    brier  accuracy  zero_raw_realised_probability
        k=0       485  4.700262 0.864466  0.470103                            151
      k=0.5       485  1.244556 0.731748  0.468041                              0
        k=1       485  1.125900 0.679759  0.468041                              0
        k=2       485  1.046095 0.637451  0.468041                              0
        k=4       485  1.000050 0.611200  0.482474                              0
        k=8       485  0.977361 0.598365  0.482474                              0
       k=16       485  0.967884 0.593325  0.463918                              0
       k=32       485  0.964735 0.591873  0.482474                              0
       k=64       485  0.964290 0.591885  0.476289                              0
 population       485  0.967253 0.594265  0.465979                              0
always_left       485  7.178370 1.039175  0.480412                            252
    uniform       485  1.098612 0.666667  0.480412                              0
   adaptive       485  0.968803 0.594165  0.490722                              0
Computing pre-specified permutation diagnostics...
Permutation diagnostics: 100/999
Permutation diagnostics: 200/999
Permutation diagnostics: 300/999
Permutation diagnostics: 400/999
Permutation diagnostics: 500/999
Permutation diagnostics: 600/999
Permutation diagnostics: 700/999
Permutation diagnostics: 800/999
Permutation diagnostics: 900/999
Computing hypothetical power design grid...
Matplotlib is building the font cache; this may take a moment.
Offline v2 tables, figures and report complete: /private/tmp/penalty-cleanup-fresh-njxre2if/repository/reports/v2
BLOCK_RESULT {"block": 2, "exit_code": 0, "elapsed_seconds": 499.49}

=== README block 3 (final README, literal rerun) ===
Final README v1 block, run literally in the fresh environment. Detailed player/event output is redirected to ignored local files as written.
python -m pip install -r requirements.txt -r src/v2/requirements.txt
python -m pytest -q
python run_pilot.py --from-csv data/processed/penalties.csv --output-dir output/reproduction/pilot
python -m tools.verify_project --skip-media-audit --output-dir output/reproduction/verification
python -m experiments.check_sensitivity > output/reproduction/sensitivity.txt
python -m tools.summarize_historical > output/reproduction/historical_summary.json

WARNING: The directory '/Users/zizou/Library/Caches/pip' or its parent directory is not owned or is not writable by the current user. The cache has been disabled. Check the permissions and owner of that directory. If executing pip with sudo, you should use sudo's -H flag.
Requirement already satisfied: statsbombpy in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 1)) (1.22.0)
Requirement already satisfied: pandas in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 2)) (3.1.1)
Requirement already satisfied: pytest in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 3)) (9.2.0)
Requirement already satisfied: requests in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 4)) (2.34.2)
Requirement already satisfied: opencv-python-headless in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 5)) (5.1.0.95)
Requirement already satisfied: scikit-learn in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 6)) (1.9.1)
Requirement already satisfied: numpy in ./.venv/lib/python3.14/site-packages (from -r requirements.txt (line 7)) (2.5.5)
Requirement already satisfied: scipy in ./.venv/lib/python3.14/site-packages (from -r src/v2/requirements.txt (line 3)) (1.18.1)
Requirement already satisfied: matplotlib in ./.venv/lib/python3.14/site-packages (from -r src/v2/requirements.txt (line 4)) (3.11.2)
Requirement already satisfied: tabulate in ./.venv/lib/python3.14/site-packages (from -r src/v2/requirements.txt (line 6)) (0.10.0)
Requirement already satisfied: requests-cache in ./.venv/lib/python3.14/site-packages (from statsbombpy->-r requirements.txt (line 1)) (1.3.3)
Requirement already satisfied: inflect in ./.venv/lib/python3.14/site-packages (from statsbombpy->-r requirements.txt (line 1)) (7.6.0)
Requirement already satisfied: joblib in ./.venv/lib/python3.14/site-packages (from statsbombpy->-r requirements.txt (line 1)) (1.6.0)
Requirement already satisfied: python-dateutil>=2.9.0 in ./.venv/lib/python3.14/site-packages (from pandas->-r requirements.txt (line 2)) (4.0.0)
Requirement already satisfied: iniconfig>=2 in ./.venv/lib/python3.14/site-packages (from pytest->-r requirements.txt (line 3)) (2.3.1)
Requirement already satisfied: packaging>=24 in ./.venv/lib/python3.14/site-packages (from pytest->-r requirements.txt (line 3)) (26.4)
Requirement already satisfied: pluggy<2,>=1.6 in ./.venv/lib/python3.14/site-packages (from pytest->-r requirements.txt (line 3)) (1.7.0)
Requirement already satisfied: pygments>=2.15 in ./.venv/lib/python3.14/site-packages (from pytest->-r requirements.txt (line 3)) (2.21.0)
Requirement already satisfied: charset_normalizer<4,>=2 in ./.venv/lib/python3.14/site-packages (from requests->-r requirements.txt (line 4)) (3.5.3)
Requirement already satisfied: idna<4,>=2.5 in ./.venv/lib/python3.14/site-packages (from requests->-r requirements.txt (line 4)) (3.20)
Requirement already satisfied: urllib3<3,>=1.26 in ./.venv/lib/python3.14/site-packages (from requests->-r requirements.txt (line 4)) (2.8.0)
Requirement already satisfied: certifi>=2023.5.7 in ./.venv/lib/python3.14/site-packages (from requests->-r requirements.txt (line 4)) (2026.11.20)
Requirement already satisfied: narwhals>=2.0.1 in ./.venv/lib/python3.14/site-packages (from scikit-learn->-r requirements.txt (line 6)) (2.29.0)
Requirement already satisfied: threadpoolctl>=3.5.0 in ./.venv/lib/python3.14/site-packages (from scikit-learn->-r requirements.txt (line 6)) (3.8.0)
Requirement already satisfied: contourpy>=1.0.1 in ./.venv/lib/python3.14/site-packages (from matplotlib->-r src/v2/requirements.txt (line 4)) (1.4.0)
Requirement already satisfied: cycler>=0.10 in ./.venv/lib/python3.14/site-packages (from matplotlib->-r src/v2/requirements.txt (line 4)) (0.12.1)
Requirement already satisfied: fonttools>=4.28.2 in ./.venv/lib/python3.14/site-packages (from matplotlib->-r src/v2/requirements.txt (line 4)) (4.69.1)
Requirement already satisfied: kiwisolver>=1.3.1 in ./.venv/lib/python3.14/site-packages (from matplotlib->-r src/v2/requirements.txt (line 4)) (1.5.1)
Requirement already satisfied: pillow>=9 in ./.venv/lib/python3.14/site-packages (from matplotlib->-r src/v2/requirements.txt (line 4)) (13.0.0)
Requirement already satisfied: pyparsing>=3 in ./.venv/lib/python3.14/site-packages (from matplotlib->-r src/v2/requirements.txt (line 4)) (3.3.3)
Requirement already satisfied: cloudpickle>=3.0 in ./.venv/lib/python3.14/site-packages (from joblib->statsbombpy->-r requirements.txt (line 1)) (3.1.3)
Requirement already satisfied: tzdata in ./.venv/lib/python3.14/site-packages (from python-dateutil>=2.9.0->pandas->-r requirements.txt (line 2)) (2026.6)
Requirement already satisfied: jaraco.functools in ./.venv/lib/python3.14/site-packages (from inflect->statsbombpy->-r requirements.txt (line 1)) (4.6.0)
Requirement already satisfied: more_itertools>=8.5.0 in ./.venv/lib/python3.14/site-packages (from inflect->statsbombpy->-r requirements.txt (line 1)) (11.2.1)
Requirement already satisfied: typeguard>=4.0.1 in ./.venv/lib/python3.14/site-packages (from inflect->statsbombpy->-r requirements.txt (line 1)) (4.6.1)
Requirement already satisfied: typing_extensions>=4.14.0 in ./.venv/lib/python3.14/site-packages (from typeguard>=4.0.1->inflect->statsbombpy->-r requirements.txt (line 1)) (4.16.0)
Requirement already satisfied: attrs>=21.2 in ./.venv/lib/python3.14/site-packages (from requests-cache->statsbombpy->-r requirements.txt (line 1)) (26.1.0)
Requirement already satisfied: cattrs>=22.2 in ./.venv/lib/python3.14/site-packages (from requests-cache->statsbombpy->-r requirements.txt (line 1)) (26.2.1)
Requirement already satisfied: platformdirs>=2.5 in ./.venv/lib/python3.14/site-packages (from requests-cache->statsbombpy->-r requirements.txt (line 1)) (4.14.9)
Requirement already satisfied: url-normalize>=2.0 in ./.venv/lib/python3.14/site-packages (from requests-cache->statsbombpy->-r requirements.txt (line 1)) (4.0.0)
..............................................................           [100%]
62 passed in 6.90s
Penalty rows: 64
Returning-taker observations: 13
baseline_one_prediction: 7/13 (53.8%)
baseline_two_prediction: 6/13 (46.2%)
{
  "protected_files_verified": 0,
  "media_audit": "skipped",
  "pilot_rows": 64,
  "pilot_accuracy": {
    "baseline_one_prediction": {
      "correct": 7,
      "total": 13,
      "accuracy_percent": 53.84615384615385
    },
    "baseline_two_prediction": {
      "correct": 6,
      "total": 13,
      "accuracy_percent": 46.15384615384615
    }
  },
  "enriched_accuracy": {
    "baseline_one_prediction": {
      "correct": 14,
      "total": 21,
      "accuracy_percent": 66.66666666666666
    },
    "baseline_two_prediction": {
      "correct": 12,
      "total": 21,
      "accuracy_percent": 57.14285714285714
    }
  },
  "paired_13_enriched": {
    "baseline_one_prediction": {
      "correct": 8,
      "total": 13,
      "accuracy_percent": 61.53846153846154
    },
    "baseline_two_prediction": {
      "correct": 8,
      "total": 13,
      "accuracy_percent": 61.53846153846154
    }
  },
  "pose_results": "provisional; quality audit failed; not validated",
  "closure_date": "2026-11-28"
}

EXIT CODE: 0

=== README block 4 ===
python -m pip install -r requirements-report.txt
python -m tools.install_tectonic  # supplied installer supports macOS only
python -m tools.build_report

Collecting pymupdf (from -r requirements-report.txt (line 2))
  Using cached pymupdf-2.2-cp311-abi3-macosx_11_0_arm64.whl.metadata (26 kB)
Requirement already satisfied: requests in ./.venv/lib/python3.14/site-packages (from -r requirements-report.txt (line 3)) (2.34.2)
Collecting networkx (from pymupdf->-r requirements-report.txt (line 2))
  Using cached networkx-3.7-py3-none-any.whl.metadata (6.7 kB)
Requirement already satisfied: numpy in ./.venv/lib/python3.14/site-packages (from pymupdf->-r requirements-report.txt (line 2)) (2.5.5)
Collecting onnxruntime (from pymupdf->-r requirements-report.txt (line 2))
  Using cached onnxruntime-1.32.0-cp314-cp314-macosx_14_0_arm64.whl.metadata (5.8 kB)
Collecting pyyaml (from pymupdf->-r requirements-report.txt (line 2))
  Using cached pyyaml-6.0.4-cp314-cp314-macosx_11_0_arm64.whl.metadata (2.3 kB)
Collecting pymupdf-layout==2.2 (from pymupdf->-r requirements-report.txt (line 2))
  Using cached pymupdf_layout-2.2-py3-none-any.whl.metadata (657 bytes)
Collecting psutil (from pymupdf->-r requirements-report.txt (line 2))
  Using cached psutil-7.2.2-cp36-abi3-macosx_11_0_arm64.whl.metadata (22 kB)
Requirement already satisfied: tabulate in ./.venv/lib/python3.14/site-packages (from pymupdf->-r requirements-report.txt (line 2)) (0.10.0)
Collecting pymupdf4llm==2.2 (from pymupdf->-r requirements-report.txt (line 2))
  Using cached pymupdf4llm-2.2-py3-none-any.whl.metadata (648 bytes)
Requirement already satisfied: charset_normalizer<4,>=2 in ./.venv/lib/python3.14/site-packages (from requests->-r requirements-report.txt (line 3)) (3.5.3)
Requirement already satisfied: idna<4,>=2.5 in ./.venv/lib/python3.14/site-packages (from requests->-r requirements-report.txt (line 3)) (3.20)
Requirement already satisfied: urllib3<3,>=1.26 in ./.venv/lib/python3.14/site-packages (from requests->-r requirements-report.txt (line 3)) (2.8.0)
Requirement already satisfied: certifi>=2023.5.7 in ./.venv/lib/python3.14/site-packages (from requests->-r requirements-report.txt (line 3)) (2026.11.20)
Collecting flatbuffers (from onnxruntime->pymupdf->-r requirements-report.txt (line 2))
  Using cached flatbuffers-25.12.19-py2.py3-none-any.whl.metadata (1.0 kB)
Requirement already satisfied: packaging in ./.venv/lib/python3.14/site-packages (from onnxruntime->pymupdf->-r requirements-report.txt (line 2)) (26.4)
Collecting protobuf>=4.25.8 (from onnxruntime->pymupdf->-r requirements-report.txt (line 2))
  Using cached protobuf-7.36.2-cp310-abi3-macosx_10_9_universal2.whl.metadata (595 bytes)
Using cached pymupdf-2.2-cp311-abi3-macosx_11_0_arm64.whl (67.2 MB)
Using cached pymupdf_layout-2.2-py3-none-any.whl (1.0 kB)
Using cached pymupdf4llm-2.2-py3-none-any.whl (1.0 kB)
Using cached networkx-3.7-py3-none-any.whl (2.1 MB)
Using cached onnxruntime-1.32.0-cp314-cp314-macosx_14_0_arm64.whl (22.5 MB)
Using cached protobuf-7.36.2-cp310-abi3-macosx_10_9_universal2.whl (456 kB)
Using cached flatbuffers-25.12.19-py2.py3-none-any.whl (26 kB)
Using cached psutil-7.2.2-cp36-abi3-macosx_11_0_arm64.whl (129 kB)
Using cached pyyaml-6.0.4-cp314-cp314-macosx_11_0_arm64.whl (181 kB)
Installing collected packages: flatbuffers, pyyaml, psutil, protobuf, networkx, onnxruntime, pymupdf4llm, pymupdf-layout, pymupdf

Successfully installed flatbuffers-25.12.19 networkx-3.7 onnxruntime-1.32.0 protobuf-7.36.2 psutil-7.2.2 pymupdf-2.2 pymupdf-layout-2.2 pymupdf4llm-2.2 pyyaml-6.0.4

[notice] A new release of pip is available: 26.2.1 -> 26.3
[notice] To update, run: pip install --upgrade pip
Installed official Tectonic release tectonic@0.17.0 in /private/tmp/penalty-cleanup-fresh-njxre2if/repository/.tools
note: generating format "latex"
note: downloading tectonic-format-latex.tex
note: downloading xelatex.ini
note: downloading latex.ltx
note: downloading texsys.cfg
note: downloading expl3.ltx
note: downloading expl3-code.tex
note: downloading cmr10.tfm
note: downloading UnicodeData.txt
note: downloading CaseFolding.txt
note: downloading SpecialCasing.txt
note: downloading fonttext.cfg
note: downloading fonttext.ltx
note: downloading omlenc.def
note: downloading omsenc.def
note: downloading ot1enc.def
note: downloading t1enc.def
note: downloading ts1enc.def
note: downloading tuenc.def
note: downloading tulmr.fd
note: downloading tulmss.fd
note: downloading tulmtt.fd
note: downloading ts1lmr.fd
note: downloading t1cmr.fd
note: downloading ot1cmr.fd
note: downloading ot1cmss.fd
note: downloading ot1cmtt.fd
note: downloading fontmath.cfg
note: downloading fontmath.ltx
note: downloading omlcmm.fd
note: downloading omscmsy.fd
note: downloading omxcmex.fd
note: downloading ucmr.fd
note: downloading preload.cfg
note: downloading preload.ltx
note: downloading cmex10.tfm
note: downloading line10.tfm
note: downloading linew10.tfm
note: downloading lcircle10.tfm
note: downloading lcirclew10.tfm
note: downloading cmr5.tfm
note: downloading cmr7.tfm
note: downloading cmmi5.tfm
note: downloading cmmi7.tfm
note: downloading cmmi10.tfm
note: downloading cmsy5.tfm
note: downloading cmsy7.tfm
note: downloading cmsy10.tfm
note: downloading atveryend.sty
note: downloading atveryend-ltx.sty
note: downloading atbegshi.sty
note: downloading atbegshi-ltx.sty
note: downloading load-unicode-data.tex
note: downloading hyphen.cfg
note: downloading xebabel.def
note: downloading language.dat
note: downloading hyphen.tex
note: downloading dumyhyph.tex
note: downloading zerohyph.tex
note: downloading dehypht-x-2022-03-16.tex
note: downloading dehypht-x-2022-03-16.pat
note: downloading dehyphn-x-2022-03-16.tex
note: downloading dehyphn-x-2022-03-16.pat
note: downloading loadhyph-af.tex
note: downloading hyph-af.tex
note: downloading hyph-quote-af.tex
note: downloading loadhyph-grc.tex
note: downloading hyph-grc.tex
note: downloading ibyhyph.tex
note: downloading loadhyph-hy.tex
note: downloading hyph-hy.tex
note: downloading loadhyph-eu.tex
note: downloading hyph-eu.tex
note: downloading loadhyph-be.tex
note: downloading hyph-be.tex
note: downloading hyph-quote-be.tex
note: downloading loadhyph-bg.tex
note: downloading hyph-bg.tex
note: downloading loadhyph-ca.tex
note: downloading hyph-ca.tex
note: downloading loadhyph-zh-latn-pinyin.tex
note: downloading hyph-zh-latn-pinyin.tex
note: downloading loadhyph-cu.tex
note: downloading hyph-cu.tex
note: downloading loadhyph-cop.tex
note: downloading hyph-cop.tex
note: downloading loadhyph-hr.tex
note: downloading hyph-hr.tex
note: downloading loadhyph-cs.tex
note: downloading hyph-cs.tex
note: downloading loadhyph-da.tex
note: downloading hyph-da.tex
note: downloading loadhyph-nl.tex
note: downloading hyph-nl.tex
note: downloading loadhyph-en-gb.tex
note: downloading hyph-en-gb.tex
note: downloading loadhyph-en-us.tex
note: downloading hyph-en-us.tex
note: downloading loadhyph-eo.tex
note: downloading hyph-eo.tex
note: downloading loadhyph-et.tex
note: downloading hyph-et.tex
note: downloading loadhyph-mul-ethi.tex
note: downloading hyph-mul-ethi.tex
note: downloading loadhyph-fi.tex
note: downloading hyph-fi.tex
note: downloading loadhyph-fi-x-school.tex
note: downloading hyph-fi-x-school.tex
note: downloading loadhyph-fr.tex
note: downloading hyph-fr.tex
note: downloading hyph-quote-fr.tex
note: downloading loadhyph-fur.tex
note: downloading hyph-fur.tex
note: downloading hyph-quote-fur.tex
note: downloading loadhyph-gl.tex
note: downloading hyph-gl.tex
note: downloading loadhyph-ka.tex
note: downloading hyph-ka.tex
note: downloading loadhyph-de-1901.tex
note: downloading hyph-de-1901.tex
note: downloading loadhyph-de-1996.tex
note: downloading hyph-de-1996.tex
note: downloading loadhyph-de-ch-1901.tex
note: downloading hyph-de-ch-1901.tex
note: downloading loadhyph-el-polyton.tex
note: downloading hyph-el-polyton.tex
note: downloading loadhyph-el-monoton.tex
note: downloading hyph-el-monoton.tex
note: downloading loadhyph-hu.tex
note: downloading hyph-hu.tex
note: downloading loadhyph-is.tex
note: downloading hyph-is.tex
note: downloading loadhyph-as.tex
note: downloading hyph-as.tex
note: downloading loadhyph-bn.tex
note: downloading hyph-bn.tex
note: downloading loadhyph-gu.tex
note: downloading hyph-gu.tex
note: downloading loadhyph-hi.tex
note: downloading hyph-hi.tex
note: downloading loadhyph-kn.tex
note: downloading hyph-kn.tex
note: downloading loadhyph-ml.tex
note: downloading hyph-ml.tex
note: downloading loadhyph-mr.tex
note: downloading hyph-mr.tex
note: downloading loadhyph-or.tex
note: downloading hyph-or.tex
note: downloading loadhyph-pi.tex
note: downloading hyph-pi.tex
note: downloading loadhyph-pa.tex
note: downloading hyph-pa.tex
note: downloading loadhyph-ta.tex
note: downloading hyph-ta.tex
note: downloading loadhyph-te.tex
note: downloading hyph-te.tex
note: downloading loadhyph-id.tex
note: downloading hyph-id.tex
note: downloading loadhyph-ia.tex
note: downloading hyph-ia.tex
note: downloading loadhyph-ga.tex
note: downloading hyph-ga.tex
note: downloading loadhyph-it.tex
note: downloading hyph-it.tex
note: downloading hyph-quote-it.tex
note: downloading loadhyph-kmr.tex
note: downloading hyph-kmr.tex
note: downloading loadhyph-la-x-classic.tex
note: downloading hyph-la-x-classic.tex
note: downloading loadhyph-la.tex
note: downloading hyph-la.tex
note: downloading loadhyph-la-x-liturgic.tex
note: downloading hyph-la-x-liturgic.tex
note: downloading loadhyph-lv.tex
note: downloading hyph-lv.tex
note: downloading loadhyph-lt.tex
note: downloading hyph-lt.tex
note: downloading loadhyph-mk.tex
note: downloading hyph-mk.tex
note: downloading loadhyph-mn-cyrl.tex
note: downloading hyph-mn-cyrl.tex
note: downloading loadhyph-mn-cyrl-x-lmc.tex
note: downloading hyph-mn-cyrl-x-lmc.tex
note: downloading loadhyph-nb.tex
note: downloading hyph-nb.tex
note: downloading hyph-no.tex
note: downloading loadhyph-nn.tex
note: downloading hyph-nn.tex
note: downloading loadhyph-oc.tex
note: downloading hyph-oc.tex
note: downloading hyph-quote-oc.tex
note: downloading loadhyph-pms.tex
note: downloading hyph-pms.tex
note: downloading hyph-quote-pms.tex
note: downloading loadhyph-pl.tex
note: downloading hyph-pl.tex
note: downloading loadhyph-pt.tex
note: downloading hyph-pt.tex
note: downloading loadhyph-ro.tex
note: downloading hyph-ro.tex
note: downloading loadhyph-rm.tex
note: downloading hyph-rm.tex
note: downloading hyph-quote-rm.tex
note: downloading loadhyph-ru.tex
note: downloading hyph-ru.tex
note: downloading loadhyph-sa.tex
note: downloading hyph-sa.tex
note: downloading loadhyph-sr-latn.tex
note: downloading hyph-sh-latn.tex
note: downloading hyph-sh-cyrl.tex
note: downloading loadhyph-sr-cyrl.tex
note: downloading loadhyph-sk.tex
note: downloading hyph-sk.tex
note: downloading loadhyph-sl.tex
note: downloading hyph-sl.tex
note: downloading loadhyph-es.tex
note: downloading hyph-es.tex
note: downloading loadhyph-sv.tex
note: downloading hyph-sv.tex
note: downloading loadhyph-th.tex
note: downloading hyph-th.tex
note: downloading loadhyph-tr.tex
note: downloading hyph-tr.tex
note: downloading loadhyph-tk.tex
note: downloading hyph-tk.tex
note: downloading loadhyph-uk.tex
note: downloading hyph-uk.tex
note: downloading hyph-quote-uk.tex
note: downloading loadhyph-hsb.tex
note: downloading hyph-hsb.tex
note: downloading loadhyph-cy.tex
note: downloading hyph-cy.tex
note: downloading latex2e-first-aid-for-external-files.ltx
note: Running TeX ...
note: downloading article.cls
note: downloading size11.clo
note: downloading lmroman10-regular.otf
note: downloading tex-text.tec
note: downloading fontenc.sty
note: downloading t1lmr.fd
note: downloading ec-lmr10.tfm
note: downloading inputenc.sty
note: downloading babel.sty
note: downloading txtbabel.def
note: downloading english.ldf
note: downloading lmodern.sty
note: downloading geometry.sty
note: downloading keyval.sty
note: downloading ifvtex.sty
note: downloading iftex.sty
note: downloading amsmath.sty
note: downloading amsopn.sty
note: downloading amstext.sty
note: downloading amsgen.sty
note: downloading amsbsy.sty
note: downloading amssymb.sty
note: downloading amsfonts.sty
note: downloading booktabs.sty
note: downloading tabularx.sty
note: downloading array.sty
note: downloading graphicx.sty
note: downloading graphics.sty
note: downloading trig.sty
note: downloading graphics.cfg
note: downloading xetex.def
note: downloading hyperref.sty
note: downloading ltxcmds.sty
note: downloading pdftexcmds.sty
note: downloading infwarerr.sty
note: downloading kvsetkeys.sty
note: downloading kvdefinekeys.sty
note: downloading pdfescape.sty
note: downloading hycolor.sty
note: downloading letltxmacro.sty
note: downloading auxhook.sty
note: downloading kvoptions.sty
note: downloading pd1enc.def
note: downloading intcalc.sty
note: downloading etexcmds.sty
note: downloading puenc.def
note: downloading url.sty
note: downloading pzdr.tfm
note: downloading bitset.sty
note: downloading bigintcalc.sty
note: downloading hxetex.def
note: downloading stringenc.sty
note: downloading rerunfilecheck.sty
note: downloading uniquecounter.sty
note: downloading l3backend-xetex.def
note: downloading ts1cmr.fd
note: downloading nameref.sty
note: downloading refcount.sty
note: downloading gettitlestring.sty
note: downloading ec-lmr17.tfm
note: downloading ec-lmr12.tfm
note: downloading ot1lmr.fd
note: downloading rm-lmr12.tfm
note: downloading rm-lmr8.tfm
note: downloading rm-lmr6.tfm
note: downloading omllmm.fd
note: downloading lmmi12.tfm
note: downloading lmmi8.tfm
note: downloading lmmi6.tfm
note: downloading omslmsy.fd
note: downloading lmsy10.tfm
note: downloading lmsy8.tfm
note: downloading lmsy6.tfm
note: downloading omxlmex.fd
note: downloading lmex10.tfm
note: downloading umsa.fd
note: downloading msam10.tfm
note: downloading msam7.tfm
note: downloading umsb.fd
note: downloading msbm10.tfm
note: downloading msbm7.tfm
note: downloading ec-lmbx12.tfm
note: downloading rm-lmr10.tfm
note: downloading rm-lmr7.tfm
note: downloading rm-lmr5.tfm
note: downloading lmmi10.tfm
note: downloading lmmi7.tfm
note: downloading lmmi5.tfm
note: downloading lmsy7.tfm
note: downloading lmsy5.tfm
note: downloading msam5.tfm
note: downloading msbm5.tfm
note: downloading ec-lmbx10.tfm
note: downloading ts1-lmr10.tfm
note: downloading t1lmtt.fd
note: downloading ec-lmtt10.tfm
warning: final_report.tex:191: Underfull \hbox (badness 1383) in paragraph at lines 190--191
note: Rerunning TeX because "final_report.aux" changed ...
warning: final_report.tex:191: Underfull \hbox (badness 1383) in paragraph at lines 190--191
warning: warnings were issued by the TeX engine; use --print and/or --keep-logs for details.
note: Running xdvipdfmx ...
note: downloading pdftex.map
note: downloading kanjix.map
note: downloading ckx.map
note: downloading texglyphlist.txt
note: downloading pdfglyphlist.txt
note: downloading glyphlist.txt
note: downloading lm-ec.enc
note: downloading lmr17.pfb
note: downloading lmr12.pfb
note: downloading lmbx12.pfb
note: downloading lmr10.pfb
note: downloading lmbx10.pfb
note: downloading lm-ts1.enc
note: downloading lm-rm.enc
note: downloading lm-mathit.enc
note: downloading lmmi10.pfb
note: downloading lmr8.pfb
note: downloading lm-mathsy.enc
note: downloading lmsy10.pfb
note: downloading lmtt10.pfb
note: Writing `/private/tmp/penalty-cleanup-fresh-njxre2if/repository/reports/final_report.pdf` (173.12109375 KiB)
note: Writing `/private/tmp/penalty-cleanup-fresh-njxre2if/repository/reports/final_report.log` (16.8203125 KiB)
note: Skipped writing 2 intermediate files (use --keep-intermediates to keep them)
LaTeX PDF compiled and rendered: 7 pages
BLOCK_RESULT {"block": 4, "exit_code": 0, "elapsed_seconds": 103.14}

=== File integrity ===
All 19 original v1 CSV SHA-256 hashes match the pre-run repository baseline.
PASS reports/v2/competition_seasons.csv
PASS reports/v2/curve.csv
PASS reports/v2/curve_Out_fourth_class.csv
PASS reports/v2/curve_narrow.csv
PASS reports/v2/curve_non_shootout.csv
PASS reports/v2/curve_shootout.csv
PASS reports/v2/curve_wide.csv
PASS reports/v2/curve_without_Messi_Mbappe.csv
PASS reports/v2/permutation_tests.json
PASS reports/v2/power.csv
PASS reports/v2/robustness.csv
PASS reports/v2/summary.json

=== README relative links/images ===
PASS docs/protocol_v2.md
PASS reports/v2/log_loss_curve.png
PASS reports/v2/curve.csv
PASS reports/v2/robustness.csv
PASS reports/v2/REPORT.md
PASS docs/protocol_v2.md
PASS reports/v2/curve.csv
PASS reports/final_report.pdf
PASS reports/cleanup_audit.md
PASS reports/v2/attribution.json
PASS OBJECTIVE.md
PASS reports/final_report.pdf
PASS reports/final_report.tex
PASS reports/final_report.md
PASS reports/final_results.csv
PASS reports/experiment_status.csv
PASS reports/historical_summary.json
PASS reports/v2/verification.txt

=== Protocol ancestry ===
fd2a8b4 reachable from candidate base: False
69d1c1a reachable from candidate base: False
0559205 reachable from candidate base: False
5e4148481b926ecca551894ccf43513267857abc reachable from candidate base: True
a87d858853d9372a0bb768a380a794b48e167acb reachable from candidate base: True
b2e2e0a4395c0fe1389efbeca3e7f39a872a2473 reachable from candidate base: True

Finished: 2026-11-30 11:43:40 CET

=== Additional final checks ===
PASS: all 2684 source-manifest records originate from official pinned downloads; no inherited source cache.
PASS: all 19 original CSVs byte-identical in the working branch and fresh candidate, compared with the independent pre-cleanup baseline.
PASS: every v2 numerical CSV and diagnostic/sample/source-analysis field matches the committed baseline; environment metadata is reported separately by pip output.
PASS: byte-identical reproduced figure reports/v2/log_loss_curve.png
PASS: byte-identical reproduced figure reports/v2/robustness.png
Verified final input SHA-256 README.md: 405dba8db98444d037b6ec98ee176efce0f73f0a99a0a0212fa406afc30db9ba
Verified final input SHA-256 reports/final_report.md: fb5ed8d287aed24cf83d2a8acf176920cb8402ea0f214df4ad928e6c707970d9
Verified final input SHA-256 reports/final_report.tex: 037455bac3d2939c7d89d40a3207322bf9a3825c4313c54c97ef0fd0ce580e3b
Verified final input SHA-256 src/v2/run.py: 513023e12b85dc81ea8002b71fecb69d4c56bd25c5e6a18855fb1fe2b3b34cf3
Verified final input SHA-256 src/v2/models.py: fc4ee8d46c972f94bbb1bbefe0bef9bed8b89e686232b7467f4db3585d9b4e29
Verified final input SHA-256 tools/build_report.py: 6dbba61b817e5cd0702d6819badc516f7375d0823c2eada506b8e4fff921666d
PASS: one pinned agreement URL and one pinned StatsBomb logo in README; downloaded logo matches reports/v2/attribution.json.
PASS: protocol lists Pre-result licence clarification and User-requested amendment before model evaluation.
EXPECTED ANCESTRY FAILURES: literal fd2a8b4, 69d1c1a, 0559205 were replaced by the earlier approved message rewrite. Their corresponding reachable commits are 5e41484, a87d858, b2e2e0a. No history is rewritten by cleanup.
OPEN: separate permission/registration for v1 source redistribution has not been verified; no publication option selected; original CSVs retained unchanged.
PASS: final PDF rebuilt at reports/final_report.pdf; all seven pages visually checked. Fresh-clone PDF text and rendered page PNGs are identical to the reviewed final PDF. Eq. 1 and literal double-hyphen flags render correctly.
