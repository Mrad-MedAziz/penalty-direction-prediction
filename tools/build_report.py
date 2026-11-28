"""Compile the editable LaTeX report and render every page for visual review."""
from pathlib import Path
import os
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def main():
    compiler = ROOT / '.tools/tectonic'
    executable = str(compiler) if compiler.exists() else shutil.which('tectonic')
    if not executable:
        raise SystemExit('Install Tectonic or run: python -m tools.install_tectonic')
    output = ROOT / 'output/pdf'
    output.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env['TECTONIC_CACHE_DIR'] = str(ROOT / '.tools/cache')
    subprocess.run([executable, '--keep-logs', '--outdir', str(output),
                    str(ROOT / 'reports/rapport_final.tex')], check=True, env=env)
    import pymupdf
    pdf = pymupdf.open(output / 'rapport_final.pdf')
    preview = output / 'verification_visuelle'
    preview.mkdir(exist_ok=True)
    for old in preview.glob('page_*.png'):
        old.unlink()
    for number, page in enumerate(pdf, 1):
        page.get_pixmap(matrix=pymupdf.Matrix(1.2, 1.2)).save(preview / f'page_{number}.png')
    print(f'LaTeX PDF compiled and rendered: {len(pdf)} pages')


if __name__ == '__main__':
    main()
