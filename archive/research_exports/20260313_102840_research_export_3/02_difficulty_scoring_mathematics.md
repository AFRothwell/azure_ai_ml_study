# Difficulty Scoring Mathematics and Decision Logic

Primary sources:
- `10_difficulty_rubric.yaml`
- `11_assess_question_difficulty.py`

## 1) Composite score definition

Each question receives a composite difficulty score:

`difficulty_score = CD + DP + OP + DR + RC + AC`

Where each dimension is typically scored on a 1-5 scale:
- `CD`: Constraint density
- `DP`: Distractor plausibility
- `OP`: Option parallelism
- `DR`: Dependency reasoning
- `RC`: Realistic context
- `AC`: Ambiguity control

Rubric total scale is `0..30` with:
- global pass threshold: `21`
- per-type minimum thresholds:
  - `SingleSelect`: `22`
  - `MultiSelect`: `23`
  - `DragDropReorder`: `22`
  - `DragDropMatching`: `22`
  - `HotspotCodeCompletion`: `24`
  - `YesNo`: `21`

Effective required score:

`required_score = max(global_pass_threshold, per_type_min_score[question_type])`

## 2) Dimension scoring details

### 2.1 Constraint density (`CD`)

Requirements are parsed from stem text using connector-token splitting.

Piecewise scoring:
- requirements `<= 1` -> `CD = 1`
- requirements `= 2` -> `CD = 3`
- requirements `= 3` -> `CD = 4`
- requirements `>= 4` -> `CD = 5`

### 2.2 Distractor plausibility (`DP`)

For structural types (`YesNo`, `DragDropReorder`, `DragDropMatching`, `HotspotCodeCompletion`), lexical distractor-similarity is not treated the same as classic option sets:
- two-option structural set -> `DP = 3`
- otherwise structural set -> `DP = 5`

For non-structural option sets:

Let:
- `C` = token set from all correct options
- `W_i` = token set for wrong option `i`
- Jaccard-like similarity per wrong option:

`sim_i = |C ∩ W_i| / |C ∪ W_i|`

Average similarity:

`avg_sim = mean(sim_i over wrong options)`

Threshold mapping:
- `avg_sim < 0.03` -> `DP = 1`, warning `THROWAWAY_DISTRACTOR`
- `0.03 <= avg_sim < 0.08` -> `DP = 3`
- `avg_sim >= 0.08` -> `DP = 5`

Special anti-pattern checks:
- fewer than 2 options -> hard anti-pattern `MISSING_OPTIONS`
- throwaway phrases (`all of the above`, `none of the above`, etc.) -> hard anti-pattern `ALL_OR_NONE_OPTION`

### 2.3 Option parallelism (`OP`)

Let option lengths be `L_i` over non-empty options.

`parallelism_ratio = min(L_i) / max(L_i)`

Threshold mapping:
- ratio `< 0.25` -> `OP = 1`, warning `LOW_PARALLELISM`
- `0.25 <= ratio < 0.45` -> `OP = 3`, warning `LOW_PARALLELISM`
- ratio `>= 0.45` -> `OP = 5`

### 2.4 Dependency reasoning (`DR`)

`base = min(3, requirement_count)`

Type bonuses:
- `SingleSelect`: `0`
- `MultiSelect`: `1`
- `DragDropReorder`: `1`
- `DragDropMatching`: `1`
- `HotspotCodeCompletion`: `2`
- `YesNo`: `0`

`DR = min(5, base + type_bonus)`

### 2.5 Realistic context (`RC`)

Hits are counted for configured scenario tokens (for example: `workspace`, `pipeline`, `endpoint`, `mlflow`, `compute`).

Code fence bonus:
- if stem contains code fence marker (` ``` `), add 2 hits.

Threshold mapping:
- hits `<= 0` -> `RC = 1`
- hits `= 1` -> `RC = 3`
- hits `>= 2` -> `RC = 5`

### 2.6 Ambiguity control (`AC`)

Start at `5`, then penalties:
- contains absolutist wording (`always` or `never`) -> `-2`
- more than one question mark -> `-1`
- stem length `< 80 chars` -> `-1`

`AC = max(1, adjusted_score)`

## 3) Hard-fail anti-pattern logic

Hard-fail codes from rubric:
- `ONE_OPTION_COVERS_ALL`
- `MISSING_OPTIONS`
- `ALL_OR_NONE_OPTION`

Pass condition:

`passed = (difficulty_score >= required_score) AND (no hard_fail_code present)`

This means high numeric score alone is insufficient if a hard anti-pattern exists.

## 4) Additional warnings

Warnings are diagnostic but not immediate hard-fail by themselves:
- `SHORT_STEM` (stem length below configured warning threshold; default `120`)
- `LOW_PARALLELISM`
- `THROWAWAY_DISTRACTOR`

Warnings are retained to support rewrite targeting and calibration rounds.

## 5) Difficulty level mapping

Level buckets from rubric:
- `L1`: `0-10` (Recall)
- `L2`: `11-15` (BasicApplication)
- `L3`: `16-20` (Analysis)
- `L4`: `21-25` (Evaluation)
- `L5`: `26-30` (DesignTradeoff)

## 6) Operational interpretation

The scoring model blends:
- deterministic symbolic checks (hard-fail anti-patterns),
- lexical heuristics (similarity, token hits),
- structural heuristics (option parallelism, requirement density, type bonuses),
- threshold governance (global + per-type minimums).

This is why the system can both rank questions continuously and gate acceptance discretely.
