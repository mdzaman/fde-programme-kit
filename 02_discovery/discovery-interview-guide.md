# Discovery interview guide (45–60 minutes per stakeholder)

Goal: leave with one workflow, one KPI with a measured baseline, the data-access route and the risks.

## Before
- Read the org chart and any process documents. Write three hypotheses you want to disprove.
- Book the decision owner, two daily users and the data owner separately.

## Questions
1. Walk me through the last time you did this task, step by step. (Observe; do not ask for the ideal.)
2. Where do you wait, retype or copy between systems?
3. Which step would you never let a machine do, and why?
4. How do you know the result is right today? Who checks it?
5. How long does it take, measured how? Can we time five real cases this week?
6. Which systems hold the data? Who owns each? How do we get read-only access?
7. What would make this project fail even if the technology works?
8. If this worked, what would you stop doing, and what would you do instead?

## Technical decomposition (after the interviews)
Fill `technical-decomposition-worksheet.md`: break the fuzzy goal into steps, each step into data,
decision and action, then mark which steps are automate, assist or keep human.

## Red flags
- No measured baseline, only opinions. → Time real cases before scoping.
- Data access "coming soon". → Scope a smaller first step on data you can get now.
- The sponsor is not the decision owner. → Get the decision owner in the room.
- "Make it fully autonomous." → Start at assist; earn autonomy with evals.
