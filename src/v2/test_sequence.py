"""Synthetic chronology tests detect current-label and same-day leakage."""
import numpy as np
import pandas as pd
from .config import GRID
from .sequential import prepare,run_sequence,POPULATION


def source(rows):
    return pd.DataFrame([{'id':f'synthetic-{i}','player_id':p,'match_id':m,'index':j,
                          'match_date':d,'kick_off':time,'period':1,'valid_fields':True,
                          'y_goal':{'Left':37.,'Center':40.,'Right':43.}[label]}
                         for i,(p,m,j,d,time,label) in enumerate(rows)])


def test_current_attempt_does_not_enter_its_forecast():
    rows=[(1,1,1,'2020-01-01','10:00','Left'),(1,2,1,'2020-01-02','10:00','Right')]
    a=run_sequence(prepare(source(rows)))
    rows[1]=(*rows[1][:-1],'Center')
    b=run_sequence(prepare(source(rows)))
    assert np.array_equal(a['raw'],b['raw'])
    assert a['prior'].tolist()==[0,1]


def test_same_day_other_match_excluded_from_history_and_burn_in():
    prior=[(1,1,j,'2020-01-01','10:00','Left') for j in range(20)]
    target=(1,3,1,'2020-01-02','11:00','Center')
    a=run_sequence(prepare(source(prior+[target])))
    intervening=(1,2,1,'2020-01-02','09:00','Right')
    b=run_sequence(prepare(source(prior+[intervening,target])))
    assert np.allclose(a['raw'][-1],b['raw'][-1])
    assert b['prior'][-1]==20
    assert b['available_validation'][-1]==19
    assert GRID[b['chosen'][-1]]==4
    assert b['previous'][-1]==19


def test_same_match_prefix_is_available_before_day_ends():
    rows=[(1,1,j,'2020-01-01','10:00','Left') for j in range(20)]
    rows.extend([(1,2,1,'2020-01-02','09:00','Right'),(1,2,2,'2020-01-02','09:00','Center')])
    result=run_sequence(prepare(source(rows)))
    assert result['prior'][-1]==21 and result['available_validation'][-1]==20
    assert result['previous'][-1]==20


def test_future_day_cannot_change_past_forecasts():
    rows=[(1,1,1,'2020-01-01','10:00','Left'),(1,2,1,'2020-01-02','10:00','Right')]
    a=run_sequence(prepare(source(rows)))
    rows.append((2,3,1,'2020-01-03','10:00','Center'))
    b=run_sequence(prepare(source(rows)))
    assert np.array_equal(a['raw'],b['raw'][:2])
