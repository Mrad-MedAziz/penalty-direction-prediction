"""Download and inventory the versioned public pose dataset for feasibility QA."""
import hashlib
import json
from pathlib import Path
import requests

RAW=Path(__file__).resolve().parents[1]/'data/raw/pose_feasibility'
API='https://data.mendeley.com/public-api/datasets/brx9bsxnpx'
HEADERS={'Accept':'application/vnd.mendeley-public-dataset.1+json'}


def main():
    RAW.mkdir(parents=True,exist_ok=True)
    folders=requests.get(API+'/folders/1',headers=HEADERS,timeout=60)
    folders.raise_for_status()
    folders=folders.json()
    inventory=[]
    for folder in [{'id':'root','name':'root'}]+folders:
        response=requests.get(API+'/files',params={
            'folder_id':folder['id'],'version':1,'$start':0,'$limit':1000
        },headers=HEADERS,timeout=60)
        response.raise_for_status()
        files=response.json()
        for file in files:
            file['folder_name']=folder['name']
            inventory.append(file)
            print(folder['name'],file['filename'],file['size'],flush=True)
            # Version 1 video archive is about 200 MB; retained for contact/frame-rate QA.
            if ((file['size'] < 10_000_000 and Path(file['filename']).suffix.lower() in {'.csv', '.py', '.md', '.txt', '.ipynb'}) or (file['filename'] == 'Videos.zip' and file['size'] < 250_000_000)):
                path=RAW/file['filename']
                if not path.exists():
                    content=requests.get(file['content_details']['download_url'],timeout=90)
                    content.raise_for_status()
                    digest=hashlib.sha256(content.content).hexdigest()
                    assert digest==file['content_details']['sha256_hash']
                    path.write_bytes(content.content)
    (RAW/'inventory.json').write_text(json.dumps(inventory,indent=2))


if __name__=='__main__':
    main()
