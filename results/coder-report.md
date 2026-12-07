# Coder Agent Report

## Change
Change ID: CR-001
Branch: ada09/cr-001
Base commit: 3e6c6ea (merge of PR #5, ada08-baseline)

## Requirements Covered
- FR-16 (optional email-domain filter, applied in the interactive session)
- FR-11 (interactive session reuses the existing search logic)
- SR-15, VR-05 [FR-16, A-13] (domain comparison and blank/omitted-domain rules, reused unchanged)
- AC-20 [FR-16] (domain-filter acceptance criterion, now also verified for the interactive session)
- AC-16 [FR-11, FR-16] (interactive prompt/search cycle with inline domain filter)

## Implementation Plan
1. Add an inline-suffix parser (`_parse_inline_domain`) in `session.py` that splits a raw
   input line into `(term, domain)` on the last occurrence of `" --domain"`; domain is
   `None` when the suffix is absent, or the (possibly blank) trailing text otherwise.
2. Add a `default_domain` constructor parameter to `InteractiveSession`, holding the
   value the session was started with (`--domain` at startup).
3. In `handle_input`, compute the effective domain as the inline domain when present,
   else `self.default_domain`, and pass it explicitly to `SearchService.search(term,
   domain=domain)` — reusing SR-15/VR-05 unchanged, since all domain-comparison logic
   already lives in `SearchService`.
4. In `cli.py`, pass `default_domain=args.domain` when constructing `InteractiveSession`
   in the no-query branch, so a startup `--domain` becomes the session's default filter.
5. Add/extend tests in `tests/test_session.py` and `tests/test_cli.py` per the CR's test
   list, and extend `docs/Traceability.md` (add the missing FR-16 row; extend the FR-11
   row with the new domain-aware interactive tests).

No new dependencies, no change to `SearchService`, `repository.py`, `normalization.py`,
or `data/customers.json`. One-shot mode's argument parsing and behavior are untouched.

## Files Changed
- `src/customer_search/session.py` — added `DOMAIN_FLAG`, `_parse_inline_domain`,
  `default_domain` parameter, and domain-aware `handle_input`.
- `src/customer_search/cli.py` — pass `default_domain=args.domain` to `InteractiveSession`;
  updated `main()` docstring.
- `tests/test_session.py` — `SpySearchService.search` now accepts/records `domain`
  (needed since production code now always passes `domain=` explicitly); added 7 new
  tests for inline suffix parsing, session default, override-for-one-line, blank-domain,
  and two end-to-end filtering tests.
- `tests/test_cli.py` — `_SpySession` now records constructor kwargs; added 2 new tests
  verifying `--domain` at startup becomes the session's `default_domain` (and that it is
  `None` by default).
- `docs/Traceability.md` — added the missing **FR-16** row; extended the **FR-11** row
  with the new CR-001 test names.

Not changed by this task (already modified in the working tree before this session,
from the CR's own requirement/spec updates): `REQUIREMENTS.md`, `SPEC.md`.

## Tests Added / Updated
- `tests/test_session.py`:
  - `test_cr001_inline_domain_suffix_splits_term_and_domain`
  - `test_cr001_line_without_suffix_uses_session_default_domain`
  - `test_cr001_line_without_suffix_and_no_default_uses_domain_none`
  - `test_cr001_inline_suffix_overrides_default_for_that_line_only`
  - `test_cr001_blank_inline_domain_is_treated_as_no_filter`
  - `test_cr001_inline_domain_filters_results`
  - `test_cr001_inline_domain_mismatch_yields_no_results`
  - `SpySearchService.search` updated to accept/record `domain` (supporting fixture change,
    not a weakening — existing assertions on `.queries` are untouched).
- `tests/test_cli.py`:
  - `test_cr001_main_without_query_passes_domain_as_session_default`
  - `test_cr001_main_without_query_or_domain_defaults_session_domain_to_none`

## Commands Executed
- `python -m pytest tests/test_session.py tests/test_cli.py -v` → 55 passed
- `pytest -v` (full suite, per README.md section 4) → 81 passed
- `ruff check .` → All checks passed!
- `./scripts/verify_repo.sh` (runs the three above) → `VERIFY_REPO: PASS`

## Verification Result
PASS — 81/81 tests pass, lint clean, repo contract check clean.

## Assumptions
- The inline flag must be preceded by a space (`" --domain"`) to be recognized, so a
  search term that happens to contain the literal substring "--domain" without a
  preceding space is never mis-parsed as a flag, but a term that does have it
  mid-phrase with a leading space (e.g. "empresa --domain anuncio") would be split.
  This is the literal, out-of-scope case the CR already calls out: no quoting/escaping
  mechanism is introduced, and it is intentionally not handled.
- A bare `--domain` suffix with no following value, or one followed only by spaces, is
  parsed as domain `""` and treated as "no filter applied" by `SearchService` (VR-05),
  consistent with one-shot mode.
- Exit-command detection (`is_exit_command`) is evaluated on the full raw line before
  any domain-suffix parsing, so `--domain` suffixes never interfere with exit detection
  (unaffected by this change; not a new concern).

## Known Limitations
- No escaping/quoting is introduced for a legitimate search term that itself contains
  the literal text `" --domain"` — as the CR specifies, this remains out of scope and is
  documented here rather than silently mis-parsed.
- `REQUIREMENTS.md` and `SPEC.md` were already modified in the working tree before this
  implementation step (FR-11 duplication fix, SR-12/AC-16 FR-16 cross-references); this
  task did not touch either file further, per the instruction not to modify them to make
  code fit.

## Fix Cycle (human-review-decisions.md, CR-001)

Addressed the ACCEPTED findings from `results/human-review-decisions.md`. All four are
documentation/requirements-text fixes; none change requirements semantics, weaken tests,
or expand scope.

- **RF-01** (SHOULD FIX) — `REQUIREMENTS.md`: removed the duplicated FR-11 text (kept the
  version ending in "... and outputs the results") and the duplicated `## Assumptions`
  headline that had been appended to the C-08 line.
- **RF-02** (OPTIONAL) — `ARCHITECTURE.md`: updated the "Interactive mode" data-flow step 6
  to describe the inline `--domain <value>` suffix and the `default_domain` fallback
  (CR-001, FR-16, SR-15, A-13); added `default_domain` to the `InteractiveSession.__init__`
  signature in the Interfaces section.
- **RF-03** (OPTIONAL) — `docs/Traceability.md`: replaced the generic "(dominio)" note in
  the FR-16 row with the four actual test names from `tests/test_search_service.py`
  (`test_ac20_domain_filter_restricts_results`,
  `test_ac20_domain_filter_case_and_diacritic_insensitive`,
  `test_ac20_domain_filter_omitted_or_blank_keeps_previous_behavior`,
  `test_ac20_domain_filter_no_results_when_no_match_has_domain`), matching the format used
  for the other test files in that row.
- **RF-04** (OPTIONAL) — `README.md`: added a one-shot `--domain` usage example, a note
  that the flag is optional and has no effect when omitted/blank (A-13), and documentation
  of the interactive-mode inline `--domain` suffix and its startup default, including the
  known parsing limitation that a search term literally containing `" --domain"` is
  misread as the filter suffix.

No test changes were needed: these are documentation/requirements-text corrections with no
behavioral change. Re-ran the full verification suite after the edits.

### Commands Executed
- `./scripts/verify_repo.sh` (runs `pytest -v`, `ruff check .`, `scripts/check_repo_contract.py`) →
  81 passed, lint clean, `VERIFY_REPO: PASS`.

### Fix Cycle Result
PASS — 81/81 tests pass, lint clean, repo contract check clean. Not self-approved; awaiting
the next human review step per `results/human-review-decisions.md`'s Human Gate.

## Self-Check

[x] Scope respected
[x] Existing tests not weakened
[x] No undocumented dependency/API introduced
[x] Ready for independent review

This report is NOT an approval.
