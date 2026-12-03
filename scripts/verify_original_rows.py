"""Verify preserved snapshot source records against the original AWS CSV files.

No app modules are imported. Checks exact source bytes, metadata, every raw field
and row number, and accounting for exact duplicate input records. This checks
provenance, not whether the app's classification or pairing rules are correct.
"""
import csv
import hashlib
import json
from pathlib import Path
import sys
import duckdb

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def main():
    data_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'data/original'
    manifest = json.loads((ROOT / 'data/snapshot/manifest.json').read_text())
    outputs = manifest['outputs']
    for name, info in outputs.items():
        if digest(ROOT / 'data/snapshot' / name) != info['sha256']:
            raise ValueError(f'Snapshot hash mismatch: {name}')
    with duckdb.connect() as db:
        files = [str(ROOT / 'data/snapshot' / name) for name in ('bedrock_prices.parquet', 'quarantine.parquet')]
        rows = db.execute('SELECT source_file, original_row_number, raw_attributes FROM read_parquet(?)', [files]).fetchall()
    stored = {}
    for filename, number, raw in rows:
        key = (filename, int(number))
        if key in stored:
            raise ValueError(f'Duplicate snapshot row identity: {key}')
        stored[key] = json.loads(raw)
    checked = 0
    for source in manifest['sources']:
        filename = source['source_file']
        path = data_dir / filename
        if path.stat().st_size != source['byte_size'] or digest(path) != source['sha256']:
            raise ValueError(f'Original file size or SHA-256 mismatch: {path}')
        with path.open(newline='', encoding='utf-8-sig') as f:
            reader = csv.reader(f)
            metadata = [next(reader) for _ in range(5)]
            if metadata != source['metadata_rows']:
                raise ValueError(f'Metadata mismatch: {filename}')
            header = next(reader)
            seen = set()
            raw_count = unique_count = duplicate_count = 0
            for number, values in enumerate(reader, 1):
                raw_count += 1
                row = dict(zip(header, values))
                identity = tuple(row.items())
                if identity in seen:
                    duplicate_count += 1
                    continue
                seen.add(identity)
                unique_count += 1
                key = (filename, number)
                actual = stored.pop(key, None)
                if actual != row:
                    raise ValueError(f'Missing or different source fields at {filename} row {number}')
            checked += unique_count
            print(f'{filename}: {path.stat().st_size} bytes; SHA-256 {source["sha256"]}; source download recorded {source["download_timestamp"]}; {raw_count} original rows, {unique_count} matched, {duplicate_count} exact duplicates')
    if stored:
        raise ValueError(f'{len(stored)} snapshot rows have no corresponding original row')
    print(f'PASS: all {checked} stored source records match the original files field by field; no unmatched records.')
    print('Scope: raw-field provenance only; this does not validate normalization, exclusions or pairing.')


if __name__ == '__main__':
    main()
