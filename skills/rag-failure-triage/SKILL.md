---
name: rag-failure-triage
description: Diagnose missing evidence, stale answers, and bad citations in retrieval-augmented generation. Use when changing indexing, retrieval, context assembly, or grounding behavior.
---

# Diagnose failures in retrieval-augmented generation

## Follow one failed answer to the source

Use the application's normal entry point and an existing trace or a sanitized replay. Record the query, caller scope, requested effective date, corpus revision, and model, prompt, and index versions. Find the authoritative evidence that caller was entitled to see at that time. Include queries with no authorized answer and small changes that should alter the answer, such as a region, product code, or effective date.

Trace the exact evidence through source ingestion, candidate retrieval, reranking and filters, the final serialized model input, and the answer's cited spans. Record document identity and revision at each stage. Before adjusting search, replay with the known authorized evidence in the existing prompt and a bounded token budget. Preserve the other settings and repeat borderline cases. For contradictory versions, also replay with both sources and the intended precedence rule. That distinguishes finding an answer from applying the authority rule under realistic context.

| Evidence from the replay | Smallest change to test |
| --- | --- |
| The authority lacks the needed fact, or cannot return it to this caller | Clarify scope, abstain, or route to an authoritative system. Use a scoped structured lookup for exact values and aggregations. |
| The source has the fact and the searchable revision lacks it | Fix ingestion, parser loss, chunk boundaries, version publication, or refresh. Check headers, tables, and the effective date as well as the text. |
| Indexed evidence misses the candidate pool | Compare current search with an exact or lexical baseline for identifiers and dense search for paraphrases. Check whether query rewriting dropped a qualifier. For vector misses, compare approximate search with exact search over the same eligible corpus before replacing embeddings. |
| Evidence is retrieved and then lost | Check rank cutoff, reranking, duplicate chunks, and token packing. Test neighbors or parent sections when rules and exceptions are split. Compare retention at the same actual input budget. |
| The right evidence reaches the model and the answer is unsupported | Test clearer precedence, citation, and abstention instructions, and inspect the serialized prompt. If the authorized-evidence replay still fails, compare a capable model or a deterministic rule for the failing operation. |

Treat any occurrence of out-of-scope evidence in context, cache, or citations as an access-control defect. Enforce eligible sources at retrieval and at document or citation access using application permissions. For cached answers, bind reuse to the tenant, effective permissions, region, as-of time, and applicable corpus and policy versions. Recheck access on cache hits and replay a warm cache across a scope change. Verify that revocation and deletion reach searchable revisions and cached responses within the expected window. Keep identifiers and stage outcomes in traces where document content cannot be retained.

## Verify the proposed fix

- Pair candidate and baseline on the same corpus snapshot, caller scope, and query cases. Measure required-evidence coverage in candidates and in the final prompt, support and coverage of material claims by cited spans, citation authority and effective date even when revisions have identical wording, correct and incorrect abstentions, and end-to-end latency and cost. Report denominators for critical slices.
- Calculate additional index size, refresh or rebuild time, retrieval calls, and prompt tokens for the change. When an index needs rebuilding, measure dual-serving or cutover needs and verify a versioned rollback that preserves access and deletion rules.
- Report the failing stage, the controlled replay that isolated it, the smallest verified change, and remaining failure slices. Identify who owns the affected source, index, or answer behavior when a follow-up crosses components.

For example, a warehouse assistant cites yesterday's general dock policy for a shipment covered by a local same-day exception. If both policy sources were retrieved and only the general policy was serialized, compare revised packing at a fixed token budget. Verify the assistant still uses the general policy when the local exception is expired or outside the caller's scope.
