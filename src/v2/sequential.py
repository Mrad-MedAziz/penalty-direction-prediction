"""Past-only histories and past-only k selection, including same-day exclusion."""
from collections import defaultdict
import numpy as np
import pandas as pd
from .config import GRID, NAMES, LABELS, DEFAULT_K, BURN_IN
from .models import population, grid_probabilities, losses

MODELS = NAMES + ['always_left', 'uniform', 'adaptive']
POPULATION, ADAPTIVE = len(GRID)-1, len(GRID)+2


def choose_k(cumulative_loss, available_evaluations):
    """Default k=4 for 20 available prior evaluations; ties towards four."""
    default = int(np.flatnonzero(GRID == DEFAULT_K)[0])
    if available_evaluations < BURN_IN:
        return default
    minimum = np.min(cumulative_loss)
    candidates = np.flatnonzero(np.asarray(cumulative_loss) <= minimum + 1e-12)
    return min(candidates, key=lambda i: (abs(GRID[i]-DEFAULT_K), GRID[i]))


def prepare(source, left=38.95, right=41.05, fourth=False, exclude_stars=False):
    from src.geometry import classify_direction
    frame = source.copy()
    frame['direction'] = frame.y_goal.map(lambda y: classify_direction(y, left, right))
    labels = LABELS if fourth else LABELS[:3]
    valid = frame.valid_fields.astype(str).str.lower().eq('true')
    frame = frame[valid & frame.direction.isin(labels)]
    if exclude_stars:
        frame = frame[~frame.player_id.isin([5503, 3009])]
    frame = frame.sort_values(['match_date','kick_off','match_id','index','id'],kind='stable').reset_index(drop=True)
    frame['target'] = frame.direction.map(dict(zip(labels, range(len(labels))))).astype(int)
    frame.attrs['classes'] = len(labels)
    frame['player_code'], _ = pd.factorize(frame.player_id, sort=True)
    frame['match_code'], _ = pd.factorize(frame.match_id, sort=True)
    return frame


def run_sequence(frame, targets=None, fixed_population=None):
    """Return fixed-grid/reference/adaptive forecasts without current-label leakage."""
    target = frame.target.to_numpy(dtype=int) if targets is None else np.asarray(targets, dtype=int)
    players = frame.player_code.to_numpy(dtype=int)
    matches = frame.match_code.to_numpy(dtype=int)
    days = frame.match_date.to_numpy()
    n, classes = len(frame), int(frame.target.max())+1 if len(frame) else 3
    # A scenario can lack an observed class, but the declared simplex retains it.
    classes = frame.attrs.get('classes', 4 if frame.direction.eq('Out').any() else 3)
    pcount = int(players.max())+1 if n else 0
    pool, daily_pool = np.zeros(classes), np.zeros(classes)
    player_past = np.zeros((pcount,classes)); player_daily = np.zeros_like(player_past)
    last_past = np.full(pcount,-1,dtype=int); last_daily = last_past.copy()
    validation, daily_validation = np.zeros(len(GRID)), np.zeros(len(GRID))
    validation_n = daily_validation_n = 0
    match_pool, match_player, match_validation, match_n, match_last = {}, {}, {}, {}, {}
    raw = np.empty((n,len(MODELS),classes)); logloss = np.empty((n,len(MODELS)))
    brier = np.empty_like(logloss); accuracy = np.empty_like(logloss)
    prior = np.zeros(n,dtype=int); available = np.zeros(n,dtype=int)
    chosen = np.full(n,-1,dtype=int); previous = np.full(n,-1,dtype=int)
    last_day = None
    left_reference = np.eye(classes)[0]; uniform = np.ones(classes)/classes
    for i in range(n):
        day, player, match = days[i], players[i], matches[i]
        if day != last_day:
            pool += daily_pool; daily_pool.fill(0)
            player_past += player_daily; player_daily.fill(0)
            mask = last_daily >= 0; last_past[mask] = last_daily[mask]; last_daily.fill(-1)
            validation += daily_validation; daily_validation.fill(0)
            validation_n += daily_validation_n; daily_validation_n = 0
            match_pool, match_player, match_validation, match_n, match_last = {}, {}, {}, {}, {}
            last_day = day
        if match not in match_pool:
            match_pool[match] = np.zeros(classes)
            match_validation[match] = np.zeros(len(GRID)); match_n[match] = 0
        key = (match,player)
        if key not in match_player:
            match_player[key] = np.zeros(classes)
        counts = player_past[player] + match_player[key]
        pooled = population(pool+match_pool[match]) if fixed_population is None else fixed_population[i]
        prior[i] = int(counts.sum())
        previous[i] = match_last.get(key, last_past[player])
        available[i] = validation_n+match_n[match]
        chosen[i] = choose_k(validation+match_validation[match], available[i])
        candidates = grid_probabilities(counts, pooled)
        raw[i] = np.vstack([candidates, left_reference, uniform, candidates[chosen[i]]])
        logloss[i], brier[i], accuracy[i] = losses(raw[i], target[i])
        # Only earlier eligible returning attempts can tune a later k.
        if prior[i] >= 1:
            daily_validation += logloss[i,:len(GRID)]; daily_validation_n += 1
            match_validation[match] += logloss[i,:len(GRID)]; match_n[match] += 1
        label = target[i]
        daily_pool[label] += 1; player_daily[player,label] += 1
        match_pool[match][label] += 1; match_player[key][label] += 1
        last_daily[player] = i; match_last[key] = i
    return {'raw':raw, 'log_loss':logloss, 'brier':brier, 'accuracy':accuracy,
            'prior':prior, 'available_validation':available, 'chosen':chosen,
            'previous':previous, 'evaluable':prior>=1, 'target':target}


def curve(result, mask=None):
    mask = result['evaluable'] if mask is None else np.asarray(mask) & result['evaluable']
    rows=[]
    for j,name in enumerate(MODELS):
        rows.append({'model':name, 'attempts':int(mask.sum()),
                     **{metric:float(result[metric][mask,j].mean()) if mask.any() else None for metric in ('log_loss','brier','accuracy')},
                     'zero_raw_realised_probability':int((result['raw'][mask,j][np.arange(mask.sum()),result['target'][mask]]==0).sum())})
    return pd.DataFrame(rows)
