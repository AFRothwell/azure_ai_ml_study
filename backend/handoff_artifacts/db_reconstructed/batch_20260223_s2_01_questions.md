## Q1

Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You need to predict weekly sales from historical tabular records with a timestamp column and known seasonal effects. Which AutoML setup is most appropriate?
Select one answer.

- A. Forecasting task with time column and horizon aligned to prediction window.
- B. Classification task with random split and accuracy metric.
- C. NLP task with prompt flow and chat model.
- D. Computer vision task with image augmentation.

## Q2

Sub-subsection 2.1.1: Use automated machine learning for tabular data

A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.
Select one answer.

- A. Regression that predicts churn probability and thresholds later in downstream logic. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Classification with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Forecasting monthly churn-rate trends by customer segment. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Clustering customers into behavior cohorts before supervised modeling. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Q3

Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

Your dataset has class imbalance and occasional null values in non-critical features. Which training option choice is best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Disable all preprocessing and optimize only training duration.
- B. Remove all rows with any null value regardless of impact.
- C. Use appropriate preprocessing with imputation and evaluate imbalance-aware metrics.
- D. Convert all features to categorical text.

## Q4

Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

A model has the best overall AUC, but subgroup false-negative rate differs significantly. What is the best next step before release? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Deploy immediately because AUC is highest.
- B. Export model without further analysis.
- C. Increase compute size and retrain once.
- D. Run fairness and explainability analysis and mitigate disparities.

## Q5

Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

You have the following goal: Promote only models that meet both performance and responsible AI quality gates while preserving traceable governance decisions for each release. Proposed solution: Use leaderboard rank alone as release approval criteria and skip explicit fairness or subgroup-gate checks unless an incident is reported later. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.
Select one answer.

- Yes
- No

## Q6

Sub-subsection 2.2.5: Track model training by using MLflow

A training script logs parameters and metrics with MLflow in a workspace run, but downstream audit shows missing artifacts needed for reproducibility and promotion review. You need artifact lineage in the same run context without changing task type or deployment mode. What is the most likely missing step?
Select one answer.

- A. Log artifacts explicitly in the MLflow run context.
- B. Change MLflow task type to forecasting mode.
- C. Increase MLflow sweep trial count for coverage.
- D. Switch MLflow tracking to batch endpoint mode.

## Q7

Sub-subsection 2.2.5: Track model training by using MLflow
Sub-subsection 2.3.3: Define the primary metric

A sweep job targets `f1_score`, but the script logs metric as `f1`. What should you do? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Keep both names because Azure automatically maps aliases; this can help with make primary metric but does not fully satisfy the required constraints.
- B. Make primary metric name exactly match the logged metric key.
- C. Disable MLflow logging; this can help with make primary metric but does not fully satisfy the required constraints.
- D. Switch optimization to latency; this can help with make primary metric but does not fully satisfy the required constraints.

## Q8

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Your team needs reproducible feature retrieval for both training and inference. Which artifact is most important? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.
Select one answer.

- A. Ad hoc SQL copied into notebooks; this can help with feature retrieval specification but does not fully satisfy the required constraints.
- B. Endpoint scoring URL; this can help with feature retrieval specification but does not fully satisfy the required constraints.
- C. Feature retrieval specification with entity keys and feature set definitions.
- D. Cluster autoscale policy; this can help with feature retrieval specification but does not fully satisfy the required constraints.

## Q9

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its purpose. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.
Match each concept with its description.

Items:
- A. Point-in-time join
- B. Offline materialization output
- C. Retrieval specification
Targets:
- 1. Prevents leakage by using features available at event time
- 2. Produces training-ready dataset
- 3. Defines feature retrieval logic and entities

## Q10

Sub-subsection 2.3.1: Select a sampling method
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric
Sub-subsection 2.3.4: Define early termination options

Arrange the sweep configuration workflow in the best order. Assume production controls require validation gates, observability, and rollback readiness at each step.
Drag and drop all options into the correct order.

- A. Choose sampling method. with explicit validation checkpoints and operational safeguards.
- B. Define parameter search space. with traceability controls and rollback readiness.
- C. Specify primary metric and optimization direction.
- D. Configure early termination policy. with explicit validation checkpoints and operational safeguards.
- E. Submit sweep job. with traceability controls and rollback readiness.

## Q11

Sub-subsection 2.3.1: Select a sampling method

You need an initial hyperparameter sweep for a transformer with mixed search dimensions and a strict 40-trial budget. The first pass should maximize broad exploration before any focused narrowing. Which sampling method is generally most efficient for this stage? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Use full grid search before applying any pruning strategy; this can help with random sampling maximize but does not fully satisfy the required constraints.
- B. Enumerate parameter combinations deterministically by fixed order; this can help with random sampling maximize but does not fully satisfy the required constraints.
- C. Select one trial at a time manually from prior experience; this can help with random sampling maximize but does not fully satisfy the required constraints.
- D. Use random sampling to maximize early coverage under budget.

## Q12

Sub-subsection 2.3.2: Define the search space

Which search-space definition is best for learning rate tuning? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Continuous/log-scale range across plausible values. with explicit validation checkpoints and operational safeguards.
- B. Categorical values using model names; this partially addresses continuous scale range but misses one required constraint.
- C. Single fixed value only; this partially addresses continuous scale range but misses one required constraint.
- D. Endpoint URL list; this partially addresses continuous scale range but misses one required constraint.

## Q13

Sub-subsection 2.3.3: Define the primary metric

A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.
Select one answer.

- A. Accuracy score that can mask class imbalance and miss the precision-recall trade-off.
- B. F1 score. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Precision score alone, which can reduce recall and miss balanced precision-recall objectives.
- D. Recall score alone, which can reduce precision and miss balanced precision-recall objectives.

## Q14

Sub-subsection 2.3.4: Define early termination options

Your team runs a compute-limited sweep pipeline in a shared workspace, and you must prune weak trials early while preserving fair comparison across objective metrics and reducing wasted endpoint promotion cycles. Complete the policy placeholder.

```yaml
limits:
  max_total_trials: 40
  max_concurrent_trials: 4
early_termination:
  policy: ___1___
```
Select the correct option for each placeholder.

Placeholder ___1___:
- A. Disable all termination to run every trial fully
- B. BanditPolicy to stop poor-performing trials early

## Q15

Sub-subsection 2.3.4: Define early termination options

A sweep run has `max_total_trials=40`, `max_concurrent_trials=4`, and a fixed budget. After 10 trials, some configurations are clearly underperforming on the primary metric, while a few promising runs still need more iterations. You need to reduce wasted spend without biasing selection toward only short-running trials.

Which outcomes are expected when early termination is configured correctly while ensuring reproducibility across reruns and auditable configuration changes?
Select two answers.

- A. All trials typically run to completion regardless of metrics.
- B. Primary metric becomes optional.
- C. Poor trials can stop early to save compute.
- D. More budget remains for promising configurations.

## Q16

Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

A training dataset shows suspiciously high validation scores due to data leakage. Which feature-store practice helps prevent this? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.
Select one answer.

- A. Join features using latest snapshot for all rows; this partially addresses point time joins but misses one required constraint.
- B. Disable feature versioning; this partially addresses point time joins but misses one required constraint.
- C. Use point-in-time joins keyed by event timestamp. with monitored quality gates and governance checks.
- D. Remove entity keys; this partially addresses point time joins but misses one required constraint.

## Q17

Sub-subsection 2.2.5: Track model training by using MLflow

Which items should be captured for strong experiment traceability? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.
Select all that apply.

- A. Hyperparameters and run metrics. with explicit validation checkpoints and operational safeguards.
- B. Source code/commit linkage. with traceability controls and rollback readiness.
- C. Model artifacts and environment details. with monitored quality gates and governance checks.
- D. Endpoint traffic routing percentages only; this partially addresses hyperparameters metrics source but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Q18

Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric

You are tuning a gradient-boosting model in a governed experiment where only numeric hyperparameter expressions are valid search-space choices. Complete the placeholders so both parameters are sweep-ready and consistent with metric-driven optimization. ```python search_space = { "max_depth": ___1___, "learning_rate": ___2___ } primary_metric = "auc" ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.
Select the correct option for each placeholder.

Placeholder ___1___:
- A. choice(3, 5, 7, 9)
- B. "endpoint_url"
- C. choice("eastus", "westeurope")
Placeholder ___2___:
- A. "resource_group"
- B. uniform(0.001, 0.2)
- C. choice("aml-cluster-a", "aml-cluster-b")

## Q19

Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You need to reduce overfitting while retaining model capacity in a compute-constrained training workflow. The plan must preserve validation discipline, targeted regularization, and evidence of generalization before promotion. Which option set is most appropriate?
Select one answer.

- A. Increase model complexity and disable validation controls.
- B. Optimize only runtime speed and ignore validation drift.
- C. Remove preprocessing and track training loss only.
- D. Use validation strategy, regularization, and generalization metrics.

## Q20

Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

After AutoML completes, you need to choose a candidate for deployment in a regulated domain. Which process is best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.
Select one answer.

- A. Evaluate top candidates with explainability/fairness checks, then approve model meeting all gates.
- B. Pick top metric model and deploy immediately.
- C. Select model with shortest training time.
- D. Select model with most generated logs.
