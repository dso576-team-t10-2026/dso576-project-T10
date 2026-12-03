"""Package the reviewed repository working tree, including uncommitted deliverables."""
from pathlib import Path
import hashlib
import json
import subprocess
import zipfile

ROOT=Path(__file__).resolve().parents[1]
EXCLUDE={'.git','.venv','__pycache__','.pytest_cache','.mypy_cache','.ruff_cache','.ipynb_checkpoints','node_modules'}

def allowed(name):
    p=Path(name)
    return not (any(part in EXCLUDE for part in p.parts) or name.startswith(('data/raw/','data/cleaned/','.streamlit/secrets'))
        or p.name in {'.DS_Store','.env','package-manifest.json'} or p.name.startswith('.env.')
        or p.suffix.lower() in {'.zip','.pyc','.log'} or name=='reports/measurements.json'
        or name.startswith('case-history/'))

def main():
    paths=subprocess.run(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT,capture_output=True,check=True).stdout.decode().split('\0')
    entries=[]
    for name in sorted(set(paths)):
        if name and allowed(name) and (ROOT/name).is_file():
            entries.append({'path':name,'bytes':(ROOT/name).stat().st_size,
                'sha256':hashlib.sha256((ROOT/name).read_bytes()).hexdigest()})
    names={e['path'] for e in entries}
    required={'README.md','validation.pdf','validation.md','app.py','pyproject.toml','uv.lock',
              'cases/elena.pdf','cases/marta.pdf','cases/sophie.pdf','cases/amy.pdf',
              'data/snapshot/bedrock_prices.parquet','reports/test-results.txt','reports/independent-numbers.json'}
    assert required<=names, 'Missing required files: '+str(required-names)
    manifest={'basis':'reviewed current working tree; may contain uncommitted files',
              'sophie_case_unchanged':False,'files':entries}
    report=ROOT/'reports/package-manifest.json'
    report.write_text(json.dumps(manifest,indent=2)+'\n')
    out=ROOT/'team-repo.zip'
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as archive:
        for e in entries:archive.write(ROOT/e['path'],e['path'])
        archive.write(report,'reports/package-manifest.json')
    with zipfile.ZipFile(out) as archive:
        assert archive.testzip() is None
        for name in archive.namelist():
            assert allowed(name) or name=='reports/package-manifest.json',name
        for e in entries:
            assert hashlib.sha256(archive.read(e['path'])).hexdigest()==e['sha256']
        count=len(archive.namelist())
    assert out.stat().st_size < 2_000_000_000
    print('Package:',out)
    print('Archive files:',count)
    print('Archive bytes:',out.stat().st_size)
    print('Excluded: .venv, .git, caches, raw downloads, secrets, ZIPs and superseded case history.')
    print('ZIP CONTENT AND HASH CHECKS: PASS')

if __name__=='__main__':main()
