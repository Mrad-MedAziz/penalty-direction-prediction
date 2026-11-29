"""Raw shrinkage probabilities and the pre-registered numerical scoring rule."""
import numpy as np
from .config import GRID, EPSILON


def population(counts):
    counts = np.asarray(counts, dtype=float)
    return (counts + .5) / (counts.sum() + .5 * len(counts))


def shrinkage(counts, pooled, k):
    counts = np.asarray(counts, dtype=float)
    pooled = np.asarray(pooled, dtype=float)
    if k < 0:
        raise ValueError('k must be nonnegative')
    if np.isinf(k) or counts.sum() == 0:
        return pooled.copy()
    return (counts + k * pooled) / (counts.sum() + k)


def grid_probabilities(counts, pooled):
    counts = np.asarray(counts, dtype=float)
    if counts.sum() == 0:
        return np.tile(pooled, (len(GRID), 1))
    finite = (counts[None, :] + GRID[:-1, None] * pooled) / (counts.sum() + GRID[:-1, None])
    return np.vstack([finite, pooled])


def scoring_probabilities(raw):
    clipped = np.maximum(np.asarray(raw, dtype=float), EPSILON)
    return clipped / clipped.sum(axis=-1, keepdims=True)


def losses(raw, target):
    raw = np.asarray(raw)
    scored = scoring_probabilities(raw)
    log_loss = -np.log(scored[..., target])
    onehot = np.eye(raw.shape[-1])[target]
    brier = ((raw-onehot)**2).sum(axis=-1)
    accuracy = (raw.argmax(axis=-1) == target).astype(float)
    return log_loss, brier, accuracy
