# Manual test with real Microsoft Excel

**Status: not done yet.** Excel was not available when the Phase 2 validation
was run (Linux, no Microsoft Office). Every Excel number in this project so far
comes from a *simulation* of Excel's documented rules
(`benchmarks/make_dataset.py`, scenario `excel_model`). This page explains how
to produce real results.

The test has two roles:

- **The helper** has Excel. They open two files, save them and send them back.
  No Python, no terminal, about 10 minutes.
- **The maintainer** prepares the files, scores what comes back and records
  the results.

## For the helper (no Python needed)

You need the Excel program installed on Windows or Mac, not Excel in a web
browser. You will receive two files, `products.csv` and `orders.csv`. They
contain only made-up test data.

### Step 1: write down three things

1. **Excel version.** Windows: *File → Account → About Excel*. Mac: *Excel →
   About Microsoft Excel*.
2. **Windows or Mac.**
3. **The computer's region / language**, for example "English (United
   States)" or "Finnish (Finland)". It decides how Excel reads dates and
   decimal numbers, so it changes the results.

### Step 2: open and save `products.csv`

1. **Double-click** `products.csv` so that it opens in Excel. Do not use
   *Data → From Text/CSV* or any import window; double-clicking is what most
   people do, and it is the case to test.
2. **Do not change, sort or type anything.** If Excel shows a message or asks
   a question (for example about converting numbers or keeping leading zeros),
   take a screenshot, click the button Excel suggests, and write down what you
   clicked.
3. Save a copy: *File → Save As* (Windows: then *Browse*). File name
   `excel-products`, file format **CSV UTF-8 (Comma delimited)**.
4. If Excel warns that some features may be lost, click **Keep Current
   Format** (or **Yes**).
5. Close Excel. If it asks to save again, click **Don't Save**.

### Step 3: open and save `orders.csv`

Do the same with `orders.csv` and save it as `excel-orders`.

### Step 4: send back

- `excel-products.csv` and `excel-orders.csv`;
- your notes from step 1, and any screenshots.

Please do not open the saved files again before sending them; opening them in
Excel a second time can change them again.

## For the maintainer

### Prepare the files

Send the helper copies of `validation/data/products/intended.csv` and
`validation/data/orders/intended.csv`, renamed to `products.csv` and
`orders.csv`, together with the helper section above. Never send or edit the
originals in the repository.

A local, ready-made pack can be kept in `manual-test/excel-test-pack/`. That
folder is ignored by Git and is not part of the published package.

### Score the returned files

From the repository folder (adjust the paths):

```console
python validation/score.py --table products --name excel-products --edited path/to/excel-products.csv
python validation/score.py --table orders --name excel-orders --edited path/to/excel-orders.csv
```

If Excel saved the file with semicolons (common on computers set to a European
region), add `--delimiter ";"` to each command. The script converts the
separator before scoring; no value is changed. For the full breakdown, add
`--markdown excel-results.md`.

Each command prints one line per mode (default, `--trust-key`, and automatic
column detection). The columns mean:

| Column | Meaning | What we hope for |
| --- | --- | --- |
| Damaged | identifier cells Excel changed | anything; this measures Excel |
| Restored | put back exactly as intended | as many as possible |
| Review | left unchanged and reported for a person | fewer is better |
| Incorrect | the tool wrote a wrong value | **must be 0** |
| Undone | a deliberate change was put back (known limitation) | 15 for products, 0 for orders |
| Other cols | a non-identifier cell was changed | **must be 0** |
| Inputs same | the input files were left untouched | **must be yes** |
| False warnings | a warning that says something untrue | 0 |
| Not mentioned | columns Excel changed that the report neither checked nor named | none |

**If "Incorrect" is not 0, that is the most important result.** Stop, keep the
returned files, and reduce the problem to the smallest example before changing
any code.

### Record the results

Add the results to `docs/REAL_WORLD_VALIDATION.md` with the helper's notes
(Excel version, system, region, any messages), clearly labelled as a **real
Excel** result. Commit the returned files under
`validation/data/<table>/excel-<system>-<region>/` only if the helper agrees;
they contain only made-up data.

If you have Excel yourself, you can do both roles: follow the helper steps,
then score the files.

## What to expect

These are expectations from Microsoft's documentation, **not measured
results**. Excel is expected to:

- remove leading zeros (`00123` → `123`);
- show numbers with 12 or more digits in scientific notation
  (`5901234123457` → `5.90123E+12`);
- keep only 15 significant digits of long numbers (`1234567890123456789` →
  `1234567890123450000`);
- turn some codes into dates. This depends on the region: with US settings,
  `MAR1` → `1-Mar`, `1-7` → `7-Jan`, `7/2` → `2-Jul`;
- turn `true` / `false` into `TRUE` / `FALSE`;
- turn `12E3` into `1.20E+04`, and `+447700900835` into `447700900835`
  (shown in scientific notation).

LibreOffice left `MAR1` and `1-7` unchanged in the Phase 2 round trips. If
Excel changes them, that is damage the project has not yet seen from a real
spreadsheet program, which makes this test especially useful.

## Other ways of opening files (optional, later)

- **Data → From Text/CSV** (Power Query) detects column types itself and can
  give different damage. Test it separately if you can: load the file, choose
  *Load*, then save as above, naming the files `excel-pq-products.csv` and
  `excel-pq-orders.csv`.
- **Excel on the web** (Office.com) is a different program. Sources disagree
  on whether it can open a CSV file directly; newer versions can export one
  with *File → Export → Download this sheet as CSV*. Its results do not
  replace a desktop Excel test.
- Recent Microsoft 365 versions have an option *File → Options → Data →
  Automatic Data Conversion* that can stop the removal of leading zeros and
  other conversions. Note whether it was on or off.
