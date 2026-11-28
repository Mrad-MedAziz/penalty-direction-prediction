# Expanded historical coverage experiment

Protocol recorded before downloading or inspecting expanded accuracy results.

- Keep all original pilot outputs unchanged.
- Fixed historical window: 1 January 2018 through 19 November 2022 inclusive.
- Target predictions: the existing World Cup 2022 penalty sample, unchanged.
- Search all available male StatsBomb open-data competition-seasons for matches
  in that window. Check lineups for at least one World Cup sample taker by player
  ID; download events for those matches. Retain all penalties in those matches,
  not just penalties by the target takers. This is a target-player coverage search,
  not a representative sample of world football.
- Historical player ID links are assumed consistent within StatsBomb. Missing
  source coverage does not mean a player never took penalties.
- Pin the source repository commit and retain a match coverage manifest, errors,
  compressed source events, and a per-player coverage table.
- Keep geometry, class boundaries, eligible directions, both predictors, tie rules,
  and previous-days/current-match availability rules unchanged from the pilot.
- Rebuild histories from the fixed historical sample plus World Cup 2022. Evaluate
  only World Cup penalties; never score predictions on the added historical data.
- Primary comparison: both predictors on World Cup rows newly/previously eligible
  with personal history. Also report results on the original 13 paired pilot rows
  to separate history enrichment from changes in which observations are evaluated.
- Report exact correct/total counts and coverage; no significance or causal claims.
- This is an exploratory extension motivated by the pilot's sparse history, not
  an independent confirmation study. Do not tune the window or model to accuracy.
