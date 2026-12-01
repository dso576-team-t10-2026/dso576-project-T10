"""Reapply normalization to preserved publisher rows without downloading new prices.

Run from the repo root: uv run python -m scripts.reprocess_snapshot
The source bytes are not reconstructed: their original hashes and acquisition
metadata stay intact. Only derived outputs and the transform revision change.
"""
from collections import Counter
import hashlib
import json
from pathlib import Path
import tempfile

import pandas as pd

from src.config import MANIFEST, SCHEMA_REVISION, TRANSFORM_VERSION
from src.data import normalize, sha
from src.loader import validate


def main():
    manifest = validate(MANIFEST)
    directory = MANIFEST.parent
    old_quality = json.loads((directory / 'quality.json').read_text())
    frames = [pd.read_parquet(directory / name)
              for name in ('bedrock_prices.parquet', 'quarantine.parquet')]
    original = pd.concat(frames, ignore_index=True)
    sources = {source['source_file']: source for source in manifest['sources']}
    records = []
    counts = {name: Counter() for name in sources}
    reasons = {name: Counter() for name in sources}
    changed = Counter()
    for old in original.to_dict('records'):
        source = sources[old['source_file']]
        metadata = {'Version': source['offer_version'], 'Publication Date': source['publication_date']}
        assert old['offer_version'] == metadata['Version']
        new = normalize(json.loads(old['raw_attributes']), old['source_file'], metadata,
                        int(old['original_row_number']))
        assert new['source_row_id'] == old['source_row_id']
        records.append(new)
        counts[old['source_file']]['quarantine' if new['record_status'] == 'quarantined' else 'clean'] += 1
        reasons[old['source_file']].update(filter(None, new['flag_reason'].split(';')))
        if new != old:
            changed[new['price_dimension_raw']] += 1
    assert len({row['source_row_id'] for row in records}) == len(original)
    quality = {'passed': True, 'sources': {},
               'status_counts': dict(Counter(row['record_status'] for row in records))}
    for name, old in old_quality['sources'].items():
        count = counts[name]
        assert old['raw'] == count['clean'] + count['quarantine'] + old['exact_duplicate_removed']
        quality['sources'][name] = dict(old, clean=count['clean'], quarantine=count['quarantine'],
                                        reasons=dict(reasons[name]))
    frame = pd.DataFrame(records, columns=original.columns)
    updated = dict(manifest, schema_revision=SCHEMA_REVISION, transform_version=TRANSFORM_VERSION,
                   dataset_revision=hashlib.sha256((TRANSFORM_VERSION + ''.join(
                       source['sha256'] for source in manifest['sources'])).encode()).hexdigest(),
                   outputs={name: dict(value) for name, value in manifest['outputs'].items()})
    # Prepare every output before replacing any file; retain untouched files byte-for-byte.
    with tempfile.TemporaryDirectory(prefix='reprocess-', dir=directory.parent) as temporary:
        staged = Path(temporary)
        for name, mask in [('bedrock_prices.parquet', frame.record_status != 'quarantined'),
                           ('quarantine.parquet', frame.record_status == 'quarantined')]:
            subset = frame[mask].reset_index(drop=True)
            previous = pd.read_parquet(directory / name).reset_index(drop=True)
            if subset.to_dict('records') != previous.to_dict('records'):
                subset.to_parquet(staged / name, index=False)
                assert pd.read_parquet(staged / name).equals(subset)
        if quality != old_quality:
            (staged / 'quality.json').write_text(json.dumps(quality, indent=2), encoding='utf-8')
        for path in staged.iterdir():
            updated['outputs'][path.name]['sha256'] = sha(path)
        for path in staged.iterdir():
            path.replace(directory / path.name)
        MANIFEST.write_text(json.dumps(updated, indent=2), encoding='utf-8')
    validate(MANIFEST)
    print(json.dumps({'changed_price_rows': sum(changed.values()), 'dimensions': dict(changed),
                      'dataset_revision': updated['dataset_revision'],
                      'source_provenance': 'unchanged; reprocessed preserved original publisher fields'}, indent=2))


if __name__ == '__main__':
    main()
