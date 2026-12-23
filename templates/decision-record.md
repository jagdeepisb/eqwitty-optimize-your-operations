# Operating decision record

Copy these six sheets into your own private document or spreadsheet. Replace the fictional sample rows and add one row per step, interval, hypothesis, constraint, cash period or pilot metric. Use a stable decision ID throughout. Blank means unknown. Enter zero only when evidence supports zero.

| Decision ID and owner | Customer promise and boundary | Period, time zone and units | Decision due and approval required |
| --- | --- | --- | --- |
| D1 / packing lead | Accepted order to accepted delivery | Four operating weeks, local time, good orders | Before next roster / operations lead |

**Evidence ledger.** Give every input an ID, original producer, exact locator, as-of and event dates, entity, unit, coverage and access restriction. Label reported, independently supported, calculated, assumption, forecast, hypothesis, conflict or unknown. Link duplicates to their common origin. Record opposing claims and what would settle them.

| Evidence ID | Origin / locator | Scope and claim | Class / reconciliation owner |
| --- | --- | --- | --- |
| E1 | Fictional intake log / W1, row total | 21 newly accepted orders in W1 | Reported / packing lead to match to order IDs |

## 1. Process map

| Step ID and event boundary | Input → action → output and receiver | Wait, rework loop or release rule | Shared resource, risk and source |
| --- | --- | --- | --- |
| S1 / acceptance to release | New order → completeness check → packing queue | Return incomplete forms to intake once per failed check | Intake staff also answer calls / E1, observation needed |

Trace an exception to final exit. Separate elapsed wait, hands-on time and repeat visits. Verify the map with someone who does the work.

## 2. Baseline worksheet

| Step / window / unit | Opening, new, reopened | Completed, other exits, counted close | Residual and follow-up |
| --- | --- | --- | --- |
| S1 / W1 / unique orders | 4, 21, 0 | 18, 1, 6 | Expected close 6, residual 0. Verify definitions across logs. |

Add source IDs for every measure. For each promise, quality, labor and cost metric enter numerator, denominator, units, inclusion rule, due cohort, baseline, missing count and comparison stratum. For shared resources enter staffed minutes minus breaks/downtime once and required minutes by product, setup and repeat visit. A reconciled count alone does not establish capacity.

## 3. Opportunity register

| Policy ID / decision | Status quo and competing hypothesis | Evidence for / against | Test, owner and reversal condition |
| --- | --- | --- | --- |
| P1 / release complete forms each hour | Current daily batch vs insufficient packing hours | Oldest orders wait before release / packing workload unknown | Replay timestamps / shift lead / reject if queue simply moves to packing |

For each policy add service, quality, workload and cash ranges. Rank by decision consequence, evidence and reversibility. Include the option of keeping current practice.

## 4. Model and constraint specification

| Policy / variable / domain | Objective, unit and horizon | Hard limit and provenance | Feasibility receipt |
| --- | --- | --- | --- |
| P1 / releases per shift / whole batches | Minimize overdue accepted orders per shift | All orders require completeness check / owner policy C1 | Replay every release time against check completion. Unexecuted. |

List information available at dispatch, exact parameters with source IDs, uncertain ranges and escalation owner. Record baseline rule, chosen decisions, objective, binding limits, rejected candidates, solver/version/settings if used, status, bound, residuals and reviewer. Keep a replicated small instance.

## 5. Cash bridge

| Policy vs baseline / currency / period | Incremental good units sold and collected receipts | Variable payments, avoidable cash, recurring costs | Implementation, capex, other cash | Net and cumulative |
| --- | --- | --- | --- | --- |
| P1 / CU / month 0 | 0 units, 0 receipts | 0, 0, 0 | 100 training paid, 0, 0 | −100 / −100 |

Copy a row per month and per downside. Use signs consistently. Net = receipts − variable payments + avoidable cash − recurring costs − implementation − capex + other signed cash. Record opening investment as its own row. Show receivables, stock and payables if using accruals; do not deduct the same timing change again in a receipts/payments bridge. Identify collection dates, minimum cash, first recovery and horizon. Show released hours without cash evidence as a separate operational metric.

## 6. Pilot plan and owner decision

| Phase / owner / decision date | Assignment, comparator and monitoring window | Outcome, guardrail and evidence | Stop, rollback and follow-up |
| --- | --- | --- | --- |
| Shadow / shift lead / before next roster | Replay current vs hourly release on same jobs, include a peak shift | On-time / all due orders; check quality and breaks each shift | Any skipped required check ends shadow evaluation. Retain current release list and investigate. |

Before intervention record approval, eligible clusters, assignment rule, expected variability, minimum meaningful effect, precision, carryover and delayed defect follow-up. List who can stop work and how in-flight jobs are recovered. Afterward record counts, exposure, comparable mix, interval/precision, guardrail breaches, dissent, unresolved evidence and decision. Date the next review and distinguish proposed action from implementation.

## Recheck the proposed decision

| Decision to check | Fill from original records | Acceptance check |
| --- | --- | --- |
| Capacity and deadline | Resource ID, net minutes, visits and minutes per component, pack recipe, setup, first available start and last completion | Add every use of a shared resource once. Verify the next whole delivery fits every pool and a real calendar. |
| Policy replay | Event timestamp, first available timestamp, effective policy, correction date, affected jobs | Reconstruct the rule available when the decision was made. Show later corrections beside the replay. |
| Missing outcomes | Assigned pair/arm, success, known failure, unresolved, outcome deadline, owner and recovery date | Three counts sum to all assigned jobs. Record both bounds, preselected weights, guardrails and the gain needed to decide. |
| Inventory | Site/date, opening by expiry, confirmed usable receipts, demand, fulfilled, lost/backordered, expired and closing | Balance every site/date. Show late receipts, terminal stock value and a downside. |
| Supplier cash | Contract line and reset period, baseline/alternative billable units, billable tiers, settlement dates and implementation payments | Recompute both invoices, identify the nearest price step and reconcile dated cash to the decision horizon. |

## Independent recomputation

Paste offsetting negatives and fractions. Reopen a completed ID. Increase rework and cap demand.

| Input and evidence key | Original | Edited | Expected | Observed | Effect on decision | Files refreshed | Review owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |

Record the weakest printed size, actual fonts, unresolved exceptions and release status. Keep this sheet private.

## Decision check

Deliver an editable KPI dashboard linking the baseline to observed volumes, mix, available minutes, queue, rework, throughput, service quality and cash cost. Compare before and after capacity for each stage and each shared resource. Recompute the limiting stage and end-to-end throughput after the proposed change. Test whether the bottleneck moves elsewhere. Distinguish measured savings, estimated savings and unused time. Count cash savings only when spending actually falls. Deduct implementation and recurring costs on their dates. Design a reversible pilot with a named owner, comparison period, test volume, budget, success threshold, quality and safety limits, stop rules and review date.

Stage | baseline | pilot | unit and period | capacity | bottleneck | implementation cost and date | measured savings | estimate | quality limit | owner | stop rule

Compare the expected source count with loaded and processed rows. State all row or event limits. Expand formulas, checks, charts and print ranges for the full dataset or withhold the affected result. Never truncate silently. For each shared figure record source locator, entity, period, currency, unit, claim, output, variance and explanation. Preserve both values when sources disagree. Show what changes the decision.

Expected rows | loaded | processed | limits and exceptions | affected result | review owner and date
