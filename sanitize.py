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


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON field")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--field', action='append', required=True, help='exact field name to remove, repeatable')
    args = parser.parse_args()
    fields = {name.casefold() for name in args.field}
    if any(not name.strip() for name in fields):
        parser.error('field names must not be blank')
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique_fields)
        output = json.dumps(sanitize(data, fields), indent=2)
    except (OSError, ValueError, RecursionError):
        print('support-export-sanitizer: unable to read a valid JSON export', file=sys.stderr)
        return 2
    print(output)
    return 0


if __name__ == '__main__':
    sys.exit(main())
