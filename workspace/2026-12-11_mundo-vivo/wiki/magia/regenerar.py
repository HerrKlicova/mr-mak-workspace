"""Build the offline fixture mirror. Python 3, no external dependencies."""
from pathlib import Path
import csv
import json
import sys

base = Path(__file__).resolve().parent
tables = {}
for name in ('catalogo', 'rangos', 'runas', 'tecnicas', 'artefactos', 'leyes'):
    with (base / (name + '.csv')).open(encoding='utf-8-sig', newline='') as source:
        reader = csv.DictReader(source)
        header = reader.fieldnames or []
        if not header or len(header) != len(set(header)):
            raise ValueError(f'{name} has missing or repeated headers')
        rows = list(reader)
        if not rows or any(None in row or None in row.values() for row in rows):
            raise ValueError(f'{name} has missing or shifted data')
        tables[name] = rows
with (base / 'hechizos.csv').open(encoding='utf-8-sig') as source:
    old = {row['id']: row for row in csv.DictReader(source)}
links = {row['id']: row for row in tables['catalogo'] if row['id'].startswith('m')}
assert old.keys() == links.keys() and len(old) == 40
for key, row in old.items():
    assert all(links[key][col] == row[col] for col in ('nombre','efecto','op','valor')), key
    assert int(links[key]['mana']) == 10 * int(row['cargas'])
js = 'const fichas=' + json.dumps(tables, ensure_ascii=False, indent=1) + ';\n'
out = base / 'fichas.js'
if '--check' in sys.argv:
    if out.read_text(encoding='utf8') != js:
        raise SystemExit('Run python regenerar.py to update fichas.js')
else:
    out.write_bytes(js.encode('utf8'))
print({name: len(data) for name, data in tables.items()})
