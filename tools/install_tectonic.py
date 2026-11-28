"""Install the official Tectonic release locally for this report's LaTeX build."""
from pathlib import Path
import hashlib
import io
import json
import platform
import tarfile
import requests

ROOT=Path(__file__).resolve().parents[1]


def main():
    release=requests.get('https://api.github.com/repos/tectonic-typesetting/tectonic/releases/latest',timeout=60)
    release.raise_for_status();release=release.json()
    arch='aarch64' if platform.machine()=='arm64' else 'x86_64'
    suffix=f'{arch}-apple-darwin.tar.gz'
    assets=[a for a in release['assets'] if a['name'].endswith(suffix)]
    assert len(assets)==1,[a['name'] for a in release['assets']]
    asset=assets[0]
    content=requests.get(asset['browser_download_url'],timeout=120)
    content.raise_for_status();digest=hashlib.sha256(content.content).hexdigest()
    if asset.get('digest'):assert asset['digest']=='sha256:'+digest
    directory=ROOT/'.tools';directory.mkdir(exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(content.content),mode='r:gz') as archive:
        members=[m for m in archive.getmembers() if m.isfile() and Path(m.name).name=='tectonic']
        assert len(members)==1
        path=directory/'tectonic'
        path.write_bytes(archive.extractfile(members[0]).read());path.chmod(0o755)
    (directory/'tectonic_release.json').write_text(json.dumps({'tag':release['tag_name'],'asset':asset['name'],'source':asset['browser_download_url'],'sha256':digest},indent=2))
    print('Installed official Tectonic release',release['tag_name'],'in',directory)


if __name__=='__main__':main()
