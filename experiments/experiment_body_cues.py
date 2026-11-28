"""Fixed cue-group ablations with identical leave-one-kick-out evaluation."""
from pathlib import Path
import json
import warnings
from math import atan2,degrees,hypot,isfinite
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import LeaveOneOut
from sklearn.exceptions import ConvergenceWarning

from experiments.experiment_torso_lean import lean_angle, loo_majority

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/processed/body_cue_comparison'
GROUPS={
 'torso_only':['torso_lean_deg'],
 'pelvis_projection_only':['hip_vertical_diff_norm','hip_width_norm'],
 'supporting_leg_only':['support_ankle_x_norm','support_ankle_y_norm',
                       'support_shank_angle_deg','ankle_separation_norm','support_shank_length_norm'],
}
ALL=sum(GROUPS.values(),[])


def body_features(row):
    lean=lean_angle(row)
    if lean is None or row['r_or_l'] not in ('L','R'):return None
    joints={}
    support_knee,support_ankle=(13,15) if row['r_or_l']=='R' else (14,16)
    for j in {5,6,11,12,15,16,support_knee,support_ankle}:
        xy=(float(row[f'kp_{j}_x']),float(row[f'kp_{j}_y']))
        if not all(isfinite(v) for v in xy):return None
        joints[j]=np.array([xy[0],-xy[1]])
    hip=(joints[11]+joints[12])/2
    shoulder=(joints[5]+joints[6])/2
    length=float(np.linalg.norm(shoulder-hip))
    if length<=0:return None
    hipline=joints[12]-joints[11]
    offset=(joints[support_ankle]-hip)/length
    shank=joints[support_ankle]-joints[support_knee]
    if float(np.linalg.norm(shank))==0:return None
    return {'torso_lean_deg':lean,'hip_vertical_diff_norm':hipline[1]/length,
            'hip_width_norm':float(np.linalg.norm(hipline))/length,
            'support_ankle_x_norm':offset[0],'support_ankle_y_norm':offset[1],
            'support_shank_angle_deg':degrees(atan2(shank[0],-shank[1])),
            'ankle_separation_norm':float(np.linalg.norm(joints[16]-joints[15]))/length,
            'support_shank_length_norm':float(np.linalg.norm(shank))/length}


def select_features(data,delay):
    rows=[];excluded=[]
    for kick,g in data[data.camera_direction=='C'].groupby('kick_id',sort=True):
        contact=g[(g.last_touch==1)&g.frame_num.notna()]
        if g.track_id.nunique()!=1 or len(contact)!=1:
            excluded.append({'kick_id':int(kick),'reason':'track or contact ambiguity'});continue
        touch=int(contact.frame_num.iloc[0])
        eligible=g[g.frame_num.notna()&(g.frame_num<=touch-delay)]
        if eligible.empty:
            excluded.append({'kick_id':int(kick),'reason':'no eligible frame'});continue
        row=eligible.sort_values('frame_num').iloc[-1]
        features=body_features(row)
        if features is None or g.kick_direction.nunique()!=1 or row.kick_direction not in ('C','L','R'):
            excluded.append({'kick_id':int(kick),'reason':'incomplete cue features or source metadata'});continue
        rows.append({'kick_id':int(kick),'frame':int(row.frame_num),'actual_source_label':row.kick_direction,**features})
    return pd.DataFrame(rows),pd.DataFrame(excluded)


def cross_validated_predictions(table,columns,interactions=False):
    x=table[columns].to_numpy(dtype=float);y=table.actual_source_label.to_numpy()
    predictions=[];folds=[]
    for train,test in LeaveOneOut().split(x):
        assert set(table.iloc[train].kick_id).isdisjoint(set(table.iloc[test].kick_id))
        steps=[StandardScaler()]
        if interactions:steps.append(PolynomialFeatures(degree=2,interaction_only=True,include_bias=False))
        steps.append(LogisticRegression(C=1,solver='lbfgs',max_iter=5000))
        model=make_pipeline(*steps)
        with warnings.catch_warnings():
            warnings.simplefilter('error',ConvergenceWarning)
            model.fit(x[train],y[train])
        predictions.append(model.predict(x[test])[0])
        folds.append({'test_kick_id':int(table.iloc[test[0]].kick_id),
                      'training_kick_ids':json.dumps(table.iloc[train].kick_id.astype(int).tolist())})
    return predictions,pd.DataFrame(folds)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    data=pd.read_csv(ROOT/'data/raw/pose_feasibility/kicker_pose_keypoints.csv')
    data['frame_num']=pd.to_numeric(data.frame,errors='coerce')
    primary,excluded=select_features(data,3)
    primary.to_csv(OUT/'primary_features.csv',index=False)
    excluded.to_csv(OUT/'primary_exclusions.csv',index=False)
    all_summaries=[]
    for delay in (3,5,7):
        table,missing=select_features(data,delay)
        table=table[table.kick_id.isin(primary.kick_id)].reset_index(drop=True)
        table['majority_prediction']=loo_majority(table.actual_source_label.tolist())
        for name,columns in {**GROUPS,'combined_additive':ALL,'combined_interactions':ALL}.items():
            pred,folds=cross_validated_predictions(table,columns,name=='combined_interactions')
            table[name+'_prediction']=pred
            if delay==3 and name=='torso_only':folds.to_csv(OUT/'primary_folds.csv',index=False)
        for name in ['majority',*GROUPS,'combined_additive','combined_interactions']:
            correct=table[name+'_prediction']==table.actual_source_label
            table[name+'_correct']=correct
            all_summaries.append({'delay_frames':delay,'model':name,'correct':int(correct.sum()),
                 'total':len(table),'accuracy_percent':float(correct.mean()*100),
                 'same_primary_kicks':set(table.kick_id)==set(primary.kick_id)})
        table.to_csv(OUT/f'predictions_delay_{delay}.csv',index=False)
    summary=pd.DataFrame(all_summaries)
    summary.to_csv(OUT/'summary.csv',index=False)
    print(summary.round(2).to_string(index=False))
    (OUT/'metadata.json').write_text(json.dumps({'source_doi':'10.17632/brx9bsxnpx.1',
       'primary_kicks':len(primary),'primary_class_counts':primary.actual_source_label.value_counts().to_dict(),
       'features':GROUPS,'validation':'leave one kick out; not player-disjoint',
       'source_label_viewpoint_verified':False,'strict_precontact_timing_verified':False,
       'hyperparameters_tuned':False},indent=2))


if __name__=='__main__':main()
