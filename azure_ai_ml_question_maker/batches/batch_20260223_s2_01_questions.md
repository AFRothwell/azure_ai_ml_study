# Batch 2026-02-23 S2-01 (Question-Only)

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

A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected?
Select one answer.

- A. Regression
- B. Classification
- C. Forecasting
- D. Clustering

## Q3
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

Your dataset has class imbalance and occasional null values in non-critical features. Which training option choice is best?
Select one answer.

- A. Disable all preprocessing and optimize only training duration.
- B. Remove all rows with any null value regardless of impact.
- C. Use appropriate preprocessing with imputation and evaluate imbalance-aware metrics.
- D. Convert all features to categorical text.

## Q4
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

A model has the best overall AUC, but subgroup false-negative rate differs significantly. What is the best next step before release?
Select one answer.

- A. Deploy immediately because AUC is highest.
- B. Export model without further analysis.
- C. Increase compute size and retrain once.
- D. Run fairness and explainability analysis and mitigate disparities.

## Q5
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

You have the following goal:
Promote only models that meet both performance and responsible AI quality gates.

Proposed solution:
Use leaderboard rank alone as release approval criteria.

Does the solution meet the goal?
Select one answer.

- Yes
- No

## Q6
Sub-subsection 2.2.5: Track model training by using MLflow

A training script logs parameters and metrics with MLflow, but artifacts are missing from run history. What is the most likely missing step?
Select one answer.

- A. Logging artifacts explicitly during or after training run.
- B. Changing model task type to forecasting.
- C. Increasing sweep trial count.
- D. Switching to batch endpoint deployment.

## Q7
Sub-subsection 2.2.5: Track model training by using MLflow
Sub-subsection 2.3.3: Define the primary metric

A sweep job targets `f1_score`, but the script logs metric as `f1`. What should you do?
Select one answer.

- A. Keep both names because Azure automatically maps aliases.
- B. Make primary metric name exactly match the logged metric key.
- C. Disable MLflow logging.
- D. Switch optimization to latency.

## Q8
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Your team needs reproducible feature retrieval for both training and inference. Which artifact is most important?
Select one answer.

- A. Ad hoc SQL copied into notebooks.
- B. Endpoint scoring URL.
- C. Feature retrieval specification with entity keys and feature set definitions.
- D. Cluster autoscale policy.

## Q9
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

Match each feature-store concept with its purpose.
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

Arrange the sweep configuration workflow in the best order.
Drag and drop all options into the correct order.

- A. Choose sampling method.
- B. Define parameter search space.
- C. Specify primary metric and optimization direction.
- D. Configure early termination policy.
- E. Submit sweep job.

## Q11
Sub-subsection 2.3.1: Select a sampling method

You have a large hyperparameter search space and a limited trial budget. Which sampling method is generally most efficient?
Select one answer.

- A. Grid sampling over all combinations.
- B. Deterministic alphabetical sampling.
- C. Manual single-trial sampling.
- D. Random sampling to explore wide ranges quickly.

## Q12
Sub-subsection 2.3.2: Define the search space

Which search-space definition is best for learning rate tuning?
Select one answer.

- A. Continuous/log-scale range across plausible values.
- B. Categorical values using model names.
- C. Single fixed value only.
- D. Endpoint URL list.

## Q13
Sub-subsection 2.3.3: Define the primary metric

A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target?
Select one answer.

- A. Accuracy only.
- B. F1 score.
- C. Training duration.
- D. Number of features.

## Q14
Sub-subsection 2.3.4: Define early termination options

```yaml
limits:
  max_total_trials: 40
  max_concurrent_trials: 4
early_termination:
  policy: ___1___
```

Select the correct option for the placeholder.

For each blank, select the correct option:
- ___1___
  - A. BanditPolicy to stop poor-performing trials early
  - B. Disable all termination to run every trial fully

## Q15
Sub-subsection 2.3.4: Define early termination options

Which outcomes are expected when early termination is configured correctly?
Select two answers.

- A. Poor trials can stop early to save compute.
- B. More budget remains for promising configurations.
- C. All trials always run to completion regardless of metrics.
- D. Primary metric becomes optional.

## Q16
Sub-subsection 2.2.4: Retrieve features from a feature store to train a model

A training dataset shows suspiciously high validation scores due to data leakage. Which feature-store practice helps prevent this?
Select one answer.

- A. Join features using latest snapshot for all rows.
- B. Disable feature versioning.
- C. Use point-in-time joins keyed by event timestamp.
- D. Remove entity keys.

## Q17
Sub-subsection 2.2.5: Track model training by using MLflow

Which items should be captured for strong experiment traceability?
Select all that apply.

- A. Hyperparameters and run metrics.
- B. Endpoint traffic routing percentages only.
- C. Model artifacts and environment details.
- D. Source code/commit linkage.

## Q18
Sub-subsection 2.3.2: Define the search space
Sub-subsection 2.3.3: Define the primary metric

```python
search_space = {
  "max_depth": ___1___,
  "learning_rate": ___2___
}
primary_metric = "auc"
```

Select the correct option for each placeholder.

For each blank, select the correct option:
- ___1___
  - A. "endpoint_url"
  - B. choice(3, 5, 7, 9)
- ___2___
  - A. uniform(0.001, 0.2)
  - B. "resource_group"

## Q19
Sub-subsection 2.1.4: Select and understand training options, including preprocessing and algorithms

You need to reduce overfitting while retaining model capacity. Which option set is most appropriate?
Select one answer.

- A. Increase model complexity indefinitely and disable validation.
- B. Optimize only for shortest runtime.
- C. Remove all preprocessing and feature engineering.
- D. Use validation strategy, relevant regularization options, and monitor generalization metrics.

## Q20
Sub-subsection 2.1.1: Use automated machine learning for tabular data
Sub-subsection 2.1.5: Evaluate an automated machine learning run, including responsible AI guidelines

After AutoML completes, you need to choose a candidate for deployment in a regulated domain. Which process is best?
Select one answer.

- A. Evaluate top candidates with explainability/fairness checks, then approve model meeting all gates.
- B. Pick top metric model and deploy immediately.
- C. Select model with shortest training time.
- D. Select model with most generated logs.
