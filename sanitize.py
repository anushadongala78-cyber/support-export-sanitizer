"""Remove named JSON fields from a local support export."""

import argparse
import json
from pathlib import Path
import sys


def sanitize(value, fields):
    if isinstance(value, list):
        return [sanitize(item, fields) for item in value]
    if isinstance(value, dict):
        return {key: sanitize(item, fields) for key, item in value.items() if key.casefold() not in fields}
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--field', action='append', default=[], help='exact field name to remove, repeatable')
    parser.add_argument('--field-file', type=Path, help='UTF-8 file with one field name per line')
    args = parser.parse_args()
    names = args.field
    if args.field_file is not None:
        try:
            names += [line for line in args.field_file.read_text(encoding='utf-8-sig').splitlines() if line.strip()]
        except (OSError, UnicodeError):
            parser.error('could not read the UTF-8 field list')
    fields = {name.casefold() for name in names}
    if not fields or any(not name.strip() for name in fields):
        parser.error('supply at least one nonblank field name')
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'))
        output = json.dumps(sanitize(data, fields), indent=2)
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError):
        print('support-export-sanitizer: unable to read a valid JSON export', file=sys.stderr)
        return 2
    print(output)
    return 0


if __name__ == '__main__':
    sys.exit(main())
