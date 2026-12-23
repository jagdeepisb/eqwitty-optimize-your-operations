# Select and check a policy

Work in one observation window. Record the policy currently in use before considering a new one. The examples below use fictional inputs. Enter each candidate, its objective and its tightest constraint in the [model and opportunity worksheets](templates/decision-record.md).

## Who should do which job?

A repair desk must assign one whole job per technician. Job A/B takes Kim 2/5 hours and Lee 4/3 hours. Both are qualified and each has five hours. Let x[i,j] be binary. Each column sums to one, each row to one, and the row's time cannot exceed qualified hours. Minimize total labor hours. Both permutations fit. Kim A and Lee B take five hours versus nine for the reverse. This objective measures hours. It does not imply a payroll reduction. If both jobs require the same six-hour shift and only one person holds both certifications, replay that person's calendar before promising either job. For divisible work use continuous amounts only when splitting is genuinely feasible and handoff time is priced.

## In what order should jobs start?

One press starts clean. A takes three minutes, B takes four. Switching A→B takes five minutes and B→A takes one. No initial setup, preemption or overlap. With both jobs available at time zero, the two possible finish times are 12 and 8 minutes. An eight-minute slot forces B then A. If A has a four-minute deadline, neither sequence meets both limits. Record the first broken constraint in each sequence. For larger instances model start times, sequence and release time explicitly. A shorter total finish time can worsen lateness for a particular customer.

## Which route can the team promise?

A service van starts and ends at D. Symmetric travel times D–A = 2, D–B = 4, A–B = 3 minutes. Each visit takes two minutes. A must start by minute 3, B by minute 8. Depart at zero. D–A–B–D starts visits at 2 and 7, returns at 13. The reverse starts B at 4 and A at 9, missing A's window. Equal distance does not imply equal feasibility. For many stops, replay a connected tour including wait, service, breaks, loading, returns and depot close. A low-cost collection of disconnected arcs cannot be dispatched.

## When to replenish or buy once?

For continuous review, inventory position = on hand + confirmed on order − backorders. Trigger at or below the agreed reorder point. For fixed lead time of three days and demand four/day, mean lead-time demand is 12 units. A two-unit buffer gives a trigger of 14. With 9 on hand, 8 on order and 1 backordered, position is 16. Check arrival date of the open PO separately: position alone hides near-term stockouts. Periodic review must also cover the review interval. Choose the buffer and lot from demand/lead-time history, service requirement, cash ceiling, spoilage and MOQ. If stockouts hide demand, observed sales underestimate requirements.

For a single selling period with no replenishment, compare discrete buys using underage cost × shortage + overage cost × leftovers. At demand 2 or 6 with equal probabilities, shortage costs 3 per unit and leftover stock costs 1. Buys of 2, 4 and 6 have expected losses 6, 4 and 2. Buy 6 among these choices only if cash and storage permit. With at most 4 units of storage the best feasible buy is 4. Cost of shortage must reflect lost contribution or contractual loss under the stated policy. Do not charge full lost revenue and lost contribution together.

## Can a queue estimate support the promise?

At a stable intake of six jobs/hour and a mean total residence of 30 minutes, mean jobs in the system should be about three. Independently integrate open jobs over elapsed time and divide by window length. Compare equal populations and investigate carry-in/out before trusting the match. With ten arrivals and eight possible completions per hour a persistent FCFS queue grows by at least two/hour if all work is admitted and no one leaves. A steady-state wait quotation would be misleading. If arrivals bunch or service classes differ, use the event log or a justified simulation.

## Does changing a rule improve service under variability?

In a single-server, nonpreemptive FIFO replay, start = max(arrival, previous finish). Three jobs arrive at 0, 1 and 4 minutes with durations 3, 2 and 1. Starts are 0, 3, 5. Waits are 0, 2, 1. A proposed priority rule can reorder only jobs already waiting at dispatch. Replay simultaneous events with a declared order. Validate the current rule against the held-out baseline before drawing a policy comparison. For stochastic simulation, preserve correlations and peaks, use paired random streams across policies, multiple independent replications and uncertainty intervals across replications. If validation misses tail waits, restrict conclusions to diagnostics.

## How much to commit before demand is known?

A team reserves 1 or 2 whole slots before demand is revealed. Demand is 1 or 2 slots. A sale contributes 7, a reserved slot costs 4 whether used or idle. Payoff = 7 × min(demand, slots) − 4 × slots. One slot yields 3 in both states. Two yield −1 or 6. With no trusted probabilities, maximizing the worst case selects one. If the high state probability is p, two beats one in expected value only for p > 4/7. At equality either maximizes expected value. Show the payoff table to the owner and agree whether downside protection or expected contribution is the actual objective. A different reservation in each state assumes information unavailable at decision time.

## When to stop

When required hours exceed authorized hours, a sum-of-hours bound proves infeasibility even without scheduling. Sufficient aggregate hours do not prove a schedule exists. When maximizing units has positive value and no upper bound on a feasible production variable, the formulation is unbounded. A time limit may yield a feasible incumbent or no answer. Save objective direction, incumbent/bound, termination, replay and unresolved assumptions. Use exact enumeration only for the stated search space.

## Move from a small model to a decision

Use the [four worked decisions](examples/operating-decisions.md) for shared labor, matched-block pilots, perishable stock and nonlinear supplier billing. In each, retain the best competing policy, compare both under the same information, and name the smallest input change that reverses the decision.

For a production or distribution network, draw a dated row for each site. Opening units plus usable inbound receipts must cover local service, outbound dispatch and closing stock after shrinkage. For each lane list transit duration, earliest departure, units per load, loading time and capacity. A shipment can arrive too late even if the totals across all sites balance. Compare a direct shipment with one through a hub, including any additional handling and lost availability. Reconcile physical units before translating a shorter route to an invoice reduction.

For demand ranges without trusted probabilities, test complete jointly plausible states. Keep a precommitted quantity fixed across states, then apply only actions actually available after observing demand. A best-case contribution and a worst-case time from incompatible states do not constitute a feasible policy. If one state misses a hard promise, preserve the failure until the owner supplies a feasible alternative.

## Reproduce a matched-pair result offline

Copy the [example counts](examples/pilot-counts.json) to a private file. Each triplet is **on time, known late, unresolved**, in that order, summing to all assigned jobs. Supply a distinct pair ID, both arms and a prespecified whole percentage-point hurdle. Run `python tools/pilot_bounds.py examples/pilot-counts.json` from the repository root, substituting your file path. The [calculator](tools/pilot_bounds.py) reads the file and writes exact fractions to standard output. The example yields 5–15 points and an unresolved eight-point decision. Zero assigned jobs has no rate. Different pair sizes retain equal pair weights. For a customer-weighted decision calculate each pooled arm on the appropriate job population. Use a different analysis for continuous outcomes, unpaired observations, population inference or allocation with interference.
