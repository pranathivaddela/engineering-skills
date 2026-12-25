---
name: llm-serving-tradeoffs
description: Choose or improve LLM serving using measured quality, tail latency, and cost per successful task. Use for model routing, caching, hosting, throughput, or replacing repeated prompting with adaptation.
---

# Choose a serving change that pays for itself

## Measure the actual workload

Inspect request traces, deploy and gateway configuration, token and provider charges, model evaluation results, and reliability commitments. Segment by interactive versus background traffic, input and output length, route, concurrency, and bursts. Include cold starts, cache misses, failures, and escalations. With missing production data, label the workload assumptions and give the measurements that could reverse the recommendation.

Time preprocessing, retrieval, queueing, time to first token, token generation rate, tool calls, retries, and end-to-end completion. Separate provider timings from application overhead where telemetry permits. Pair latency with user-visible quality and completion targets. Under realistic load, count how many tasks per second meet correctness and latency targets. Divide attributable costs, including failed attempts and fallbacks, by accepted tasks over the same interval. Include idle and peak capacity, operations, and migration costs when comparing hosting paths.

## Test the intervention matched to the bottleneck

| Evidence | First comparison |
| --- | --- |
| Prompt construction or prefill dominates | Remove redundant input against grounding tests, or measure reuse of stable provider-supported prefixes. Compare cold and warm latency. For application response caching, account for permissions, source freshness, model and prompt versions, and invalidation. |
| Output generation dominates | Bound output to what the application needs and verify truncation handling. Compare smaller models or faster serving on difficult and structured-output slices. Streaming can bring forward the first visible token. Measure time to useful completion as well. |
| Queueing and contention dominate | Replay realistic arrivals to compare interactive and batch separation, concurrency, or batching policies. Measure tail wait and per-class completions during bursts, long requests, and outages. |
| Cost is concentrated in easy cases handled by an expensive model | Route by validated task signals or use a cheap pass with an observable escalation rule. Count wrong low-cost completions, routing overhead, fallbacks, and latency on the full path. Verify the fallback supports the same data boundaries and output contract. Simulate a shared outage or rate limit. Check queue bounds, retry budgets and what users see when both paths fail. |
| A long prompt repeatedly teaches stable behavior | Compare a leaner prompt, schema constraints, and a stronger baseline. Read [adaptation decision](references/adaptation.md) if a small tuned model could replace repeated examples at sustained volume. |

Evaluate factual failures with authoritative evidence in context before selecting a replacement model. Missing or changing facts point to retrieval or a structured lookup. A routing or caching result measured on warm, uniformly short requests only supports that workload.

## Make the decision reversible

Present a side-by-side comparison with quality and latency floors, cost per accepted task, operating assumptions, and the uncertainty that could change the choice. For API versus self-hosted serving, apply license, data handling, hardware, and staffing constraints before comparing commercial rates to infrastructure estimates. Model break-even over realistic utilization and include the team that owns capacity and on-call. Specify rollout observations and a rollback through an existing route or version plus the trigger to use it.

For example, moving a report worker to a larger shared batch increases tokens per second and delays the first useful result for chat traffic during the morning burst. Compare a dedicated background queue under the mixed arrival pattern. Choose by the number of completed reports and chat requests that meet their respective deadlines while preserving quality.
