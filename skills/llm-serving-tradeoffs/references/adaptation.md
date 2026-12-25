# Decide whether to adapt a model

Run an evidence-complete replay with the current model. Confirm that the repeated defect is a stable target behavior, such as one taxonomy or consistent field interpretation. Measure the strongest suitable untuned baseline and a shorter prompt with explicit instructions, useful examples, and any available schema enforcement. Keep the evaluation separate from prompt iteration and training.

For a tuning trial, specify the behavior and valid alternatives before creating data. Pin authorized provenance, permitted use, annotation rules, base revision, and related input groups. Split by the source of likely leakage, deduplicate across splits, and keep an independently reviewed holdout with rare and ambiguous cases. Sample-check synthetic data against authoritative outcomes. Document coverage and label disagreements before increasing volume.

Choose the lowest-complexity supported tuning method that can test the hypothesis. With adapters, measure base and adapter compatibility, rollout and rollback, load time, and resident memory at the intended concurrency. Evaluate the final serving artifact, including any quantization and chat template, on task quality, general regressions, and runtime performance. A training loss improvement alone leaves the serving decision open.

At the observed traffic mix, estimate when accumulated cost savings per accepted task repay dataset creation, training, maintenance, and model migration. Record who owns refreshed labels, retraining or provider migration, and rollback. If the economics only work at an unverified volume, report that volume as a condition of adoption.
