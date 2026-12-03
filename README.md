# Can a player’s past penalties help predict where they’ll shoot next?

I compare two forecasts of penalty direction. One uses all players’ past kicks, and the other also uses the individual player’s own history. The weight given to that history is chosen using only kicks available before each prediction. The [protocol](docs/protocol_v2.md), including its amendments, was committed before any v2 model was scored. Source collection had already begun when the weighting rule was amended.

**The data cannot resolve a difference.** Across **485 evaluated penalties from 169 players** with at least one earlier eligible penalty, log-loss was **0.9673 for the population forecast and 0.9688 for the adaptive forecast** (lower is better). The adaptive-minus-population difference was **+0.0016**, with a player-clustered 95% interval of **[-0.0057, +0.0103]**, which includes zero.

![Pre-specified log-loss versus k](reports/v2/log_loss_curve.png)

*The horizontal axis shows tested values of k, which controls how much weight the forecast gives the population history. The left panel includes k=0 and the right panel enlarges the positive values. The dashed line marks the population forecast and the dotted line marks the adaptive forecast. The lowest observed grid score was at k=64, a descriptive result from the evaluated sample.* [Grid results](reports/v2/curve.csv)

## Reproduce v2

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt -r src/v2/requirements.txt
python -m src.v2.data   # one-time download of pinned source data
python -m src.v2.run    # reproduce tables, figures and report offline
```

The v2 source data stay in local, Git-ignored folders. The commands reproduce the historical-data analysis.

## Limitations

- Horizontal Out attempts and attempts with missing required fields are excluded. Evaluation covers only players with at least one earlier eligible penalty.
- The source covers selected men’s competitions and seasons.
- The player bootstrap holds forecasts fixed, so the interval may understate uncertainty.
- With a wider centre zone (38.60 to 41.40), the difference was +0.0058 with an interval of [+0.0005, +0.0118], favouring the population forecast. Both estimates favour the population forecast, and only the wider-zone interval excludes zero. [Robustness results](reports/v2/robustness.csv)
- Log-loss uses probabilities clipped below 1e-6 and then renormalised.
- Earlier pose-feature results are archived and remain unvalidated after the pose-quality audit.

[Full v2 report](reports/v2/REPORT.md) · [Protocol](docs/protocol_v2.md) · [Final PDF](reports/final_report.pdf)

## Why a second analysis

In the v1 pilot, the population forecast led in two comparisons and tied in the third. The largest pilot comparison used 21 attempts from 12 players. V2 expanded the sample to 485 penalties from 169 players and specified how to choose the weight given to each player’s history before scoring the models.

## Archived v1 pilot

| Shared evaluation sample | Population baseline | Individual baseline |
| --- | --- | --- |
| Tournament only, 13 attempts | 7/13 | 6/13 |
| Enriched history, same 13 attempts | 8/13 | 8/13 |
| Enriched history, 21 attempts | 14/21 | 12/21 |

On the 21 attempts, only the population rule was correct on 6, only the individual rule on 4, both on 8, and neither on 3. Messi contributed 7 attempts. Under the wider centre zone, both rules scored 11/21. These pilot scores are descriptive. [V1 results](reports/final_results.csv)

## Repository structure

| Path | Contents |
| --- | --- |
| `run_pilot.py`, `src/`, `experiments/` | V1 pilot, historical forecasts and exploratory body cues |
| `src/v2/` | V2 source downloader, forecasts, inference and tests |
| `docs/protocol_v2.md` | V2 design and amendments |
| `reports/` | Reports, aggregate tables and figures |
| `data/` | Archived v1 tables |

## Data and licence

Historical events come from [StatsBomb Open Data](https://github.com/statsbomb/open-data) at revision `4b73468fc5b0f1950f9f66fada70ad3a4f9327cb`. Its [user agreement](https://github.com/statsbomb/open-data/blob/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/LICENSE.pdf) permits public analyses and restricts redistribution of source data. The archived v1 event-level CSVs have unresolved redistribution status. [Data audit](reports/cleanup_audit.md)

<img src="https://raw.githubusercontent.com/statsbomb/open-data/4b73468fc5b0f1950f9f66fada70ad3a4f9327cb/img/SB%20-%20Icon%20Lockup%20-%20Colour%20positive.png" alt="StatsBomb data attribution" width="180">

## Credits

The author formulated the research questions, wrote the original v1 code and performed the manual annotations. ChatGPT and Codex assisted with v2 implementation, tests, verification, automation and editing. The archived v1 pose exploration used Li and Pifer’s [EPL Penalty Kick Data Recorded by a Computer Vision Model](https://doi.org/10.17632/brx9bsxnpx.1).
