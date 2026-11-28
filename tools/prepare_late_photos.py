"""Prepare later approach images; preserve all earlier photos and annotations."""
from pathlib import Path
import cv2
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'photos_orientation_late'


def main():
    meta=pd.read_csv(ROOT/'photos_orientation/index_photos.csv').groupby('sequence').first()
    OUT.mkdir(exist_ok=True)
    records=[]
    previews=[]
    for sequence in range(4,9):
        row=meta.loc[sequence]
        kick=int(row.source_kick_id)
        camera=row.camera
        reference=int(row.source_contact_marker)
        reference_kind='published contact marker; timing still requires visual check'
        if sequence==6:
            camera='R'
            reference=46
            reference_kind='approximate contact reference from visual review of alternate camera'
        matches=list((ROOT/'data/raw/pose_feasibility/clips').glob(f'{kick:03d}-*-{camera}.mp4'))
        assert len(matches)==1
        clip=matches[0]
        cap=cv2.VideoCapture(str(clip))
        folder=OUT/f'sequence_{sequence:02d}'
        folder.mkdir(exist_ok=True)
        tiles=[]
        for number,frame in enumerate(range(reference-6,reference),1):
            cap.set(cv2.CAP_PROP_POS_FRAMES,frame)
            ok,image=cap.read()
            assert ok,(clip,frame)
            path=folder/f'sequence_{sequence:02d}_late_photo_{number:02d}.jpg'
            if not path.exists():cv2.imwrite(str(path),image,[cv2.IMWRITE_JPEG_QUALITY,98])
            records.append({'sequence':sequence,'photo':number,'file':str(path.relative_to(OUT)),
                            'source_kick_id':kick,'camera':camera,'source_frame':frame,
                            'reference_frame':reference,'reference_kind':reference_kind,
                            'timing_status':'late approach candidate; not validated prediction cutoff',
                            'width':image.shape[1],'height':image.shape[0]})
            tile=np.zeros((175,256,3),dtype=np.uint8)
            tile[:144]=cv2.resize(image,(256,144))
            cv2.putText(tile,f'S{sequence:02d} photo {number} / frame {frame}',(5,165),cv2.FONT_HERSHEY_SIMPLEX,.4,(255,255,255),1)
            tiles.append(tile)
        cap.set(cv2.CAP_PROP_POS_FRAMES,reference)
        ok,reference_image=cap.read()
        if ok:cv2.imwrite(str(folder/f'sequence_{sequence:02d}_reference_NOT_FOR_PREDICTION.jpg'),reference_image)
        cap.release()
        previews.append(np.concatenate(tiles,axis=1))
    pd.DataFrame(records).to_csv(OUT/'index_photos.csv',index=False)
    cv2.imwrite(str(OUT/'overview.jpg'),np.concatenate(previews,axis=0))
    (OUT/'READ_ME.txt').write_text('''LATER APPROACH PHOTOS — SEQUENCES 4 TO 8

Six consecutive late-approach frames per sequence, full resolution and without
annotations. The previous photos and all manual annotations are preserved.
The frame index and exact source camera are in index_photos.csv.

Sequence 6 uses a different view of the SAME kick because the original view hides
the feet. Its approximate contact reference was selected by visual inspection;
it is not the same frame numbering or contact marker as the original camera.
Do not reuse old point coordinates on these photos or compare across cameras as
if they had a common image coordinate system.

REFERENCE_NOT_FOR_PREDICTION images are inspection references around contact,
NOT prediction inputs. Even for the six earlier candidate images, exact contact
and pre-contact status require checking before any model evaluation. No uniform
100 ms real-world cutoff is claimed. Some footage is replay/slow motion.

Use point_picker.html from the project folder to open a new photo and annotate.
Choose an original photo without drawn axes. Different photographs have unique
filenames so exports can be identified. Foot visibility and blur can still limit
what can be measured; do not infer hidden heel/toe positions.

Source: Feiting Li and Nathan David Pifer, DOI 10.17632/brx9bsxnpx.1.
The source dataset is CC BY 4.0; underlying footage can have separate rights.
''',encoding='utf-8')
    print(f'Prepared {len(records)} later photos and 5 separate reference images at {OUT}')


if __name__=='__main__':
    main()
