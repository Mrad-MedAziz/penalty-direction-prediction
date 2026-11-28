import pytest
from experiments.experiment_body_cues import body_features


def example_row():
    row={'r_or_l':'R'}
    coordinates={5:(-1,0),6:(3,0),11:(-1,10),12:(1,10),
                 13:(-2,20),14:(2,20),15:(-3,30),16:(3,30)}
    for j,(x,y) in coordinates.items():
        row[f'kp_{j}_x']=x;row[f'kp_{j}_y']=y
    return row


def test_features_are_translation_and_uniform_scale_invariant():
    row=example_row();original=body_features(row)
    moved=dict(row)
    for key,value in row.items():
        if key.endswith('_x'):moved[key]=value*3+100
        if key.endswith('_y'):moved[key]=value*3+200
    measured=body_features(moved)
    for key,value in original.items():assert measured[key]==pytest.approx(value)


def test_support_side_comes_from_kicking_foot():
    row=example_row();right_kicker=body_features(row)
    row['r_or_l']='L';left_kicker=body_features(row)
    assert right_kicker['support_ankle_x_norm']<0
    assert left_kicker['support_ankle_x_norm']>0


def test_missing_ankle_excludes_all_feature_groups_together():
    row=example_row();row['kp_16_x']=float('nan')
    assert body_features(row) is None


def test_unidentified_kicking_foot_is_excluded():
    row=example_row();row['r_or_l']='unknown'
    assert body_features(row) is None
