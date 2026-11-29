from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'reports/v2'
REVISION = '4b73468fc5b0f1950f9f66fada70ad3a4f9327cb'
START, END = '2000-01-01', '2026-11-28'
GRID = np.array([0., .5, 1., 2., 4., 8., 16., 32., 64., np.inf])
NAMES = ['k=0', 'k=0.5', 'k=1', 'k=2', 'k=4', 'k=8', 'k=16', 'k=32', 'k=64', 'population']
EPSILON = 1e-6
SEED = 20261129
BOOTSTRAPS, PERMUTATIONS, POWER_DRAWS = 2000, 999, 2000
LABELS = ['Left', 'Center', 'Right', 'Out']

DEFAULT_K, BURN_IN = 4., 20
