# Change Request 
 
Change ID: CR-001 
 
## Goal 
Allow the domain filter to work in the Interactive Session. Today it only works in one-shot/command mode (`python -m customer_search.cli --domain empresa.com`).
In the interactive session, the filter is applied per search term, not fixed for the whole session: a line entered at the `"Buscar cliente: "` prompt may end with an inline `--domain <value>` suffix (e.g., `ana --domain empresa.com`), which filters that single search. If the session was started with `--domain` and a line has no inline suffix, that startup value is used as the session's default filter for that line; an inline suffix on a line overrides the default for that line only.
 
## Requirements Covered 
- FR-16: optional email-domain filter
- FR-11: interactive session uses the existing search logic
- SR-15, VR-05 [FR-16, A-13]: the comparison and blank/omitted-domain rules the interactive session must reuse unchanged.
- AC-20 [FR-16]:  the domain-filter acceptance criterion; currently verified only for one-shot/command mode (`tests/test_cli.py`, `tests/test_search_service.py`), not for the interactive session.
- AC-16 [FR-11, FR-16]: the interactive prompt/search cycle
 
## Constraints 
- Follow AGENTS.md. 
- Use REQUIREMENTS.md and SPEC.md as the source of truth. 
- Preserve architecture boundaries. 
- Do not weaken existing tests. 
 
## Verification 
- Acceptance: inside the interactive session, a line ending in `--domain <value>` (e.g., `ana --domain empresa.com`) is parsed into search term `ana` and domain `empresa.com`; only that search is filtered, with the same semantics as one-shot mode (case/diacritic-insensitive "ends with", per SR-15).
- Acceptance: a line with its own inline `--domain <value>` suffix overrides the session's default filter for that line only; subsequent lines without a suffix keep using the session default.
- Regression: `python -m customer_search.cli` (no `--domain`, no query) keeps the interactive session's current behavior unchanged — lines without an inline `--domain` suffix run unfiltered, exactly as today.
- Regression: a line containing the literal text `--domain` as part of an otherwise legitimate search term it did not intend as a flag is out of scope for this CR (no quoting/escaping mechanism is introduced); document this limitation rather than silently mis-parsing it.
- Blank/omitted domain (inline or at startup) is treated as "no filter applied," never as an error (VR-05, A-13), consistent with one-shot mode.
- One-shot mode (`python -m customer_search.cli "<query>" --domain <value>`) keeps its current behavior unchanged (FR-15, AC-14).
- New/updated tests:
  - `tests/test_session.py`: a line with an inline `--domain <value>` suffix calls `SearchService.search()` with the term and domain split out; a line without the suffix but with a session default calls it with that default; a line without the suffix and no session default calls it with `domain=None` (unchanged behavior).
  - `tests/test_cli.py`: `main()` called without a query but with `--domain` constructs `InteractiveSession` with that value as its default domain.
- Commands: `pytest tests/test_session.py tests/test_cli.py -v`, then the full suite via the exact commands in README.md (`pytest -v`), `ruff check .`, and `./scripts/verify_repo.sh`.
- Documentation: after implementation, add the missing FR-16 row to `docs/Traceability.md` and extend the FR-11 row to reference the new domain-aware interactive tests.
 
## Human Approval 
Approved to implement: YES  
Approved by: Jose Murcia 
Date: 06/12/26