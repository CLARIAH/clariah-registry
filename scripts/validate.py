"""Validate the CLARIAH registry.

Checks every record in data/<collection>/ (Markdown with YAML front matter, or YAML):
1. the front matter against schemas/<collection>.schema.json;
2. every cross-reference (fields marked "x-references") points to an existing record. A reference is the record's
   id ("kb") or its file path ("data/organisations/kb.md", as the Pages CMS editor stores it).

Usage (from the repository root):  python3 scripts/validate.py
Exit code 1 if there are errors.
"""
import datetime
import json
import sys
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
SCHEMAS = ROOT / 'schemas'


def records(collection):
    """Yield (id, front matter, body) for every record; files starting with _ are templates."""
    for path in sorted((DATA / collection).glob('[!_]*')):
        text = path.read_text()
        if path.suffix in ('.yaml', '.yml'):
            yield path.stem, yaml.safe_load(text) or {}, None
        elif path.suffix == '.md':
            if not text.startswith('---'):
                yield path.stem, None, f'{path.name}: no YAML front matter'
                continue
            _, fm, body = text.split('---', 2)
            yield path.stem, yaml.safe_load(fm) or {}, body.strip()


def to_id(value):
    """'data/organisations/kb.md' -> 'kb'; ids pass through."""
    return Path(value).stem if isinstance(value, str) else value


def plain(value):
    """YAML dates -> ISO strings, so the JSON Schema sees what a JSON consumer would see."""
    if isinstance(value, (datetime.date, datetime.datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {k: plain(v) for k, v in value.items()}
    if isinstance(value, list):
        return [plain(v) for v in value]
    return value


def main():
    errors, counts = [], {}
    schemas = {p.name.split('.')[0]: json.loads(p.read_text()) for p in SCHEMAS.glob('*.schema.json')}
    loaded = {c: list(records(c)) for c in schemas}
    ids = {c: {rid for rid, _, _ in recs} for c, recs in loaded.items()}

    for collection, schema in schemas.items():
        validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
        refs = {}
        for field, s in schema['properties'].items():
            target = s.get('x-references') or s.get('items', {}).get('x-references')
            if target:
                refs[field] = target
        counts[collection] = len(loaded[collection])
        for rid, fm, body in loaded[collection]:
            where = f'{collection}/{rid}'
            if fm is None:
                errors.append(f'{where}: {body}')
                continue
            fm = {k: x for k, x in plain(fm).items() if x not in ('', None)}  # empty = not filled in
            for e in validator.iter_errors(fm):
                errors.append(f'{where}: {"/".join(map(str, e.path)) or "(record)"}: {e.message}')
            for field, target in refs.items():
                values = fm.get(field)
                for v in values if isinstance(values, list) else [values] if values else []:
                    if to_id(v) not in ids.get(target, set()):
                        errors.append(f'{where}: {field}: "{v}" is not a record in data/{target}/')

    for e in errors:
        print(f'ERROR {e}')
    print(', '.join(f'{n} {c}' for c, n in counts.items()) + f'; {len(errors)} error(s)')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
