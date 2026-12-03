"""R1.2: Git's Windows checkout must preserve the activated snapshot bytes."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

from src.loader import validate


ROOT = Path(__file__).resolve().parents[1]


def test_snapshot_activates_after_windows_default_git_checkout(tmp_path):
    source = tmp_path / 'source'
    source.mkdir()
    shutil.copy2(ROOT / '.gitattributes', source / '.gitattributes')
    shutil.copytree(ROOT / 'data' / 'snapshot', source / 'data' / 'snapshot')

    def git(*args, cwd=source):
        return subprocess.run(['git', *args], cwd=cwd, check=True,
                              capture_output=True, text=True)

    git('init', '--initial-branch=main')
    git('-c', 'core.autocrlf=false', 'add', '.')
    git('-c', 'user.name=Checkout regression', '-c', 'user.email=checkout@example.invalid',
        'commit', '-m', 'Snapshot checkout fixture')
    checkout = tmp_path / 'windows-default-clone'
    git('-c', 'core.autocrlf=true', 'clone', '--no-local', str(source), str(checkout))
    manifest_path = checkout / 'data' / 'snapshot' / 'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    for name, item in manifest['outputs'].items():
        data = (manifest_path.parent / name).read_bytes()
        assert hashlib.sha256(data).hexdigest() == item['sha256'], (
            f'{name}: Windows-default Git checkout changed the committed snapshot bytes')
    assert validate(manifest_path)['dataset_revision'] == manifest['dataset_revision']
