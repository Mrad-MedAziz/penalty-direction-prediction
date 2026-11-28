"""Export every frame in 25-frame approach windows, including contact references.

No frames are certified pre-contact. User reviews/removes contact/post-contact
frames before analysis. Existing photos and annotations are never overwritten.
"""
from pathlib import Path
import cv2
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
CLIPS=ROOT/'data/raw/pose_feasibility/clips'
OUT=ROOT/'photos_orientation_complete'


def main():
    old=pd.read_csv(ROOT/'photos_orientation/index_photos.csv').groupby('sequence').first()
    pose=pd.read_csv(ROOT/'data/raw/pose_feasibility/kicker_pose_keypoints.csv')
    pose['numeric_frame']=pd.to_numeric(pose.frame,errors='coerce')
    selections=[]
    for sequence,row in old.iterrows():
        selections.append((f'sequence_{sequence:02d}',int(row.source_kick_id),row.camera,
                           int(row.source_frame),'original sequence, extended to clip end'))
    selections.append(('sequence_06_alternate',9,'R',None,'alternate oblique view; feet less occluded'))
    for kick,view,description in [
        (15,'C','rear view'),(32,'C','rear slightly oblique view'),
        (95,'C','closer rear view'),(102,'C','rear slightly oblique view'),
        (52,'L','close side view'),(36,'R','close oblique view'),
        (12,'R','close oblique view'),
    ]:
        selections.append((f'extra_kick_{kick:03d}_view_{view}',kick,view,None,description))
    OUT.mkdir(exist_ok=True)
    all_records=[]
    overview=[]
    for name,kick,view,start,description in selections:
        paths=list(CLIPS.glob(f'{kick:03d}-*-{view}.mp4'))
        assert len(paths)==1,(kick,view)
        cap=cv2.VideoCapture(str(paths[0]))
        total=int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if start is None:start=max(0,total-25)
        folder=OUT/name
        folder.mkdir(exist_ok=True)
        source=pose[(pose.kick_id==kick)&(pose.camera_direction==view)&(pose.last_touch==1)]
        marker=int(source.numeric_frame.iloc[0]) if len(source)==1 else None
        frames=list(range(start,total))
        samples=set(frames[round(i*(len(frames)-1)/4)] for i in range(5))
        thumbs=[]
        for frame in frames:
            cap.set(cv2.CAP_PROP_POS_FRAMES,frame)
            ok,image=cap.read()
            if not ok:raise RuntimeError(f'Unreadable frame {frame} in {paths[0]}')
            filename=f'{name}_frame_{frame:04d}.jpg'
            path=folder/filename
            if not path.exists():cv2.imwrite(str(path),image,[cv2.IMWRITE_JPEG_QUALITY,98])
            all_records.append({'sequence':name,'source_kick_id':kick,'camera':view,
                'description':description,'source_frame':frame,
                'published_contact_marker':marker,'file':str(path.relative_to(OUT)),
                'width':image.shape[1],'height':image.shape[0],
                'review_status':'unreviewed: contact or post-contact may be included'})
            if frame in samples:
                tile=np.zeros((172,256,3),dtype=np.uint8)
                tile[:144]=cv2.resize(image,(256,144))
                cv2.putText(tile,f'{name} / f{frame}',(4,163),cv2.FONT_HERSHEY_SIMPLEX,.35,(255,255,255),1)
                thumbs.append(tile)
        cap.release()
        overview.append(np.concatenate(thumbs,axis=1))
        print(name,len(frames),'photos; frames',start,'to',total-1,flush=True)
    pd.DataFrame(all_records).to_csv(OUT/'index_photos.csv',index=False)
    # Split overview for legible navigation.
    for page,start in enumerate(range(0,len(overview),8),1):
        cv2.imwrite(str(OUT/f'overview_{page}.jpg'),np.concatenate(overview[start:start+8],axis=0))
    (OUT/'READ_ME.txt').write_text('''COMPLETE LATE-APPROACH SEQUENCES

Every frame in each selected approach window is included through the LAST FRAME
of the downloaded source clip. Contact and possibly post-contact frames are
intentionally included so you can inspect and remove them yourself. These are NOT
a validated pre-contact dataset. End-of-clip does not necessarily equal contact.

sequence_01 to sequence_08 preserve their earlier camera and approach start, now
extended. sequence_06 still has obstructed feet; sequence_06_alternate gives a
second camera of the same kick. The seven extra folders are additional rear or
closer views. View descriptions are qualitative; not all are directly aligned.
All photographs are full-resolution source frames without axes or detected points.

Use point_picker.html to annotate. Do not reuse coordinates from different frames
or cameras. Names include source frame numbers. Original photos and annotations
in the other folders are unchanged. After deleting contact/post-contact images,
index_photos.csv remains a record of the original export, not your deletion status.

Choose the last frame before contact using the footage itself. Before making any
prediction claim, freeze that selection rule across all kicks; do not select a
frame because its pose appears to predict the known result. Frames from different
views of the same kick must stay together in any model evaluation split.

Source: Feiting Li and Nathan David Pifer, EPL Penalty Kick Data Recorded by a
Computer Vision Model, version 1, DOI 10.17632/brx9bsxnpx.1. The pose dataset is
CC BY 4.0; third-party footage can have separate rights. Prepared for local review.
''',encoding='utf-8')
    print(f'Total: {len(all_records)} photos in {len(selections)} sequences. Folder: {OUT}')


if __name__=='__main__':
    main()
