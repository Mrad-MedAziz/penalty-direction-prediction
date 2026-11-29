"""Synthetic fixtures verify the pre-registered estimator, not football results."""
import numpy as np
import pytest
from .models import population, shrinkage, scoring_probabilities, losses
from .sequential import choose_k
from .config import GRID


def test_raw_individual_limit_retains_zero_probability():
    assert np.allclose(shrinkage([3,1,0],[.4,.3,.3],0),[.75,.25,0])


def test_infinite_shrinkage_is_population_exactly():
    p=np.array([.6,.1,.3]);assert np.array_equal(shrinkage([1,7,2],p,np.inf),p)


@pytest.mark.parametrize('k',[0,.5,4,64,np.inf])
def test_probabilities_form_simplex_and_empty_player_falls_back(k):
    p=population([7,0,1])
    assert np.allclose(shrinkage([0,0,0],p,k),p)
    q=shrinkage([3,1,0],p,k)
    assert (q>=0).all() and q.sum()==pytest.approx(1)


def test_population_smoothing_covers_unseen_classes():
    p=population([20,0,0]);assert (p>0).all() and p.sum()==pytest.approx(1)


def test_log_scoring_clips_but_does_not_change_raw_brier():
    p=np.array([[1.,0,0]])
    log,brier,accuracy=losses(p,1)
    assert np.isfinite(log).all() and brier[0]==2 and accuracy[0]==0
    assert scoring_probabilities(p).sum()==pytest.approx(1)


def test_negative_k_rejected():
    with pytest.raises(ValueError):shrinkage([1,0,0],[.4,.3,.3],-1)


def test_default_four_until_twenty_available_prior_evaluations():
    loss=np.arange(len(GRID),dtype=float)
    assert GRID[choose_k(loss,19)]==4
    assert GRID[choose_k(loss,20)]==0


def test_loss_ties_prefer_four_then_closest_then_smaller():
    assert GRID[choose_k(np.zeros(len(GRID)),20)]==4
    loss=np.ones(len(GRID));loss[0]=loss[5]=0
    assert GRID[choose_k(loss,20)]==0  # 0 and 8 equally distant from 4.
