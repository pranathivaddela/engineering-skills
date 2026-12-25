# Engineering Skills

Sixteen independent skills for Codex and Claude Code. Each starts with a decision in an existing project, identifies evidence that could change it, and gives a way to check the result.

> A buyer retries a reservation after a timeout. Would routing reads to the leader fix the issue?

[Data correctness](skills/review-data-correctness/SKILL.md) separates three questions. Can two transactions claim the last place? Can a repeated request create a second reservation? Can the ticket issuer complete a request after its caller timed out? Each has a different test. A faster read can leave all three failures in place.

## Try one

Inspect the skill directory first. From this checkout, point the installer at an existing project. It copies files locally, previews changes with `--dry-run`, and refuses to overwrite existing skill directories.

```sh
python3 install.py both review-data-correctness --project /path/to/project --dry-run
python3 install.py both review-data-correctness --project /path/to/project
```

Start a new session in that project. Try either invocation with your own code.

**Codex**

```text
$review-data-correctness Trace retries through our reservation handler and worker.
Show the shortest failure history and a regression test. Review only.
```

**Claude Code**

```text
/review-data-correctness Trace retries through our reservation handler and worker.
Show the shortest failure history and a regression test. Review only.
```

For one client, replace `both` with `codex` or `claude`. Supply multiple skill names or `all`. Replace `--project /path/to/project` with `--personal` for use across projects. The installer and optional policy simulator use Python 3.9+ and the standard library.

For manual installation copy the entire directory under `skills/` into the appropriate location. Each skill uses the [Agent Skills format](https://agentskills.io/specification). Codex display metadata lives in `agents/openai.yaml`. The shared instructions work on their own.

| Client | In a project | Personal |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |

To update, compare your installed copy with the new version. Move the old directory outside the discovery path before reinstalling. To uninstall, remove just the copied skill directory. No background services or credentials are required.

## Choose a skill

### Data systems

| When the question is… | Start here |
| --- | --- |
| Will an index, read model, or new partition key address our actual bottleneck? | [choose-data-architecture](skills/choose-data-architecture/SKILL.md) |
| Which concurrent actions, stale reads, or retries can break this rule? | [review-data-correctness](skills/review-data-correctness/SKILL.md) |
| When does rollback become lossy during a backfill or cutover? | [plan-data-migration](skills/plan-data-migration/SKILL.md) |
| Can we replay late events without double-counting or repeating effects? | [design-stream-processing](skills/design-stream-processing/SKILL.md) |

### ML product decisions

| When the question is… | Start here |
| --- | --- |
| Could perfect predictions even pay for this project? | [scope-ml-investment](skills/scope-ml-investment/SKILL.md) |
| Which scores deserve action when review slots run out? | [select-decision-policy](skills/select-decision-policy/SKILL.md) |
| Did the model improve, or did hard cases disappear? | [diagnose-model-errors](skills/diagnose-model-errors/SKILL.md) |
| Can we attribute product lift to this change when users share capacity? | [design-ml-experiment](skills/design-ml-experiment/SKILL.md) |

### Production ML

| When the question is… | Start here |
| --- | --- |
| Were these features available at prediction time, and whose labels are missing? | [audit-ml-training-data](skills/audit-ml-training-data/SKILL.md) |
| Which decisions need live features, and which predictions can be precomputed? | [design-ml-serving](skills/design-ml-serving/SKILL.md) |
| What can we fix today when outcome labels arrive in two weeks? | [triage-ml-degradation](skills/triage-ml-degradation/SKILL.md) |
| Will a fresher model help, and what should block automatic promotion? | [design-ml-retraining](skills/design-ml-retraining/SKILL.md) |

### AI applications

| When the question is… | Start here |
| --- | --- |
| Why does the answer cite the wrong version when search found the right one? | [rag-failure-triage](skills/rag-failure-triage/SKILL.md) |
| Is the judge reliable enough to support a prompt or model release? | [llm-release-eval](skills/llm-release-eval/SKILL.md) |
| Which actions can an agent take, and how should it recover after a timeout? | [agent-action-design](skills/agent-action-design/SKILL.md) |
| Does batching, routing, caching, or tuning reduce cost per accepted task? | [llm-serving-tradeoffs](skills/llm-serving-tradeoffs/SKILL.md) |

## Review a change

Start with the narrowest decision. On a live ML regression, contain the incident before deciding whether to change the training schedule. On a retrieval regression, locate the missing evidence before comparing entire releases. Keep production changes within the permissions of the actual task.

- [Worked example](examples/review-capacity.md) runs a policy comparison where the least expensive threshold cannot be staffed.
- [Behavioral cases](tests/scenarios.md) let reviewers check the advice on unfamiliar problems. Include a case where changing one fact should reverse the recommendation.

Run the local checks with Python 3.9+ and PyYAML installed.

```sh
python3 -m unittest discover -s tests -v
```

The automated checks cover structure, links within skills, installation, overwrite protection, and simulation behavior. They cannot judge an engineering recommendation. Review decisions against the scenario criteria and the actual project.
