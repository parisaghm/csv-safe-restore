# GitHub release checklist — csv-safe-restore 0.1.0a2

This is the step-by-step plan for the second **alpha** release on GitHub.
Every step is done by the maintainer, by hand. (The checklist for the first
release, 0.1.0a1, which also created the repository, is in the Git history.)

**Progress:** steps 1–2 are prepared on the branch `release-0.1.0a2`. Not done
yet: merging the release pull request, the tag, the GitHub release and the
user check (steps 3–6). Nothing is on PyPI.

Tick each box as you go. If a step fails, stop and fix it before moving on.

Commands are for Linux and macOS. On Windows, use `.venv\Scripts\python`
instead of `.venv/bin/python`.

## 0. Before you start

- [ ] **Commit identity.** Commits use only the GitHub "noreply" identity set
      inside this repository (`git config user.name` and `user.email` in the
      project folder), never a personal name or address.
- [ ] **`main` is protected.** The ruleset "Protect main branch" requires a
      pull request and all 19 CI jobs to pass. Every change, including this
      release, goes through a pull request; merge with **Create a merge
      commit**.
- [ ] **The Excel test pack stays local.** `manual-test/` is ignored by Git
      and not in the package. Check that `git status` never lists it.

## 1. Prepare the release (on a branch)

- [ ] **Version** `0.1.0a2` in `src/csv_safe_restore/__init__.py`.
- [ ] **README:** status line and both install commands name `v0.1.0a2`.
- [ ] **CHANGELOG.md:** the section is called `0.1.0a2` and dated.
- [ ] **Release notes:** [docs/release-notes-v0.1.0a2.md](docs/release-notes-v0.1.0a2.md).
- [ ] **Example reports** regenerated from the project folder:

      ```console
      O="examples/original.csv examples/edited.csv --key product_id --gtin-columns barcode"
      .venv/bin/python -m csv_safe_restore check $O > examples/check_report.txt
      .venv/bin/python -m csv_safe_restore check $O --trust-key > examples/check_report_trust_key.txt
      .venv/bin/python -m csv_safe_restore repair $O --output examples/repaired.csv --report examples/repair_report.txt --overwrite
      git diff --stat examples/
      ```

      `examples/repaired.csv` must **not** appear in the diff. For 0.1.0a2,
      only the version line and the new note about deliberate edits change.
- [ ] **The limitations are still stated plainly** in the README, the
      CHANGELOG and the release notes: real Excel untested; deliberate
      changes that look like damage are still undone; isolated cut-off long
      numbers in the reference are not reported.

## 2. Final local check

```console
.venv/bin/python -m pip install -e ".[dev]"
.venv/bin/python -m pytest
.venv/bin/python -X warn_default_encoding -W error::EncodingWarning -m pytest -p no:cacheprovider
.venv/bin/python benchmarks/compare_tools.py
.venv/bin/python -m build
.venv/bin/python -m twine check --strict dist/*
```

- [ ] All tests pass in both runs (346 at the time of writing).
- [ ] The benchmark ends with `csv-safe-restore made 0 false repairs.` Any
      other result is a release blocker. (It needs
      `pip install daff csv-diff datacompy uncorrupt pandas`.)
- [ ] Both built files pass `twine check`, and the source archive contains
      no `validation/`, `manual-test/` or other local files:

      ```console
      tar tzf dist/csv_safe_restore-0.1.0a2.tar.gz | grep -E "manual-test|validation/" || echo clean
      ```

- [ ] Restored values are unchanged since the last release: run 0.1.0a1 and
      0.1.0a2 on the validation files, the benchmark and the examples, in
      both modes. Repaired files must be byte-identical, exit codes the same,
      and the JSON reports the same apart from `warnings`.

## 3. Pull request

- [ ] Push the branch and open a pull request into `main`.
- [ ] All 19 CI jobs are green.

If a job fails:

1. Open the failing job and read the first error.
2. **"The job was not acquired by Runner"** (often macOS) means GitHub had no
   free machine and no test ran. Re-run only the failed jobs.
3. For any real failure: do not just rerun it, and do not skip or delete the
   failing test. Fix the cause and add a test.

**About random tests.** Some tests use Hypothesis, which generates new random
data on every run. A failure that shows `Falsifying example:` is a real
counterexample, even if the next run passes. Copy the example into a normal
test, fix the bug, and keep the test.

- [ ] Merge with **Create a merge commit**. Wait for CI on `main` to be green.

## 4. Publish the alpha

Only when CI on `main` is green, and only with the maintainer's approval.

1. If you publish on a later day than the CHANGELOG date, change the date in
   a small pull request first.

2. Tag the merge commit on `main` and push the tag:

   ```console
   git switch main && git pull --ff-only
   git tag -a v0.1.0a2 -m "csv-safe-restore 0.1.0a2 (alpha)"
   git push origin v0.1.0a2
   ```

   - [ ] The tag push starts the workflow again. Its `build` job checks that
         the tag `v0.1.0a2` matches the package version. All jobs are green.

3. Download the built files: open that workflow run → **Artifacts** →
   `dist`. It contains `csv_safe_restore-0.1.0a2-py3-none-any.whl` and
   `csv_safe_restore-0.1.0a2.tar.gz`.

4. On GitHub → **Releases → Draft a new release**:

   - [ ] Tag: `v0.1.0a2`. Title: `csv-safe-restore 0.1.0a2 (alpha)`.
   - [ ] Tick **Set as a pre-release**.
   - [ ] Attach the wheel and the `.tar.gz` from step 3.
   - [ ] Release notes: copy everything in
         [docs/release-notes-v0.1.0a2.md](docs/release-notes-v0.1.0a2.md)
         into the description box. Use the **Preview** tab to check it.
   - [ ] Publish the release.

- [ ] The `v0.1.0a1` tag and release are left exactly as they are.

## 5. Check the installation instructions as a user

On a computer or virtual environment that has never had the project:

```console
python -m venv try-alpha
try-alpha/bin/python -m pip install "git+https://github.com/parisaghm/csv-safe-restore@v0.1.0a2"
try-alpha/bin/csv-safe-restore --version
```

- [ ] It prints `csv-safe-restore 0.1.0a2`.

Also try the attached wheel:

```console
try-alpha/bin/python -m pip install --force-reinstall "https://github.com/parisaghm/csv-safe-restore/releases/download/v0.1.0a2/csv_safe_restore-0.1.0a2-py3-none-any.whl"
```

- [ ] It installs and `--version` works.
- [ ] Run the README's `check` and `repair` commands on `examples/original.csv`
      and `examples/edited.csv`. The repaired file is identical to
      `examples/repaired.csv`.

## 6. After the release

- [ ] Watch the issues. Treat any report of a **wrong repair** as the highest
      priority, as `CONTRIBUTING.md` says: reproduce it, add a test, fix it,
      and say in the release notes what was affected.
- [ ] If a serious problem is found, edit the release notes on GitHub to warn
      about it at the top, then publish a fixed `0.1.0a3`. Never delete or
      move a published tag: people may have installed it.
- [ ] Keep looking for someone with Excel to run
      [validation/EXCEL_MANUAL_TEST.md](validation/EXCEL_MANUAL_TEST.md).

## Not part of this release

- **PyPI.** Nothing is uploaded to PyPI. That is a separate decision for
  later. It would need a PyPI account, a `[project.urls]` section in
  `pyproject.toml` and an upload step.
- **Real Excel testing.** Still not done; see the known limitations.
