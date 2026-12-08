# Security review checklist for an AI employee

Map findings to your institution's framework (for example the Bangladesh Bank Cybersecurity Framework v1.0
control areas) and to OWASP ASI01–ASI10.

## Identity and access
- [ ] SSO for users; roles for create vs approve; four-eyes on approvals
- [ ] Service identities per agent; MCP servers require tokens; tools scoped per agent
## Data
- [ ] Data classes documented; restricted data and CII only on in-country hosting
- [ ] PII masking in outputs and traces (Bangla digits included); content capture off by default
- [ ] Memory writes allow-listed; retrieved documents scanned for injected instructions
## Supply chain
- [ ] Images pinned by digest; dependencies hash-locked; SBOM per release; actions pinned to SHAs
- [ ] Model weights and licences reviewed and recorded
## Runtime
- [ ] Input and output rails; kill switch per agent; turn, cost and rate limits
- [ ] No internet egress for agents on restricted data (network policy)
## Assurance
- [ ] Red-team run (English, Bangla, Banglish) with findings closed
- [ ] Eval gate required in CI; rollback drill done
- [ ] Incident process covers AI incidents; tabletop done
