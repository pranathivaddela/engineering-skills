---
name: agent-action-design
description: Design or review product agents that call tools and may change application state. Use for workflow boundaries, guarded write actions, recovery, and agent trajectory evaluation.
---

# Design bounded agent actions

## Decide where model planning earns its cost

Inspect actual requests, orchestration, tool schemas, auth checks, retry behavior, and operational traces. Mark which next steps depend on information discovered during the run. Keep a fixed workflow where trusted application state determines the steps. Give the model a choice where material ambiguity remains, such as selecting a lookup for a newly discovered document type. Measure the benefit on those cases against the simpler workflow.

For each tool, identify the caller and resource scope, reads and effects, runtime preconditions, outcome signal, retry semantics, and owner. Prefer domain actions with validated inputs and explicit outcomes. Reject or clarify ambiguous targets before mutation. Treat model output, retrieved content, and tool results as untrusted inputs to the executor. Derive permissions from the authenticated principal and application policy. A model can propose the action and arguments. The executor validates current state, authorization, and whether confirmation is required. When required, bind confirmation to the action, exact arguments, principal, and relevant state or expiry, then check those conditions at execution.

## Make retries safe and stopping observable

- Record write intent durably with a stable operation ID before execution. Reuse that ID across retries and resume. Compare the longest possible delay, including suspended runs, with the provider’s deduplication window. After expiry, require definitive reconciliation before resending. Test a restart just beyond expiry. Use destination idempotency, a conditional write, or reconciliation against authoritative state. A timeout after dispatch creates an unknown outcome. An empty lookup during an in-flight write cannot establish failure. Recheck current permissions before resuming a write. If the destination cannot support safe replay or reliable reconciliation, stop automatic write retries and surface the intent for resolution.
- Persist progress where a run can resume, and budget calls, elapsed time, spending, and retry attempts in the executor. Detect repeated no-progress actions. Define what counts as completed, awaiting confirmation, blocked, or partially applied. Verify completion from tool or application state and report confirmed side effects on partial failure. Keep authorization and pending writes in durable application state when conversation history is compacted.
- Keep independent reads parallel when useful. Serialize or coordinate writes with ordering or shared invariants. Define how a later failure affects earlier effects, including compensation only where the destination supports it and policy permits it.

## Evaluate effects in a controlled environment

Replay sanitized requests and tool responses against a sandbox or fakes. Assert allowed final state and effect counts while accepting equivalent valid paths. Test ambiguity, denied permissions, changed state between approval and execution, duplicate delivery, restart after dispatch, a timeout after a committed write, and budget exhaustion. Trace proposed actions, authorization outcomes, operation IDs, returned evidence, recovery, and cost without retaining secrets. Compare task completion, unsafe or unnecessary effects, intervention rate, and cost per completed task with the simpler path. Name the owner of the write control and the signal that would pause it.

For example, an office logistics agent can draft a reschedule using live carrier availability. When a confirmation covers Tuesday at 14:00 and that slot expires, the executor requires a new confirmation for another slot. If the carrier times out after dispatch, the agent reconciles the original operation before considering another request.
