"""Remove named JSON fields from a local support export."""

import argparse
import json
from pathlib import Path
import sys


def sanitize(value, fields, *, case_sensitive=False):
    if isinstance(value, list):
        return [sanitize(item, fields, case_sensitive=case_sensitive) for item in value]
    if isinstance(value, dict):
        return {key: sanitize(item, fields, case_sensitive=case_sensitive) for key, item in value.items()
                if (key if case_sensitive else key.casefold()) not in fields}
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--field', action='append', required=True, help='exact field name to remove, repeatable')
    parser.add_argument('--case-sensitive', action='store_true', help='match field spelling exactly')
    args = parser.parse_args()
    fields = set(args.field) if args.case_sensitive else {name.casefold() for name in args.field}
    if any(not name.strip() for name in fields):
        parser.error('field names must not be blank')
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'))
        output = json.dumps(sanitize(data, fields, case_sensitive=args.case_sensitive), indent=2)
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError):
        print('support-export-sanitizer: unable to read a valid JSON export', file=sys.stderr)
        return 2
    print(output)
    return 0


if __name__ == '__main__':
    sys.exit(main())
