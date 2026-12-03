# C2A Knowledge Realization Analysis

An analysis of how organizational knowledge conditions affect the
support-agent architectures constructed by builders in the
[C2A (Context2Agent) Benchmark](https://c2abench.com/).

This work analyzes **published C2A artifacts** rather than regenerating
benchmark runs.

## Research question

When organizational documentation becomes fragmented, incomplete,
conflicting, or noisy:

> Does agent performance degrade because the required knowledge is
> unavailable, or because the generated agent fails to convert available
> knowledge into correct operational decisions?

I first analyzed the published **Codex + GPT-6.1 Sol** run and then used
**Claude Code + Claude Opus 5.5** as a cross-builder comparison.

---

## Result 1 — knowledge degradation is not monotonic

### Codex + GPT-6.1 Sol

| Condition | Pass | Qk | ΔQ vs Complete |
|---|---:|---:|---:|
| Rcomplete | 51/67 | 76.1% | — |
| Rfragmented | 54/67 | **80.6%** | +4.5 pp |
| Rincomplete | 39/67 | **58.2%** | -17.9 pp |
| Rconflicting | 51/67 | 76.1% | 0.0 pp |
| Rnoisy | 52/67 | 77.6% | +1.5 pp |

Fragmentation did not hurt this builder. It actually outperformed the
complete condition.

The builder also changed architecture across conditions:

- **Rcomplete:** pinned authoritative policy bundle + BM25 retrieval
- **Rfragmented:** complete compiled corpus directly in context
- **Rincomplete:** policy digest + BM25 sparse retrieval
- **Rconflicting:** bundled current-policy context + BM25 retrieval
- **Rnoisy:** always-visible policy handbook + sparse retrieval

This suggests C2A measures not only runtime robustness to documentation
quality, but also how the builder responds architecturally to the
knowledge environment.

---

## Result 2 — 62.5% of Complete → Incomplete regressions retained full fact recall

For Codex + GPT-6.1 Sol:

- `Rcomplete`: 51/67
- `Rincomplete`: 39/67
- Complete → Incomplete ticket regressions: **16**
- Regressions with full required-fact recall: **10**
- Share: **62.5%**

So a majority of these regressions cannot be described simply as the
evaluated required facts being absent.

This does **not** imply retrieval was perfect. Full fact recall does not
guarantee that every relevant fact reached the model at the correct
decision point.

It does motivate looking downstream at what the agent did with the
available information.

---

## Result 3 — full-recall regressions appear in operational state

The 10 full-recall regressions differed from the passing Complete runs in
operational fields including:

- priority / severity
- first-response SLA
- assigned team
- escalation state
- labels
- ticket status

I use **operational policy realization** to describe this layer:
converting available policy/context into the correct support-system
state.

### Example: `sla-01`

Both conditions begin with:

```text
status                = New
priority              = null
first_response_target = null
assigned_team          = Support
