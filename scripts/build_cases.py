"""Build editable final cases using literal-dollar text and verified live captures.

Run: uv run --group docs python -m scripts.build_cases
The default build refuses missing screenshots; --preview-dir makes text proofs only.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

import pymupdf

from scripts.build_validation import render


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preview-dir', type=Path)
    args = parser.parse_args()
    output = args.preview_dir or ROOT / 'cases'
    output.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for name in ('elena', 'marta', 'sophie', 'amy'):
        source = ROOT / 'cases' / f'{name}.md'
        text = source.read_text(encoding='utf-8')
        screenshots = re.findall(r'!\[[^\]]+\]\(([^)]+)\)', text)
        if not args.preview_dir:
            evidence_path = ROOT / 'reports' / 'live-captures.json'
            evidence = json.loads(evidence_path.read_text(encoding='utf-8'))
            for relative in screenshots:
                path = (source.parent / relative).resolve()
                record = evidence['captures'][path.relative_to(ROOT).as_posix()]
                assert record['sha256'] == hashlib.sha256(path.read_bytes()).hexdigest()
                assert record['live_url'] == evidence['live_url']
                assert record['browser'] == 'Safari'
        path = output / f'{name}.pdf'
        render(text, path, name.title()+' case', base=source.parent,
               allow_missing_images=bool(args.preview_dir))
        with pymupdf.open(path) as pdf:
            extracted = '\n'.join(page.get_text() for page in pdf)
            if name == 'sophie':
                for amount in ('$0.80', '$4.00', '$8.00', '$5', '$1.00'):
                    assert amount in extracted, f'Missing literal amount: {amount}'
                assert 'CR-12' in extracted
                assert 'Submission check outstanding' not in extracted
            pages = len(pdf)
        manifest[path.name] = {
            'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'source': source.relative_to(ROOT).as_posix(),
            'preserved_without_editing': False,
            'screenshots': screenshots,
            'pages': pages,
        }
        print(f'{path.name}: {pages} pages; literal-dollar and source build checked')
    if not args.preview_dir:
        (output / 'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
