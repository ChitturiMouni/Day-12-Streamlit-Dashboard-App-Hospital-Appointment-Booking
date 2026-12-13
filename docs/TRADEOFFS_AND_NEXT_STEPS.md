# Trade-offs, limitations, and next improvements

## Trade-offs
- Streamlit enables fast development and interactive filtering, but offers less control over complex frontend behavior than a custom web application.
- CSV storage is portable and simple, but lacks transactions, concurrent-write safety, and database access controls.
- Pre-aggregated charts are easy to understand, but very large datasets may require database-side aggregation.
- Synthetic data protects privacy in a demo, but cannot establish real operational or financial performance.

## Limitations
- No authentication, role-based access, or patient-level privacy controls are implemented.
- Revenue is an illustrative sum of completed appointment fees; it is not reconciled against payments, refunds, insurance, or accounting records.
- The sample dataset is synthetic and may not represent actual hospital booking patterns.
- The lightweight security scan checks a few risky code patterns and is not a penetration test or comprehensive security review.

## What to improve next
1. Replace CSV with a managed relational database and parameterized queries.
2. Add authentication, role-based authorization, audit logs, and privacy-safe data handling.
3. Add data freshness indicators, monitoring, structured logs, and error reporting.
4. Add date-boundary, malformed-file, empty-filter, and large-dataset performance tests.
5. Validate revenue definitions with finance stakeholders and reconcile against payment data.
6. Deploy behind HTTPS with secrets managed outside source control and a documented backup strategy.
