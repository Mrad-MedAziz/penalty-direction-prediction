"""Create analytical overlays of the user's unchanged heel/toe clicks."""
from pathlib import Path
import cv2
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'data/processed/manual_annotations/sequence_03'
OUT=FOLDER/'landmark_review'


def main():
    OUT.mkdir(exist_ok=True)
    rows=[]
    for photo in [3,5]:
        points=pd.read_csv(FOLDER/f'photo_{photo:02d}_with_kicking_foot_points.csv')
        points['label']=points.point.str.strip().str.lower()
        named=points.set_index('label')
        heel=named.loc['kicking heel'];toe=named.loc['kicking toe']
        image=cv2.imread(str(ROOT/f'photos_orientation/sequence_03/photo_{photo:02d}.jpg'))
        assert image is not None
        cx=int(round((heel.pixel_u+toe.pixel_u)/2))
        cy=int(round((heel.pixel_v+toe.pixel_v)/2))
        x0=max(0,min(image.shape[1]-160,cx-80))
        y0=max(0,min(image.shape[0]-160,cy-80))
        crop=image[y0:y0+160,x0:x0+160]
        plain=cv2.resize(crop,(640,640),interpolation=cv2.INTER_NEAREST)
        overlay=plain.copy()
        h=(round((heel.pixel_u-x0)*4),round((heel.pixel_v-y0)*4))
        t=(round((toe.pixel_u-x0)*4),round((toe.pixel_v-y0)*4))
        cv2.line(overlay,h,t,(255,255,255),2)
        for p,name,color in [(h,'Heel',(0,255,255)),(t,'Toe',(255,255,0))]:
            cv2.circle(overlay,p,8,color,2)
            cv2.putText(overlay,name,(p[0]+12,p[1]),cv2.FONT_HERSHEY_SIMPLEX,.7,color,2)
        panels=[]
        for content,title in [(plain,f'Photo {photo}: original pixels, 4x zoom'),(overlay,f'Photo {photo}: your original clicks')]:
            panel=np.zeros((690,640,3),dtype=np.uint8)
            panel[50:]=content
            cv2.putText(panel,title,(10,32),cv2.FONT_HERSHEY_SIMPLEX,.65,(255,255,255),1)
            panels.append(panel)
        rows.append(np.concatenate(panels,axis=1))
    path=OUT/'heel_toe_review.png'
    cv2.imwrite(str(path),np.concatenate(rows,axis=0))
    print(path)


if __name__=='__main__':
    main()
