import math
import pytest
from experiments.experiment_torso_lean import lean_angle, predict_opposite, loo_majority


def torso_row(shift):
    return {'kp_5_x':shift-1,'kp_5_y':0,'kp_6_x':shift+1,'kp_6_y':0,
            'kp_11_x':-1,'kp_11_y':10,'kp_12_x':1,'kp_12_y':10}


@pytest.mark.parametrize('shift,angle,prediction',[(10,45,'L'),(-10,-45,'R'),(0,0,None)])
def test_signed_lean_and_fixed_rule(shift,angle,prediction):
    actual=lean_angle(torso_row(shift))
    assert actual==pytest.approx(angle)
    assert predict_opposite(actual)==prediction


def test_invalid_torso_is_not_scored():
    row=torso_row(10);row['kp_5_x']=float('nan')
    assert lean_angle(row) is None
    row=torso_row(10);row['kp_5_y']=row['kp_6_y']=20
    assert lean_angle(row) is None


def test_majority_excludes_the_held_out_label():
    assert loo_majority(['L','R'])==['R','L']
    assert loo_majority(['L','L','R'])==['L','L','L']
