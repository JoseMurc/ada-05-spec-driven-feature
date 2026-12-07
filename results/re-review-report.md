# Re-Review Report

## Review Context
Change ID: CR-001
Scope: Re-review of the fixes applied in response to `results/human-review-decisions.md`
(all four findings from `results/review-report.md` — RF-01 through RF-04 — were marked
ACCEPTED by the human reviewer).

Inputs reviewed:
- `results/review-report.md` (original independent review, findings RF-01–RF-04)
- `results/human-review-decisions.md` (human decisions: all four ACCEPTED, with explicit
  required actions)
- `results/coder-report.md` → "Fix Cycle (human-review-decisions.md, CR-001)" section
  (updated diff description / updated verification evidence; no separate updated
  `pr.diff` or `verification-report.md` was produced for the fix cycle, so the Fix Cycle
  section and the live files are the evidence of record for this re-review)
- Live files: `REQUIREMENTS.md`, `ARCHITECTURE.md`, `docs/Traceability.md`, `README.md`,
  `src/customer_search/{session.py,cli.py}`, `tests/test_search_service.py`,
  `tests/test_session.py`, `tests/test_cli.py`

Verification independently re-executed (not taken on the coder's claim alone):
- `./scripts/verify_repo.sh` → **81 passed**, `ruff check .` → **All checks passed!**,
  `scripts/check_repo_contract.py` → **REPO_CONTRACT: PASS**, **VERIFY_REPO: PASS**.
- Output matches the Fix Cycle section's reported "81 passed / lint clean / repo contract
  clean" claim; identical to the pre-fix count (81), consistent with these being
  documentation-only changes with no test additions/removals.

## Finding-by-Finding Resolution

### RF-01 — SHOULD FIX — **RESOLVED**
Required action: delete one of the duplicated "Assumptions" headlines, and for FR-11 keep
the one ending in "...and outputs the results."

Evidence (`REQUIREMENTS.md`):
- Line 18: `- FR-10: ... no other fields from the data model shall be exposed in the
  results.` — the stray `- FR-11: ...` text previously glued onto the end of this line is
  gone.
- Line 19: `- FR-11: ... processes each term using the existing search logic (FR-01
  through FR-10), and outputs the results.` — a single, correctly-formatted FR-11 bullet,
  matching the human decision's instruction to keep the variant ending in "...and outputs
  the results."
- Line 77: `- C-08: ... but not for concurrent load testing.` (clean, no longer followed
  by stray `## Assumptions` text).
- Line 79: `## Assumptions` — single heading, immediately followed by `A-01` on line 80.

FR-11 now has exactly one normative text, and `## Assumptions` appears exactly once. The
ambiguity the finding raised is eliminated.

### RF-02 — OPTIONAL — **RESOLVED**
Required action: update `ARCHITECTURE.md`'s `InteractiveSession` interface and the
interactive-mode data flow to mention `default_domain` and inline-domain handling.

Evidence (`ARCHITECTURE.md`):
- Interfaces section, line 79: `default_domain: str | None = None,  # fallback domain
  filter (FR-16, CR-001)` added to the `InteractiveSession.__init__` signature — now
  matches `src/customer_search/session.py:47-53`.
- Data Flow, "Interactive mode" step 6 (line 50): now describes the inline `--domain
  <value>` suffix, the per-line override, and the `default_domain` fallback, citing
  CR-001/FR-16/SR-15/A-13, and shows `SearchService.search(query, domain=domain)` instead
  of the old `SearchService.search(query)`.

This matches the actual shipped code and closes the drift the finding identified.

Minor residual note (not a regression, not blocking): Data Flow step 2 (line 46) still
reads `InteractiveSession(service=search_service).run()`, without mentioning that
`default_domain=args.domain` is also passed at construction (that wiring is only
documented at the point domain is actually used, in step 6, and in the Interfaces
signature). The finding's specific ask — document `default_domain` in the interface and
describe the inline/override behavior in the data flow — is satisfied; this is a smaller,
optional follow-on polish item, not a reopening of RF-02.

### RF-03 — OPTIONAL — **RESOLVED**
Required action: replace the generic "(dominio)" note in the FR-16 row of
`docs/Traceability.md` with actual test names, following the table's existing format.

Evidence (`docs/Traceability.md:22`): the `tests/test_search_service.py` cell now reads
`` (`test_ac20_domain_filter_restricts_results`,
`test_ac20_domain_filter_case_and_diacritic_insensitive`,
`test_ac20_domain_filter_omitted_or_blank_keeps_previous_behavior`,
`test_ac20_domain_filter_no_results_when_no_match_has_domain`) ``, in the same
backtick-and-parentheses format used for the `tests/test_cli.py` and `tests/test_session.py`
cells in the same row. All four names were confirmed present in
`tests/test_search_service.py` and passing in the re-run suite.

### RF-04 — OPTIONAL — **RESOLVED**
Required action: add a short README note on `--domain`, both as a one-shot flag and as the
interactive inline suffix, including the parsing limitation.

Evidence (`README.md`):
- Section 3.1 (one-shot mode) gained example 7: `python -m customer_search.cli "carlos"
  --domain empresa.es`, plus a note that the flag is optional and has no effect when
  omitted/blank (A-13).
- Section 3.2 (interactive mode) gained a bullet describing the startup `--domain`
  default and the per-line inline `--domain <value>` override, with an explicit "Limitación
  conocida" sentence stating that a search term literally containing `--domain` preceded
  by a space will be misread as the filter suffix, with no escape/quoting mechanism.

This covers both forms the human decision asked for and the parsing limitation.

## Resolution Summary

| Finding | Severity | Human Decision | Status |
|---|---|---|---|
| RF-01 | SHOULD FIX | ACCEPTED | RESOLVED |
| RF-02 | OPTIONAL | ACCEPTED | RESOLVED |
| RF-03 | OPTIONAL | ACCEPTED | RESOLVED |
| RF-04 | OPTIONAL | ACCEPTED | RESOLVED |

## New Regressions

**None found.** All four fixes are documentation/requirements-text edits only:
- No file under `src/` or `tests/` was modified in this fix cycle.
- No requirement/spec semantics changed (REQUIREMENTS.md's normative text for FR-11 is
  unchanged in substance — the duplicate was removed, not the requirement).
- No test was weakened, skipped, or deleted; the full suite count is unchanged at 81
  passed, lint clean, repo-contract clean, matching the pre-fix baseline.
- Traceability and README changes only add detail (test names, usage examples); they do
  not alter any behavior claim.

No new MUST FIX, SHOULD FIX, or OPTIONAL items were introduced by this fix cycle.

## Re-Reviewer Recommendation
[x] READY FOR HUMAN RE-REVIEW

[ ] NOT READY

[ ] READY AFTER MUST FIX

This recommendation is not a merge approval. All four ACCEPTED findings are RESOLVED, no
regressions were introduced, and the full verification suite remains green.