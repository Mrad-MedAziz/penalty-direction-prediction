"""Fixed, exploratory image-plane torso lean rule on rear-view pose samples."""
from pathlib import Path
from math import atan2,degrees,hypot,isfinite
import json
import cv2
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw/pose_feasibility'
OUT=ROOT/'data/processed/torso_lean'
LABELS=('C','L','R')


def lean_angle(row):
    values=[float(row[f'kp_{j}_{axis}']) for j in (5,6,11,12) for axis in ('x','y')]
    if not all(isfinite(v) for v in values):
        return None
    sx=(values[0]+values[2])/2;sy=(values[1]+values[3])/2
    hx=(values[4]+values[6])/2;hy=(values[5]+values[7])/2
    if hy<=sy or hypot(sx-hx,hy-sy)==0:
        return None
    return degrees(atan2(sx-hx,hy-sy))


def predict_opposite(lean):
    return 'L' if lean>0 else 'R' if lean<0 else None


def loo_majority(labels):
    predictions=[]
    counts=pd.Series(labels).value_counts().to_dict()
    for actual in labels:
        available={label:counts.get(label,0)-int(label==actual) for label in LABELS}
        predictions.append(max(LABELS,key=lambda label:available[label]) if sum(available.values()) else None)
    return predictions


def run(data,delay):
    rows=[];excluded=[]
    for kick,group in data[data.camera_direction=='C'].groupby('kick_id',sort=True):
        reason=None
        if group.track_id.nunique()!=1:reason='multiple tracks'
        contacts=group[(group.last_touch==1)&group.frame_num.notna()]
        if len(contacts)!=1:reason=reason or 'missing or ambiguous contact'
        if reason:
            excluded.append({'kick_id':kick,'delay_frames':delay,'reason':reason});continue
        contact=int(contacts.frame_num.iloc[0])
        candidates=group[group.frame_num.notna()&(group.frame_num<=contact-delay)]
        if candidates.empty:
            excluded.append({'kick_id':kick,'delay_frames':delay,'reason':'no candidate frame'});continue
        selected=candidates.sort_values('frame_num').iloc[-1]
        angle=lean_angle(selected)
        if angle is None:
            excluded.append({'kick_id':kick,'delay_frames':delay,'reason':'missing or invalid torso points'});continue
        if group.kick_direction.nunique()!=1 or selected.kick_direction not in LABELS:
            excluded.append({'kick_id':kick,'delay_frames':delay,'reason':'ambiguous source label'});continue
        label=selected.kick_direction
        rows.append({'kick_id':int(kick),'frame':int(selected.frame_num),'contact_marker':contact,
                     'delay_frames':delay,'lean_degrees':angle,'actual_source_label':label,
                     'opposite_lean_prediction':predict_opposite(angle),
                     'inverted_diagnostic_prediction':'R' if angle>0 else 'L' if angle<0 else None})
    result=pd.DataFrame(rows)
    result['majority_prediction']=loo_majority(result.actual_source_label.tolist())
    for name in ('opposite_lean','inverted_diagnostic','majority'):
        result[name+'_correct']=result[name+'_prediction']==result.actual_source_label
    return result,pd.DataFrame(excluded)


def main():
    OUT.mkdir(exist_ok=True,parents=True)
    data=pd.read_csv(RAW/'kicker_pose_keypoints.csv')
    data['frame_num']=pd.to_numeric(data.frame,errors='coerce')
    summaries=[]
    for delay in [3,5,7]:
        predictions,excluded=run(data,delay)
        predictions.to_csv(OUT/f'predictions_delay_{delay}.csv',index=False)
        excluded.to_csv(OUT/f'exclusions_delay_{delay}.csv',index=False)
        for subset,sample in [('all_classes',predictions),('LR_only_secondary',predictions[predictions.actual_source_label.isin(['L','R'])])]:
            for method in ('opposite_lean','majority','inverted_diagnostic'):
                total=len(sample);correct=int(sample[method+'_correct'].sum())
                summaries.append({'delay_frames':delay,'subset':subset,'method':method,
                                  'correct':correct,'total':total,'accuracy_percent':correct/total*100 if total else None})
    summary=pd.DataFrame(summaries)
    summary.to_csv(OUT/'summary.csv',index=False)
    print(summary.round(2).to_string(index=False))
    primary=pd.read_csv(OUT/'predictions_delay_3.csv')
    info={'source_doi':'10.17632/brx9bsxnpx.1','camera':'C','distinct_available_kicks':int(data[data.camera_direction=='C'].kick_id.nunique()),
          'primary_included':len(primary),'primary_labels':primary.actual_source_label.value_counts().to_dict(),
          'source_viewpoint_verified':False,'precontact_timing_independently_verified':False,
          'player_disjoint':False,'interpretation':'Exploratory association against source labels, not validated physical prediction'}
    (OUT/'metadata.json').write_text(json.dumps(info,indent=2))
    print(json.dumps(info,indent=2))


if __name__=='__main__':main()
