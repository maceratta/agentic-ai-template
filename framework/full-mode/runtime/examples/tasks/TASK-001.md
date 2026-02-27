# Add model inference caching layer

Objective: reduce p95 latency and inference cost for repeated prompts without harming answer quality.

## Constraints
- No change to external API contract.
- Must support cache invalidation by model/version.
- Must include observability for hit/miss ratio.

## Acceptance
- p95 latency improvement >= 25% on repeated queries.
- No regression in correctness eval suite.
- Cache safety tests pass (stale key, invalidation, concurrent access).

```json
{
  "title": "Add model inference caching layer",
  "objective": "Reduce p95 latency and cost for repeated prompts.",
  "constraints": [
    "No external API contract changes",
    "Cache invalidation by model/version",
    "Observability: hit/miss and stale reads"
  ],
  "acceptance_criteria": [
    "p95 latency improvement >= 25% on repeated queries",
    "No regression in correctness eval suite",
    "Cache safety tests pass"
  ]
}
```
