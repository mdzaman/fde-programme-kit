# Model validation pack (one per AI employee, before production)

Purpose: give Risk and the board the evidence that the AI employee does what it claims, within limits.

1. **Use and scope**: business purpose, users, decisions supported (never automated credit decisions), risk tier.
2. **Data**: sources, data classes (PDPO), hosting decision, retention, consent basis.
3. **Model and harness**: model versions by digest, gateway routing, harness settings, tools and their access level.
4. **Performance**: eval set description (size, languages, how labelled), pass rate with 95% interval,
   results by subgroup (Bangla vs English, product, branch), judge calibration (kappa).
5. **Robustness**: red-team results (OWASP ASI01–ASI10), failure behaviour when tools are down.
6. **Human oversight**: approval points, approver roles, override rate in the pilot.
7. **Monitoring**: SLOs, alerts, drift checks, weekly eval cadence, rollback trigger.
8. **Limitations**: known failure modes and what users are told.
9. **Change control**: what counts as a release (model, prompt, skill, tool) and re-validation rules.
10. **Sign-off**: business owner, CRO or delegate, CISO, date, next review date.
