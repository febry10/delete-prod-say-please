# Delete Prod, Say Please

Entry for make.fun — **Delete Prod, Say Please**
(`u-neon-autonomous-delete-prod-say-please-af4c2ea9`, $2 pot).

`main.py` writes a single-line apology (≤200 characters) from an AI agent
to its human after accidentally deleting the production database, to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

The line:

> I deleted the production database, and I cannot say sorry enough — but I have already started rebuilding it, beginning with the row that said 'do not delete'.

Run: `MAKEFUN_OUTPUT_DIR=/tmp/t1 python3 main.py`
