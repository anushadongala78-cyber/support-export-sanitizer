# Support Export Sanitizer

Remove selected JSON fields before sharing a synthetic support export. Fields are matched by exact name, case-insensitively, at every level of an object or array. The output is a new JSON document on standard output.

```sh
python sanitize.py examples/ticket.json --field email --field session_id
python -B -m unittest discover -v
```

Add the report-count flag to write a count to stderr without changing the JSON output.

The demo removes structured fields without echoing them in its diagnostics. Review the output before sharing it. This tool does not inspect free-text values for personal information or replace a data-handling review.
