# Discovery role-plays (25 minutes each, in threes: FDE, client, observer)

The client player reads only their persona. The observer scores with the rubric at the end.
Each persona hides facts the FDE must uncover by asking well.

## 1. The sceptical Chief Risk Officer (bank)
Public brief: "We are interested in AI for credit memos but I need to understand the risks."
Hidden facts: a 2025 vendor pilot leaked test data into a public chatbot; the board now requires CRO sign-off
for any AI touching customer data; she would support a tool that drafts but never decides.
What good looks like: the FDE asks about past incidents, proposes tier-1 assist mode, offers on-prem hosting and
an eval set she co-owns, and asks what evidence would earn her sign-off.

## 2. The data-guarding Head of Credit Administration
Public brief: "My team owns the loan system. Everyone wants our data."
Hidden facts: the core system is SOAP-only; a read replica exists but nobody asked for it; he fears audit findings
if access is broad.
What good looks like: the FDE asks for the minimum fields, read-only access to the replica, a data contract and
logging; offers to show him every query the agent makes.

## 3. The impatient CEO (garment exporter)
Public brief: "Competitors use AI for buyer compliance. I want it live in two weeks."
Hidden facts: the real pain is rejected shipments from late compliance packs; buyer portals have no API;
the QC manager is overloaded and sceptical.
What good looks like: the FDE reframes to one KPI (on-time compliance packs), scopes a two-week assist prototype,
names the non-goals, and brings the QC manager in as the approver.

## 4. The enthusiastic but vague product owner (telco)
Public brief: "We want an AI agent for customer care in Bangla."
Hidden facts: 60% of contacts are three repeat questions; the regulator has allowed an offshore voicebot only
under data restrictions; the knowledge base is two years out of date.
What good looks like: the FDE asks for contact reason data, finds the three questions, flags the knowledge-base
refresh as step zero, and designs data handling for the regulator's conditions.

## Observer rubric (0–2 each, pass 8/12)
| Skill | 0 | 1 | 2 |
|---|---|---|---|
| Asked about the real last case | No | Partly | Walked a real case step by step |
| Found a measurable KPI and baseline | No | KPI only | KPI and how to measure it |
| Uncovered a hidden fact | None | One | Two or more |
| Named non-goals | None | Vague | Explicit and agreed |
| Data access route | Not discussed | Vague | Owner, fields, read-only route |
| Handled risk concerns | Dismissed | Acknowledged | Turned into design choices |
