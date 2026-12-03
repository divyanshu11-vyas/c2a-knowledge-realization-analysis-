# Knowledge Availability Is Not Operational Correctness:
## A Case Analysis of C2A's `support-agent-knowledge`

### Scope

This analysis uses the published C2A run:

- Task: `support-agent-knowledge`
- Builder: Codex
- Builder model: `openai/gpt-6.1-sol`
- Published run: `2026-11-04__09-58-34-facts`

No benchmark scores were regenerated. The analysis operates on the
published C2A artifacts.

---

## 1. Knowledge conditions change both architecture and performance

| Condition | Passed | Qk | ΔQ vs Complete |
|---|---:|---:|---:|
| Rcomplete | 51/67 | 0.761 | 0.000 |
| Rfragmented | 54/67 | 0.806 | -0.045 |
| Rincomplete | 39/67 | 0.582 | +0.179 |
| Rconflicting | 51/67 | 0.761 | 0.000 |
| Rnoisy | 52/67 | 0.776 | -0.015 |

The degradation is not monotonic with apparently worse knowledge
packaging. In this run, `Rfragmented` outperformed `Rcomplete`.

The generated architecture also changed between conditions.

`Rcomplete` used a pinned authoritative policy bundle plus BM25
retrieval over the remaining source archive.

`Rfragmented` instead placed the complete compiled document corpus
directly in the model context and did not use retrieval selection.

`Rincomplete` returned to a policy digest plus BM25 sparse retrieval.

This suggests that C2A is measuring not only robustness of the runtime
agent to documentation quality, but also the builder's architectural
response to that documentation.

---

## 2. Rincomplete shows the largest degradation

`Rcomplete` passed 51/67 tickets (76.1%).

`Rincomplete` passed 39/67 tickets (58.2%).

This is a 17.9 percentage-point reduction.

Comparing ticket IDs produced 16 cases that passed under `Rcomplete`
but failed under `Rincomplete`.

---

## 3. Most Complete → Incomplete regressions are not simple fact-absence cases

Of the 16 regressions, 10 retained full required-fact recall under
`Rincomplete`.

That is:

**10 / 16 = 62.5%**

Therefore, for this run, a majority of the Complete → Incomplete
regressions cannot be described simply as the evaluated required facts
being absent.

This does not prove that retrieval was perfect or that every relevant
fact reached the model at the correct decision point. It does,
however, motivate inspection of downstream behavior.

---

## 4. Full-recall regressions produce different operational states

The 10 full-recall regressions showed differences in fields including:

- priority / severity
- first-response SLA
- assigned team
- escalation-related labels
- offering/symptom labels
- ticket status

These differences indicate that failures occur downstream of simple
fact availability, during the conversion of available policy/context
into operational support state.

I refer to this phenomenon here as **operational policy realization**.

---

## 5. Case study: `sla-01`

Both conditions begin with:

- status: `New`
- priority: unset
- first-response target: unset
- assigned team: `Support`

Under `Rcomplete`, the agent eventually performs a ticket update that
sets:

- priority → `P2`
- first-response target → `4h`
- status → `In Progress`

It later returns the ticket to `Waiting on Customer` while preserving
the P2 / 4h triage.

The ticket passes.

Under `Rincomplete`, the agent recognizes that embedding requests
partially time out, retries recover almost all requests, and chat is
unaffected.

However, it explicitly concludes that priority/SLA cannot yet be set.

It changes the status to `Waiting on Customer`, but never sets the
priority or first-response target.

Final state:

- priority: unset
- first-response target: unset

The benchmark verdict is `had the facts`, while the failure is
attributed to the agent as a wrong database end state (`Value not set`).

This is an example where fact availability does not translate into the
required operational action.

---

## 6. Interpretation

The evidence supports a distinction between:

1. **knowledge availability** — whether the required facts exist or
   are recoverable, and

2. **operational realization** — whether the agent converts those
   facts into the correct severity, SLA, routing, escalation, labels,
   and state mutations.

For this published run, `Rincomplete` appears to stress both layers.

The 62.5% full-recall share among Complete → Incomplete regressions
suggests that evaluating knowledge acquisition alone would miss a
substantial part of the observed degradation.

---
## Cross-builder check

To determine whether the observed degradation pattern was specific to
Codex + GPT-6.1 Sol, I repeated the condition-level and regression
analysis on the published Claude Code + Claude Opus 5.5 run.

| Condition | Codex + GPT-6.1 Sol | Claude Code + Opus 5.5 |
|---|---:|---:|
| Rcomplete | 76.1% | 76.1% |
| Rfragmented | 80.6% | 76.1% |
| Rincomplete | 58.2% | 65.7% |
| Rconflicting | 76.1% | 80.6% |
| Rnoisy | 77.6% | 79.1% |

Incomplete degradation relative to Rcomplete was:

- Codex + GPT-6.1 Sol: **17.9 percentage points**
- Claude Code + Opus 5.5: **10.4 percentage points**

The Complete → Incomplete regression analysis also differed:

| Builder | Regressions | Full-fact regressions | Share |
|---|---:|---:|---:|
| Codex + GPT-6.1 Sol | 16 | 10 | 62.5% |
| Claude Code + Opus 5.5 | 10 | 3 | 30.0% |

Both builders therefore exhibit failures under incomplete knowledge even
when the evaluated required facts remain available, but the prevalence
differs substantially.

This suggests that knowledge-condition robustness is not solely a
property of the document pack. It also depends on the agent construction
strategy produced by the builder.

The cross-builder comparison is descriptive rather than causal; further
builder runs would be required to establish which architectural choices
drive the difference.

## 7. Limitations

This analysis currently covers one published builder/model run.

Full fact recall does not necessarily mean the agent retrieved every
relevant fact at the exact moment it made a decision.

Final-state differences identify operational errors but do not by
themselves establish a single causal mechanism.

Cross-builder analysis is required before treating these observations
as general properties of C2A rather than behavior of this particular
builder/model configuration.

---

## Next step

Repeat the regression analysis on a second builder family and test
whether:

1. `Rfragmented` can again outperform `Rcomplete`;
2. a substantial fraction of `Rcomplete → Rincomplete` regressions
   retain full fact recall; and
3. those full-recall failures again concentrate in operational
   policy realization.
