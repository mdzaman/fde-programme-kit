# Independent tasks (4 hours, unseen, open book, no coaching)

The assessor picks one. The learner works alone in a clean clone of fde-day-labs with a real model.

## Task A · Compliance evidence collector
Build an AI employee that collects evidence for ten given framework controls from a folder of documents,
writes features.json and PROGRESS.md, stops for human review on ambiguous evidence, and passes a provided
eval set of 25 cases at 80% or more. Deliver: code, eval report, risk register entry, two-paragraph handoff.

## Task B · Bangla customer-care assistant
Build a retrieval assistant over a provided Bangla FAQ that answers in Bangla or Banglish, hands off when
identity is not verified, masks identifiers and blocks injection. Deliver: code, 30-case eval with Wilson
interval, red-team results using `w4_security/redteam_bn.jsonl`, deployment notes.

## Task C · Legacy integration under failure
Wrap the mock SOAP core service as a read-only MCP tool with token auth, retries and a circuit breaker,
use it from the team graph, and show the system degrading safely when the core service is down.
Deliver: code, tests, a trace of a failure run, a runbook entry.

Pass: working deliverable, evidence the assessor can rerun, and a 30-minute teach-back (see teach-back-guide.md).
