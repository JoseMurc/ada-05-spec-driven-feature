# PR Evidence 

## Change 
Change ID: CR-001
PR / Branch: ada09/cr-001 
Base commit: 3e6c6ea (Merge pull request #5 from JoseMurc/ada08-baseline)
Final commit: b18d30d ("fix: address ADA-09 review findings")

## Requirements / Acceptance Criteria 
- FR-16 (optional email-domain filter, now also for the interactive session)
- FR-11 (interactive session reuses the existing search logic, FR-01 through FR-10)
- SR-15, VR-05 [FR-16, A-13] (domain comparison / blank-or-omitted-domain rule, reused unchanged)
- AC-20 [FR-16] (domain-filter acceptance criterion, extended to interactive mode)
- AC-16 [FR-11, FR-16] (interactive prompt/search cycle with inline domain filter)

## Implementation 
Coder report: results/coder-report.md
Files changed:
- `src/customer_search/session.py` - `DOMAIN_FLAG`, `_parse_inline_domain`, `default_domain` constructor parameter, domain-aware `handle_input`
- `src/customer_search/cli.py` - passes `default_domain=args.domain` to `InteractiveSession`
- `tests/test_session.py` - 7 new CR-001 tests + spy fixture update
- `tests/test_cli.py` - 2 new CR-001 tests + spy fixture update
- `docs/Traceability.md` - added FR-16 row; later replaced the row's generic "(dominio)" note with explicit test names (ADA-09 fix cycle)
- `REQUIREMENTS.md` - removed duplicated FR-11 text and duplicated "## Assumptions" heading (ADA-09 fix cycle)
- `ARCHITECTURE.md` - documented `default_domain` in the `InteractiveSession` interface and the interactive-mode data flow (ADA-09 fix cycle)
- `README.md` - documented the `--domain` flag (one-shot and interactive inline suffix) and its parsing limitation (ADA-09 fix cycle)
Commits:
- `f8a55ee` - feat: implement CR-001
- `ca5a907` - Feat: add reviewer report and delete duplicate coder-report
- `b18d30d`  fix: address ADA-09 review findings (RF-01 through RF-04)

## Verification 
Verification command: `./scripts/verify_repo.sh` (runs `pytest -v`, `ruff check .`, `scripts/check_repo_contract.py`), per AGENTS.md
Final result: PASS
Tests: 81 passed, 0 failed (full suite, including 9 new CR-001 tests)
Lint: `ruff check .` → All checks passed!
Security / repo checks: `scripts/check_repo_contract.py` → REPO_CONTRACT: PASS; NFR-02/NFR-03 (auth, TLS, audit log, rate limiting) remain explicitly out of scope per C-05

## Independent Review 
Review report: results/review-report.md
MUST FIX found: 0
SHOULD FIX found: 2 (RF-01, RF-02)
OPTIONAL found: 2 (RF-03, RF-04)

## Human Decisions 
Accepted: 4 (RF-01, RF-02, RF-03, RF-04)
Modified: None
Rejected: None
Deferred: None

## Re-review 
Resolved: 4 (RF-01, RF-02, RF-03, RF-04) 
Partially resolved: None
Not resolved: None
New MUST FIX: None

## Traceability 
| Requirement / AC | Task / Change | Code | Test | Review Finding |
|---|---|---|---|---|
| FR-16, SR-15, VR-05, A-13, AC-20 | T-08, CR-001 | `src/customer_search/search_service.py`, `src/customer_search/cli.py`, `src/customer_search/session.py` | `tests/test_search_service.py` (`test_ac20_domain_filter_restricts_results`, `test_ac20_domain_filter_case_and_diacritic_insensitive`, `test_ac20_domain_filter_omitted_or_blank_keeps_previous_behavior`, `test_ac20_domain_filter_no_results_when_no_match_has_domain`); `tests/test_cli.py`; `tests/test_session.py` (7 `test_cr001_*` tests) | RF-03 (resolved) |
| FR-11, AC-16 | CR-001 | `src/customer_search/session.py`, `src/customer_search/cli.py` | `tests/test_session.py`, `tests/test_cli.py` | RF-01 (resolved) |
| Architecture docs (InteractiveSession contract, data flow) | CR-001 | `ARCHITECTURE.md` | N/A (documentation) | RF-02 (resolved) |
| README usage docs for `--domain` | CR-001 | `README.md` | N/A (documentation) | RF-04 (resolved) |

## Remaining Risks / Technical Debt
- No quoting/escaping mechanism exists for a search term that legitimately contains the literal text `" --domain"`; such text is parsed as the domain-filter suffix instead of being searched literally. This is explicitly out of scope for CR-001 and is documented as a known limitation in `README.md` and `results/coder-report.md`.
- Minor residual documentation polish (not a finding, noted in `results/re-review-report.md`): `ARCHITECTURE.md`'s Data Flow step 2 does not explicitly mention that `default_domain=args.domain` is passed at `InteractiveSession` construction time; the behavior itself is documented at the point it is used (step 6) and in the Interfaces section.
- NFR-02 and NFR-03 (authentication, TLS, audit log, rate limiting) remain out of scope per C-05, unchanged by this CR.

## Final Human Decision 
[ ] NOT READY 

[X] READY FOR HUMAN MERGE 

Approved by: Jose Murcia
Date: 06/12/2026