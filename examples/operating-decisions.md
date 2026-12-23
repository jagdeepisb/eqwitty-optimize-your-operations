# Four operating decisions with a reversal test

These independent exercises use fictional records. All figures are inputs to a decision or outputs of arithmetic. The scenarios do not represent measured customer results.

## 1. Can the archive promise a fifth folio pack?

At 08:00 the supervisor decides how many **complete packs** can leave during a shift. There are six orders. Each pack needs two small sheets and one large sheet. A single qualified technician prepares and scans all sheets and spends six minutes setting up each pack. The shift sheet gives that person 164 net minutes. A different inspector has 80 net minutes and needs 18 per pack. Assume immediate handoffs for the rate calculation. The shift sheet has no detailed start times.

| Minutes per sheet | Small, prepare + scan | Large, prepare + scan |
| --- | ---: | ---: |
| Current | 4 + 3 | 9 + 5 |
| Proposed, after successful validation | 3 + 3 | 8 + 5 |

Under the current rule the technician needs 2 × 7 + 14 + 6 = 34 minutes per pack. Four packs use 136 minutes and leave 28. A fifth needs six extra technician minutes **and** ten extra inspection minutes. The proposal cuts technician time to 31 per pack. Five use 155 minutes, but five inspections need 90. The shift ceiling remains four. Adding time to inspection alone would also leave the current technician ceiling at four.

A signed change at 10:00 makes 90 inspection minutes available starting *next week*. It cannot justify an 08:00 promise for today. Next week the combined change has a five-pack resource ceiling with nine technician minutes and zero inspection minutes to spare. The last inspection may still finish after close. Trace an actual start-to-finish schedule including the first handoff, breaks and shift ends. The evidence supports shadow timing today. It does not support a fifth dated delivery or extra cash until the timetable, customer acceptance and incremental payment are supported.

## 2. Does the release policy clear an eight-point improvement threshold?

A service lead matched four pairs of operating blocks before comparing on-time jobs. The policy was assigned by block. Each arm has 20 due jobs in each pair. All comparison outcomes are known. Eight policy outcomes lack an acceptance timestamp; assume these are unresolved after checking deadlines and open work. Track the same assigned jobs through reconciliation.

| Pair | Comparison on time | Policy on time | Policy unresolved | Difference bounds, percentage points |
| --- | ---: | ---: | ---: | ---: |
| A | 13 | 15 | 2 | +10 to +20 |
| B | 14 | 16 | 1 | +10 to +15 |
| C | 12 | 14 | 2 | +10 to +20 |
| D | 17 | 15 | 3 | −10 to +5 |

The comparison is 56/80 = 70%. Pooling resolved policy jobs gives 60/72 = 83.33%. Giving each pair equal weight instead gives (15/18 + 16/19 + 14/18 + 15/17) / 4 = 83.39%. The complete-case denominators differ even though assigned counts are equal. On the assigned denominator the policy range is 60/80 to 68/80, or 75–85%. The observed gain could be **5–15 percentage points**. Both arm sizes are equal here, so pooling and equal pair weights happen to agree. Four pairs supply four comparisons for block-level inference. Eighty jobs per arm do not give 80 independent assignments.

The owner requires at least eight points. Even with no other barriers, a rollout decision is unresolved. At least three of the eight unresolved outcomes must be on time to reach the threshold: 63/80 − 56/80 = 8.75 points, versus 7.5 with two. Recover timestamp evidence before attributing improvement. Record whether the same dispatcher worked both arms, inspect the adverse fourth pair, and stop if a mandatory service check was skipped. A decision about a wider population needs defensible assignment and uncertainty analysis in addition to these bounds. [Editable inputs](pilot-counts.json)

## 3. Which delivery date prevents a stockout?

A gallery shop has eight event guides at opening on Friday. Five carry Friday's date and expire at close. The other three remain usable throughout the weekend. The supplier can deliver six fresh guides at opening Saturday or opening Sunday. Demand is three, six and four on Friday, Saturday and Sunday. No backorders, substitutes or other receipts. Issue oldest usable guides first.

| Receipt policy | Friday sold / expired / close | Saturday sold / lost / close | Sunday sold / lost / close |
| --- | --- | --- | --- |
| Saturday | 3 / 2 / 3 | 6 / 0 / 3 | 3 / 1 / 0 |
| Sunday | 3 / 2 / 3 | 3 / 3 / 0 | 4 / 0 / 2 |

Across three days the early policy sells 12, loses one and scraps two. The late policy sells 10, loses three and scraps two. Both receive and pay for the same six. Suppose collected receipts are 9 CU per sale, early delivery costs an additional 15 CU, the two guides left Sunday have zero recoverable value after the event, and everything settles by Sunday close. The early delivery gains 18 − 15 = **3 CU**. The purchase invoice cancels in the comparison. If the late policy's two leftovers together can be sold later for net cash above 3 CU, the economic choice can reverse. Show the value date and extra selling costs; do not book a future sale on Sunday. Seek the delivery guarantee and any reliable next-event demand before authorizing a premium.

## 4. Will fewer review requests reduce the supplier payment?

A translator's supplier agreement includes 50 reviews per week. Each **started block of ten extra reviews** costs 190 CU; unused allowance expires weekly. The initiative would cut billable reviews from 74, 67 and 58 to 66, 59 and 50 across three weeks. The forecast assumes identical completed work and quality. Fee = 190 × ceiling(max(0, reviews − 50) / 10).

| Week | Current supplier fee | Proposed supplier fee | Avoided invoice |
| --- | ---: | ---: | ---: |
| 1 | 570 | 380 | 190 |
| 2 | 380 | 190 | 190 |
| 3 | 190 | 0 | 190 |

The supplier settles all three weeks in week 4. Setup of 450 CU is paid at week 0 and the initiative costs 35 CU paid at the end of each of weeks 1–3. Incremental cash balances at weeks 0–4 are **−450, −485, −520, −555, +15 CU**. The largest funding need is 555. If week 3 has 51 proposed reviews instead of 50, the extra block erases 190 of benefit and the ending balance becomes −175. There is no recovery inside the four-week horizon in that case. The owner should check the contract, billed counts and the likelihood of crossing that single boundary before committing.
