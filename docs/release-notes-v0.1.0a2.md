**Second alpha.** This release is for testing and feedback. It is not ready
for unattended production use: keep your original files, run `check` first,
and read the report before you use a repaired file.

**Real Microsoft Excel has still not been tested.** Excel's behaviour is built
from Microsoft's documentation and a simulation. If you have Excel, you can
help in about 10 minutes, without Python: see
[validation/EXCEL_MANUAL_TEST.md](https://github.com/parisaghm/csv-safe-restore/blob/main/validation/EXCEL_MANUAL_TEST.md).

## What changed

**The reports explain more. What is restored has not changed.** For the same
input files, 0.1.0a1 and 0.1.0a2 write byte-for-byte identical repaired files
and return the same exit codes. The JSON report has the same structure
(`schema_version` 1); the new information is added to its `warnings` list and
appears under *NOTES* in the text report.

- **Deliberate edits.** *NOTES* now says how many restorations put back a
  change that a person could also have made on purpose: leading zeros, a plus
  sign or decimal zeros removed, or `TRUE` for `true`. A spreadsheet makes
  exactly the same change, so the tool cannot tell which it was. If matched
  values in the same column kept their leading zeros, that column is named as
  the place to check first.
- **Damaged columns that were not checked.** *NOTES* names columns outside
  the checked identifier columns whose values changed exactly as a spreadsheet
  changes them (`00501` → `501`, `+44…` → `44…`), with a count and an example.
  Formatting-only changes (`4.50` → `4.5`, `true` → `TRUE`) are summed up in
  one shorter note. These columns are never repaired; add them to
  `--identifier-columns` if they hold codes.
- **Fewer false warnings about the reference file.** Genuine long numbers that
  happen to end in `0` are no longer reported as cut off. Cut-off numbers are
  now reported only when a column has more of them than chance explains.
- **Real-world validation.** Realistic product and order-line files were sent
  through real LibreOffice 26.2 round trips, including renumbered, swapped and
  duplicated records: 0 incorrect restorations, 0 false warnings. Details:
  [docs/REAL_WORLD_VALIDATION.md](https://github.com/parisaghm/csv-safe-restore/blob/main/docs/REAL_WORLD_VALIDATION.md).

## Install

You need Python 3.11 or newer. The alpha is not on PyPI.

```console
# With Git installed:
python -m pip install "git+https://github.com/parisaghm/csv-safe-restore@v0.1.0a2"

# Without Git: the wheel file attached to this release:
python -m pip install "https://github.com/parisaghm/csv-safe-restore/releases/download/v0.1.0a2/csv_safe_restore-0.1.0a2-py3-none-any.whl"
```

On Windows, use `py -m pip` if `python` is not found. Check that it works with
`csv-safe-restore --version`, which should print `csv-safe-restore 0.1.0a2`.

Upgrading from 0.1.0a1 needs no changes to your commands or scripts.

## Known limitations

These are the most important ones. The full list is in the README under
[Safety limitations](https://github.com/parisaghm/csv-safe-restore#safety-limitations).

- **A deliberate change that looks exactly like spreadsheet damage is still
  undone.** If someone changed `00123` to `123` on purpose, the tool puts the
  zeros back. The new note makes this risk visible, but **it does not solve
  it**: in the real LibreOffice test, 15 of 15 such deliberate changes were
  still undone. If anyone may have edited identifiers on purpose, check the
  restorations the note points to before you use the file.
- **A few cut-off long numbers in the reference file are not reported.** The
  warning is now given only when a column has clearly more numbers ending in
  zeros than chance explains. For 16-digit numbers, 3 of 3, 5 of 10 or 19 of
  100 ending in `0` are reported; 1 or 2 numbers, 4 of 10 or 18 of 100 are
  not. This warning never changes what is restored.
- **Real Microsoft Excel is untested** (see above).
- **Renumbered records can fool it** if the key and the confirming column were
  moved to another record together. `--trust-key` follows renumbered keys and
  is not the default for that reason.
- **It often refuses.** Order lines and invoices are mostly left for review in
  the default mode (about a quarter restored in the real test), files with
  only a key and identifier columns get no repairs, and new rows can only be
  flagged.
- **The reference file must really be clean**, both files must be UTF-8 and
  use the same delimiter.

## Feedback

Please [open an issue](https://github.com/parisaghm/csv-safe-restore/issues)
with anything that goes wrong. If the tool ever restores a value it should not
have, that is the most serious kind of bug: please include the smallest pair of
files that shows it (with made-up data, never real personal data).

Full list of changes: [CHANGELOG.md](https://github.com/parisaghm/csv-safe-restore/blob/main/CHANGELOG.md).
