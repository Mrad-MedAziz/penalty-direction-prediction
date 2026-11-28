"""Create inspection crops for manual heel/toe/ball annotation, without outcomes."""
from pathlib import Path
import cv2,numpy as np,pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw/pose_feasibility'
OUT=ROOT/'data/processed/foot_landmarks'


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    selected=pd.read_csv(ROOT/'data/processed/body_cue_comparison/primary_features.csv')
    poses=pd.read_csv(RAW/'kicker_pose_keypoints.csv');poses['fn']=pd.to_numeric(poses.frame,errors='coerce')
    records=[];panels=[]
    for number,(_,r) in enumerate(selected.iterrows(),1):
        k=int(r.kick_id);f=int(r.frame)
        pose=poses[(poses.kick_id==k)&(poses.camera_direction=='C')&(poses.fn==f)].iloc[0]
        support=15 if pose.r_or_l=='R' else 16
        sx,sy=float(pose[f'kp_{support}_x']),float(pose[f'kp_{support}_y'])
        clips=list((RAW/'clips').glob(f'{k:03d}-*-C.mp4'));assert len(clips)==1
        c=cv2.VideoCapture(str(clips[0]));c.set(cv2.CAP_PROP_POS_FRAMES,f);ok,img=c.read();c.release();assert ok
        x0=max(0,min(img.shape[1]-240,round(sx)-120))
        y0=max(0,min(img.shape[0]-160,round(sy)-95))
        crop=img[y0:y0+160,x0:x0+240]
        cv2.imwrite(str(OUT/f'case_{number:02d}_original.jpg'),img,[cv2.IMWRITE_JPEG_QUALITY,98])
        cv2.imwrite(str(OUT/f'case_{number:02d}_crop.png'),crop)
        enlarged=cv2.resize(crop,(480,320),interpolation=cv2.INTER_NEAREST)
        panel=np.zeros((360,480,3),dtype=np.uint8);panel[40:]=enlarged
        title=f'#{number:02d} | kick {k} f{f} | support {"Left" if support==15 else "Right"}'
        cv2.putText(panel,title,(8,26),cv2.FONT_HERSHEY_SIMPLEX,.55,(255,255,255),1)
        panels.append(panel)
        records.append({'case':number,'kick_id':k,'frame':f,'support_side':'left' if support==15 else 'right',
                        'crop_x0':x0,'crop_y0':y0,'support_ankle_est_u':sx,'support_ankle_est_v':sy})
    for page,start in enumerate(range(0,len(panels),9),1):
        subset=panels[start:start+9]
        while len(subset)%3:subset.append(np.zeros((360,480,3),dtype=np.uint8))
        sheet=np.concatenate([np.concatenate(subset[i:i+3],axis=1) for i in range(0,len(subset),3)],axis=0)
        cv2.imwrite(str(OUT/f'review_page_{page}.jpg'),sheet)
    pd.DataFrame(records).to_csv(OUT/'case_mapping.csv',index=False)
    print('Prepared 33 cases and four review sheets; no shot outcomes displayed.')


if __name__=='__main__':main()
