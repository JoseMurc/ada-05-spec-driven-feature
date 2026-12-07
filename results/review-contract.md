# Review Contract 
 
## Change 
CR-001 
 
## Requirements / Acceptance Criteria 
- FR-16
- FR-11 
- SR-15, VR-05 [FR-16, A-13]
- AC-20 [FR-16]
- AC-16 [FR-11, FR-16]
 
## Architecture Constraints 
- Expected dependency flow: 
- Business-rule location: 
- Protected boundaries: 
 
## Review Rules 
- Verify requirement coverage. 
- Verify every called API/dependency exists. 
- Check architecture boundaries. 
- Inspect tests for masking / false confidence. 
- Check regression behavior. 
- Identify unnecessary technical debt. 
- Cite evidence for every finding. 
 
## Severity 
MUST FIX: 
Requirement violation, regression, security/integrity risk, 
hallucinated API/dependency, broken architecture constraint, 
or defect that makes the change unsafe to approve. 
 
SHOULD FIX: 
Significant maintainability, coverage, design, or clarity issue 
that does not block the requested behavior. 
 
OPTIONAL: 
Non-blocking improvement outside the minimum acceptance threshold. 