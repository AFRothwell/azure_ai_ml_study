# Gap Analysis and Hypotheses for Deep Research 2

## Observed gap
- Structural implementation: largely complete.
- Outcome target: not achieved (10% pass vs 80% target).

## Most probable causes (hypotheses)
1. Prompt-to-output compliance gap
- The generator is instructed to produce hard items, but prompt constraints are not producing enough multi-step reasoning in practice.

2. Rubric calibration mismatch by type
- Per-type minima may be valid, but scoring dimensions or thresholds for some types (`DragDrop*`, `YesNo`) may be too strict or not aligned to realistic high-quality examples.

3. Distractor generation weakness
- Very high `THROWAWAY_DISTRACTOR` warning count suggests core option-generation quality remains weak.

4. Stem complexity deficit
- High `SHORT_STEM` rate suggests many items still lack sufficient scenario constraint density.

5. Calibration loop throughput bottleneck
- Queue/governance exists, but volume/quality of rewrites and net-new hard items is too low to move the global bank rapidly.

## What Deep Research 2 should optimize for
- A production method that measurably increases pass rate by type.
- Type-specific rewrite/generation recipes that directly reduce warning classes.
- A tighter coupling between generation prompt requirements and automated acceptance tests.

## Minimum success target for next cycle
- Demonstrate sustained pass-rate movement with per-type improvements, not only overall mean-score drift.
