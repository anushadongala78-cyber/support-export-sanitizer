"""Remove named JSON fields from a local support export."""

import argparse
import json
from pathlib import Path
import sys


def sanitize(value, fields, *, report=None):
    if isinstance(value, list):
        return [sanitize(item, fields, report=report) for item in value]
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if key.casefold() in fields:
                if report is not None:
                    report["removed_fields"] += 1
            else:
                result[key] = sanitize(item, fields, report=report)
        return result
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('--field', action='append', required=True, help='exact field name to remove, repeatable')
    parser.add_argument('--report-count', action='store_true')
    args = parser.parse_args()
    fields = {name.casefold() for name in args.field}
    if any(not name.strip() for name in fields):
        parser.error('field names must not be blank')
    report = {"removed_fields": 0} if args.report_count else None
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'))
        output = json.dumps(sanitize(data, fields, report=report), indent=2)
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError):
        print('support-export-sanitizer: unable to read a valid JSON export', file=sys.stderr)
        return 2
    print(output)
    if report is not None:
        print(json.dumps(report), file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
