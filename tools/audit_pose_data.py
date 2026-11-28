"""Audit external pose data and select frames at least 100 ms before contact."""
import json
import math
from pathlib import Path
import zipfile
import cv2
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw/pose_feasibility'
OUT=ROOT/'data/processed/pose_feasibility'
JOINTS=range(5,17)


def select_precontact_frame(rows, fps):
    """Return the latest observed frame at least 100 ms before marked contact."""
    rows=rows.copy()
    rows['frame_num']=pd.to_numeric(rows['frame'],errors='coerce')
    contacts=rows[(rows.last_touch==1)&rows.frame_num.notna()]
    if len(contacts)!=1:
        return None
    contact=int(contacts.iloc[0].frame_num)
    cutoff=contact-math.ceil(0.1*fps)
    candidates=rows[rows.frame_num.notna()&(rows.frame_num<=cutoff)]
    if candidates.empty:
        return None
    selected=candidates.sort_values('frame_num').iloc[-1]
    return selected,contact,cutoff


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    clips=RAW/'clips'
    clips.mkdir(exist_ok=True)
    data=pd.read_csv(RAW/'kicker_pose_keypoints.csv')
    audits=[]
    feature_rows=[]
    sheets=[]
    with zipfile.ZipFile(RAW/'Videos.zip') as archive:
        videos={Path(n).stem:n for n in archive.namelist() if n.endswith('.mp4') and not n.startswith('__MACOSX')}
        for (kick,camera),rows in data.groupby(['kick_id','camera_direction'],sort=True):
            row={'kick_id':int(kick),'camera_direction':camera,'rows':len(rows),
                 'tracks':int(rows.track_id.nunique()),'contact_markers':int(rows.last_touch.fillna(0).sum())}
            audits.append(row)
            if rows.kick_direction.nunique()!=1 or rows.r_or_l.nunique()!=1:
                row['status']='inconsistent_metadata';continue
            label=rows.kick_direction.iloc[0]
            stem=f'{int(kick):03d}-{label}-{camera}'
            if stem not in videos:
                row['status']='no_matching_clip';continue
            clip=clips/(stem+'.mp4')
            if not clip.exists():
                clip.write_bytes(archive.read(videos[stem]))
            cap=cv2.VideoCapture(str(clip))
            fps=cap.get(cv2.CAP_PROP_FPS)
            row['fps']=fps
            row['video_frames']=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            if not fps or not math.isfinite(fps):
                row['status']='invalid_fps';cap.release();continue
            if row['tracks']!=1:
                row['status']='multiple_tracks_review_needed';cap.release();continue
            selected=select_precontact_frame(rows,fps)
            if selected is None:
                row['status']='missing_contact_or_precontact_frame';cap.release();continue
            point,contact,cutoff=selected
            frame=int(point.frame_num)
            row.update(contact_frame=contact,cutoff_frame=cutoff,selected_frame=frame,
                       lead_ms=(contact-frame)/fps*1000)
            coords=np.array([[point[f'kp_{j}_x'],point[f'kp_{j}_y']] for j in JOINTS],dtype=float)
            # Recompute centering/scale from same-frame joints, not future frames.
            hips=(coords[6]+coords[7])/2
            shoulders=(coords[0]+coords[1])/2
            scale=float(np.linalg.norm(shoulders-hips))
            row['finite_coordinate_fraction']=float(np.isfinite(coords).mean())
            if not np.isfinite(hips).all() or not math.isfinite(scale) or scale<=0:
                row['status']='missing_torso_reference';cap.release();continue
            norm=(coords-hips)/scale
            feature={'kick_id':int(kick),'camera_direction':camera,'frame':frame,
                     'contact_frame':contact,'lead_ms':row['lead_ms'],
                     'footedness':rows.r_or_l.iloc[0],'target_direction':label}
            for i,j in enumerate(JOINTS):
                feature[f'joint_{j}_x']=norm[i,0]
                feature[f'joint_{j}_y']=norm[i,1]
            feature_rows.append(feature)
            row['status']='candidate_pending_visual_review'
            if len(sheets)<3:
                panels=[]
                for f,title in [(frame,f'PRE-CONTACT: frame {frame}, {row["lead_ms"]:.0f} ms lead'),(contact,f'MARKED CONTACT: frame {contact}')]:
                    cap.set(cv2.CAP_PROP_POS_FRAMES,f)
                    ok,img=cap.read()
                    if not ok:
                        break
                    h,w=img.shape[:2]
                    img=cv2.resize(img,(640,round(h*640/w)))
                    cv2.putText(img,title,(10,25),cv2.FONT_HERSHEY_SIMPLEX,.55,(0,255,255),2)
                    panels.append(img)
                if len(panels)==2:
                    sheet=np.concatenate(panels,axis=1)
                    path=OUT/f'contact_check_{stem}.jpg'
                    cv2.imwrite(str(path),sheet)
                    sheets.append(str(path))
            cap.release()
    audit=pd.DataFrame(audits)
    features=pd.DataFrame(feature_rows)
    audit.to_csv(OUT/'sequence_audit.csv',index=False)
    features.to_csv(OUT/'precontact_pose_candidates.csv',index=False)
    summary={'source':'https://doi.org/10.17632/brx9bsxnpx.1',
             'raw_rows':len(data),'unique_kicks':int(data.kick_id.nunique()),
             'kick_camera_sequences':len(audit),'multiple_camera_kicks':int((data.groupby('kick_id').camera_direction.nunique()>1).sum()),
             'statuses':audit.status.value_counts().to_dict(),
             'candidate_sequences':len(features),'candidate_unique_kicks':int(features.kick_id.nunique()),
             'candidate_label_counts':features.target_direction.value_counts().to_dict(),
             'fps_counts':audit.fps.value_counts().to_dict(),
             'preview_files':sheets,'accuracy_measured':False,
             'player_ids_available':False}
    (OUT/'audit_summary.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
