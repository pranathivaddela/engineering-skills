---
name: diagnose-model-errors
description: Investigate offline regressions, suspicious gains after dropping rows, weak validation scores, unreliable slices, or stalled learning. Use paired predictions and controlled ablations to decide between data, features, optimization, and model changes. For live incidents, stabilize service first.
---

# Find the next experiment worth running

Start with the result that changed and the action affected. Inspect training configuration, split manifests, metric implementation, feature definitions, saved predictions and checkpoints. If only aggregate numbers exist, specify the smallest paired export needed and leave root cause open.

## Check the comparison

Join by unique decision ID and outcome horizon. Count unmatched, repeated, unscored and pending cases per version before restricting to common rows. Report coverage and full-population loss under the actual fallback, including rejected and unscored cases. For example, saving four errors on matched cases while adding eight on the fallback path creates four extra errors overall. Bound the effect if outcomes are missing. Recompute both metrics with identical weighting, masks, postprocessing and label versions. Verify a handful by hand, including an abstention. Confirm the loss direction, evaluation mode, class mapping and units after inverse transforms.

If the population changed, replay both models on both snapshots where valid. Within common slices compare old and new errors using one fixed set of weights. A changing mix can reverse an aggregate comparison. Flag new slices with no overlap. A cross-period comparison cannot separate a model effect from a population shift by itself.

## Locate the failure

- **Training looks broken.** Try fitting a tiny consistent batch with stochastic augmentation and strong regularizers disabled in an isolated run. Inspect a transformed input and target, gradient flow, parameter updates, masks and learning rate. Failure implicates the setup only if the model should be able to fit this batch. Restore production settings before comparing runs.
- **Training improves, validation worsens.** Compare checkpoints, seed variation, time and entity splits, and train versus evaluation transforms. Compare nested training subsets on a fixed validation window. Account for optimizer steps so additional training compute is visible. Compare a simpler model under a fair tuning budget before collecting more labels.
- **Both plateau.** Check label agreement and a strong simple baseline. Vary one capacity constraint at a time. For a suspect dependency, retrain without the whole correlated feature family and measure the serving cost saved. A single low importance score can hide substitutes.
- **Only the exported model fails.** Feed fixed raw cases to both runtimes. Compare transformed inputs, logits, scores, decisions, then serialization. Find the first differing stage, including near-threshold flips and unknown categories.

## Prioritize by recoverable harm

For each slice report support, missingness, baseline and candidate results, and contribution to the change. For additive losses sum per-case differences. For ratios or ranking metrics recompute at the correct unit, such as complete query lists. Avoid summing overlapping slices. Estimate uncertainty by resampling the independent unit, retaining paired rows and time blocks as needed.

Inspect representative regressions, improvements, unchanged failures and a random control. Blind the reviewer to model identity. For regression use signed residuals with an explicit sign, plus absolute and tail error. For classification isolate ranking, calibration and threshold effects. For retrieval or ranking, check candidate inclusion before blaming order. Check concentrated harms even when their aggregate contribution is small.

Record the evidence for the leading explanation, a competing cause, one test with different predicted outcomes, and the criterion for discarding the fix. Confirm mined slices on untouched data. Turn a confirmed failure into a minimal regression fixture without sensitive records.

## Example

A delivery estimator improves median absolute error, yet more crews arrive early. With residual defined as predicted minus actual duration, the negative tail grew on routes crossing midnight. Compare raw elapsed seconds with the encoded duration on both sides of midnight, then replay the same route shifted by one day. If the target builder wraps at midnight, repair it and reconstruct both evaluation sets before changing the loss.
