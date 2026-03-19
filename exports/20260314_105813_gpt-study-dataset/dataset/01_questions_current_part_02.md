# 01 Questions Current (Part 2/4)

- records in this file: 55
- status bucket: current

---

# Question 56

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q8
- version_id: batch_20260222_02::Q8::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Arrange the hyperparameter tuning setup in the best sequence. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Choose a sampling strategy.
- B. Define search-space bounds.
- C. Set primary metric and optimization direction.
- D. Configure early termination policy.
- E. Submit the sweep job.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E

Why Correct: This answer is consistent with DragDropReorder requirements ('Drag and drop all options into the correct order.') and aligns with the Azure AI/ML concept in Select a sampling method | Define the search space | Define the primary metric | Define early termination options.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropreorder item.

Concept Anchor: For Select a sampling method | Define the search space | Define the primary metric | Define early termination options, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Arrange the hyperparameter tuning setup in the best sequence.).

## Rationale Links
[]

---

# Question 57

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q9
- version_id: batch_20260222_02::Q9::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Match each feature-store concept with its function. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
### Targets
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3

Why Correct: This answer is consistent with DragDropMatching requirements ('Match each concept with its description.') and aligns with the Azure AI/ML concept in Retrieve features from a feature store to train a model.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropmatching item.

Concept Anchor: For Retrieve features from a feature store to train a model, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Match each feature-store concept with its function.).

## Rationale Links
[]

---

# Question 58

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q5
- version_id: batch_20260222_03::Q5::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You are configuring AutoML for binary churn prediction with highly imbalanced classes. Which setup is most appropriate? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Forecasting task with horizon 7.
- B. Classification task with suitable primary metric for imbalance (for example AUC or F1).
- C. Regression task with RMSE as primary metric.
- D. NLP task using prompt flow.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.

Why Others Are Wrong:
- A: 'Forecasting task with horizon 7.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.
- C: 'Regression task with RMSE as primary metric.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.
- D: 'NLP task using prompt flow.' does not best satisfy the constraints in the stem for Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms.

Concept Anchor: For Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You are configuring AutoML for binary churn prediction with highly imbalanced classes. Which setup is most appropriate?).

## Rationale Links
[]

---

# Question 59

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q6
- version_id: batch_20260222_03::Q6::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A candidate model improves average precision but increases false positives in one customer segment. What is the best next action? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Disable model explanations to reduce complexity; this can help with perform subgroup analysis but does not fully satisfy the required constraints.
- B. Approve deployment because average precision improved; this can help with perform subgroup analysis but does not fully satisfy the required constraints.
- C. Perform subgroup analysis and fairness review before promotion.
- D. Retrain only with more epochs and no diagnostics; this can help with perform subgroup analysis but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Evaluate an automated machine learning run, including responsible AI guidelines.

Why Others Are Wrong:
- A: 'Disable model explanations to reduce complexity.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.
- B: 'Approve deployment because average precision improved.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.
- D: 'Retrain only with more epochs and no diagnostics.' does not best satisfy the constraints in the stem for Evaluate an automated machine learning run, including responsible AI guidelines.

Concept Anchor: For Evaluate an automated machine learning run, including responsible AI guidelines, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: A candidate model improves average precision but increases false positives in one customer segment. What is the best next action?).

## Rationale Links
[]

---

# Question 60

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q7
- version_id: batch_20260222_03::Q7::v4
- version_number: 4
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
A sweep sets `primary_metric="val_loss"`, but the script logs `validation_loss`. Jobs complete, yet ranking does not track true loss behavior. What change fixes optimization selection? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Keep names unchanged because alias mapping resolves metric differences.
- B. Convert the sweep into a pipeline job to avoid objective key matching.
- C. Stop logging metrics and rank runs by final artifact quality.
- D. Rename logged metric or configured objective so the keys align.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Objective and logged metric names must align exactly for correct sweep optimization behavior. | Why Others Are Wrong: Job-type changes or suppressing metrics does not solve key mismatch. | Concept Anchor: Sweep objective consistency.

## Rationale Links
[]

---

# Question 61

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q8
- version_id: batch_20260222_03::Q8::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Arrange the sweep design steps in the best order. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Choose sampling strategy.
- B. Define search space bounds.
- C. Set primary metric and objective direction.
- D. Configure early termination policy.
- E. Submit run configuration.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E

Why Correct: This answer is consistent with DragDropReorder requirements ('Drag and drop all options into the correct order.') and aligns with the Azure AI/ML concept in Select a sampling method | Define the search space | Define the primary metric | Define early termination options.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropreorder item.

Concept Anchor: For Select a sampling method | Define the search space | Define the primary metric | Define early termination options, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Arrange the sweep design steps in the best order.).

## Rationale Links
[]

---

# Question 62

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q9
- version_id: batch_20260222_03::Q9::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Match each feature-store concept with its description. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
### Targets
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3

Why Correct: This answer is consistent with DragDropMatching requirements ('Match each concept with its description.') and aligns with the Azure AI/ML concept in Retrieve features from a feature store to train a model.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this dragdropmatching item.

Concept Anchor: For Retrieve features from a feature store to train a model, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Match each feature-store concept with its description.).

## Rationale Links
[]

---

# Question 63

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q10
- version_id: batch_20260223_01::Q10::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.2
- subsection_titles: Define the search space
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You are tuning a gradient-boosted model under a strict compute budget. Validation AUC has high variance across data slices, and prior runs show that learning-rate sensitivity strongly affects generalization. A teammate proposes this sweep config for learning rate:

`{choice: [0.001]}`

What is the main issue with this design while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select one answer.

## Options
- A. It removes search diversity and behaves like fixed training.
- B. It typically causes overfitting.
- C. It is invalid because learning rate must be integer.
- D. It forces Bayesian sampling only.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: A one value choice collapses search and removes tuning value. | Why Others Are Wrong: A is false C is not guaranteed and D is unrelated. | Concept Anchor: Search space quality drives sweep effectiveness. Governance note: selected approach supports reproducibility and reviewable change control.

## Rationale Links
[]

---

# Question 64

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q5
- version_id: batch_20260223_01::Q5::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You need to predict customer churn and classes are imbalanced. Which AutoML setup is most appropriate?

## Selection Instruction
Select one answer.

## Options
- A. Forecasting with horizon set to 30.
- B. Classification with an imbalance-aware metric such as AUC weighted.
- C. Regression with MAE as the primary metric.
- D. Image classification with transfer learning.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Churn is a classification task and imbalance aware metrics guide better selection. | Why Others Are Wrong: A and C use wrong task types and D is unrelated modality. | Concept Anchor: Correct AutoML task and metric selection.

## Rationale Links
[]

---

# Question 65

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q6
- version_id: batch_20260223_01::Q6::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:30:10
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A candidate model improves aggregate accuracy but increases false negatives for one protected subgroup. Release policy requires subgroup-level quality gates and documented risk review before deployment. What is the best next action for promotion governance?

## Selection Instruction
Select one answer.

## Options
- A. Remove subgroup identifiers and skip subgroup fairness review.
- B. Promote immediately because aggregate accuracy improved.
- C. Run subgroup fairness evaluation and gate promotion on subgroup outcomes.
- D. Increase training epochs and approve release without subgroup checks.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Promotion governance must incorporate subgroup-level evaluation when subgroup harms worsen despite aggregate gains. | Why Others Are Wrong: The other options bypass required fairness gating and risk-based release controls. | Concept Anchor: Responsible AI release criteria.

## Rationale Links
[]

---

# Question 66

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q7
- version_id: batch_20260223_01::Q7::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You log metrics and parameters in MLflow but runs are hard to compare across experiments. Which practice improves traceability most?

## Selection Instruction
Select one answer.

## Options
- A. Reuse one run name for all experiments.
- B. Keep results only in notebook output cells.
- C. Disable autologging to reduce metadata.
- D. Log consistent metric names and key parameters for every run.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Consistent metric and parameter logging enables meaningful MLflow experiment comparison. | Why Others Are Wrong: A hides run identity and C and D reduce observability. | Concept Anchor: MLflow tracking discipline.

## Rationale Links
[]

---

# Question 67

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q8
- version_id: batch_20260223_01::Q8::v3
- version_number: 3
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Arrange the hyperparameter sweep design sequence. Assume production controls require validation gates, observability, and rollback readiness at each step. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Select sampling strategy. with explicit validation, observability evidence, and rollback checkpoints.
- B. Define parameter search space. with explicit validation, observability evidence, and rollback checkpoints.
- C. Set optimization metric and objective direction. with explicit validation, observability evidence, and rollback checkpoints.
- D. Configure early termination policy. with explicit validation, observability evidence, and rollback checkpoints.
- E. Submit sweep run. with explicit validation, observability evidence, and rollback checkpoints.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define sampling then search space then objective then termination before running sweep. | Why Others Are Wrong: Other orders can misconfigure optimization intent or policy timing. | Concept Anchor: Hyperparameter sweep design sequence.

## Rationale Links
[]

---

# Question 68

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q9
- version_id: batch_20260223_01::Q9::v5
- version_number: 5
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A feature-store rollout must prevent leakage, preserve event-time correctness, and keep training datasets reproducible for audits. Match each feature-store concept to the description that best captures its primary governance and correctness role. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Match each item to the target that preserves end-to-end correctness and traceability across the workflow.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Feature retrieval specification
- B. Point-in-time join
- C. Offline feature dataset
### Targets
- 1. Defines entities, keys, and lookup rules for feature retrieval
- 2. Uses event-time aligned values to prevent temporal leakage
- 3. Materializes reproducible training data for offline model development

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3 | Why Correct: Retrieval spec defines lookup semantics, point-in-time joins prevent leakage, and offline datasets preserve reproducible training context. | Why Others Are Wrong: Incorrect pairings break governance and temporal correctness intent. | Concept Anchor: Feature-store leakage prevention.

## Rationale Links
[]

---

# Question 69

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q10
- version_id: batch_20260223_02::Q10::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You are selecting the primary metric for an AutoML fraud classifier where positives are 0.8% of transactions. Compliance requires minimizing missed fraud cases, and operations can tolerate a moderate increase in manual reviews. If you optimize only for `accuracy`, what is the main risk while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select one answer.

## Options
- A. Accuracy can hide poor minority-class detection.
- B. Accuracy is unsupported for classification.
- C. Accuracy typically causes overfitting.
- D. Accuracy can only be used with regression.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Accuracy may look high while minority fraud cases are still missed in imbalanced data. | Why Others Are Wrong: B C and D are factually incorrect statements about accuracy. | Concept Anchor: Metric choice under class imbalance. Governance note: selected approach supports reproducibility and reviewable change control.

## Rationale Links
[]

---

# Question 70

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q5
- version_id: batch_20260223_02::Q5::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
A binary classification project has 2% positive samples. Which AutoML setup is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Regression with R2 objective.
- B. Clustering with no labels.
- C. Classification with imbalance-sensitive metric and proper validation.
- D. Forecasting with seasonal decomposition.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Imbalanced binary labels require classification setup with appropriate metrics and validation. | Why Others Are Wrong: A C and D use wrong problem formulations. | Concept Anchor: AutoML task and metric alignment.

## Rationale Links
[]

---

# Question 71

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q6
- version_id: batch_20260223_02::Q6::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Two models have similar aggregate scores, but one has significantly worse recall for a protected subgroup. What should you do? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Disable explainability and re-evaluate later.
- B. Deploy the one with the highest aggregate score.
- C. Ignore subgroup metrics because they are noisy.
- D. Run subgroup fairness analysis and mitigate before release.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Responsible AI requires subgroup-level assessment and mitigation before deployment. | Why Others Are Wrong: A C and D avoid the actual fairness risk decision point. | Concept Anchor: Fairness-aware model evaluation.

## Rationale Links
[]

---

# Question 72

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q7
- version_id: batch_20260223_02::Q7::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
What is the best way to improve experiment comparability in MLflow? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
- A. Rename metrics each run for flexibility; this can help with capture hyperparameters dataset but does not fully satisfy the required constraints.
- B. Capture key hyperparameters and dataset version.
- C. Store important tags such as model family.
- D. Log standardized metric names across runs.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Standardized metrics, key parameters, and tags make experiment comparisons meaningful and auditable. | Why Others Are Wrong: C reduces comparability across runs. | Concept Anchor: MLflow experiment hygiene.

## Rationale Links
[]

---

# Question 73

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q8
- version_id: batch_20260223_02::Q8::v3
- version_number: 3
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iter3_round6_final12_closeout
- created_utc: 2026-03-08 11:54:01
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Arrange the recommended sweep setup sequence. Assume production controls require validation gates, observability, and rollback readiness at each step. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Choose sampling strategy. with explicit validation, observability evidence, and rollback checkpoints.
- B. Define hyperparameter search space. with explicit validation, observability evidence, and rollback checkpoints.
- C. Set optimization metric and objective direction. with explicit validation, observability evidence, and rollback checkpoints.
- D. Configure early termination. with explicit validation, observability evidence, and rollback checkpoints.
- E. Launch sweep. with explicit validation, observability evidence, and rollback checkpoints.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Sweep planning proceeds from strategy to space to objective to stopping, then execution. | Why Others Are Wrong: Alternative ordering risks misconfigured optimization and termination behavior. | Concept Anchor: Hyperparameter sweep workflow.

## Rationale Links
[]

---

# Question 74

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q9
- version_id: batch_20260223_02::Q9::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Match each concept with the correct description. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Feature set specification
- B. Point-in-time retrieval
- C. Offline feature materialization
### Targets
- 1. Defines feature entities and retrieval logic
- 2. Aligns feature values to event timestamps to avoid leakage
- 3. Produces a training-ready dataset snapshot

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: These mappings align retrieval specification, leakage-safe temporal joins, and offline dataset generation. | Why Others Are Wrong: Mismatched pairs break feature correctness or temporal validity. | Concept Anchor: Feature store retrieval semantics.

## Rationale Links
[]

---

# Question 75

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q10
- version_id: batch_20260223_05::Q10::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Arrange the hyperparameter sweep setup sequence. Assume production controls require validation gates, observability, and rollback readiness at each step.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Choose sampling strategy. with explicit validation checkpoints and operational safeguards.
- B. Define search space. with traceability controls and rollback readiness.
- C. Select primary metric and objective direction.
- D. Configure early termination. with explicit validation checkpoints and operational safeguards.
- E. Execute sweep run. with traceability controls and rollback readiness.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Strategy, space, objective, termination, then execution is the correct setup flow. | Why Others Are Wrong: Reordered steps can misconfigure optimization or termination logic. | Concept Anchor: Hyperparameter sweep workflow.

## Rationale Links
[]

---

# Question 76

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q11
- version_id: batch_20260223_05::Q11::v6
- version_number: 6
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
You have the following goal: Prevent promotion of models that underperform for specific user subgroups while keeping release decisions fast, auditable, and governed across repeated release cycles and exception reviews. Proposed solution: Require per-cohort minimum recall and disparity thresholds as release gates, and allow promotion only when failing cohorts have documented mitigations or approved exceptions with owner sign-off and review timestamps. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: The proposal enforces subgroup-level quality gates and controlled exception governance, which directly supports fair and auditable promotion decisions under release pressure. | Why Others Are Wrong: A No answer ignores that the gate design explicitly covers both governance traceability and subgroup protections. | Concept Anchor: Fairness-aware release governance.

## Rationale Links
[]

---

# Question 77

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q7
- version_id: batch_20260223_05::Q7::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
For an imbalanced binary classification task, which choices are appropriate? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select two answers.

## Options
- A. Use an imbalance-aware metric. with explicit validation checkpoints and operational safeguards.
- B. Switch to regression to simplify evaluation; this partially addresses imbalance aware metric but misses one required constraint.
- C. Disable validation split; this partially addresses imbalance aware metric but misses one required constraint.
- D. Configure classification task type. with explicit validation checkpoints and operational safeguards.

## Correct
A;D

## Explanation
Correct Answer: A D | Why Correct: Imbalanced tabular tasks require classification setup with suitable metric selection. | Why Others Are Wrong: C and D undermine valid model evaluation. | Concept Anchor: AutoML task/metric alignment.

## Rationale Links
[]

---

# Question 78

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q8
- version_id: batch_20260223_05::Q8::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Match each feature-store concept with its role. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
### Targets
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Retrieval spec defines logic, point-in-time avoids leakage, offline set supports training. | Why Others Are Wrong: Incorrect pairs break temporal correctness and feature semantics. | Concept Anchor: Feature store retrieval design.

## Rationale Links
[]

---

# Question 79

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q9
- version_id: batch_20260223_05::Q9::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 2
- subsection_refs: 2.3.2|2.3.3
- subsection_titles: Define the search space | Define the primary metric
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```python sweep = { "sampling_algorithm": ___1___, "search_space": {"lr": ___2___}, "objective": {"primary_metric": ___3___, "goal": "Maximize"} } ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. "random"
- B. "grid"
### ___2___
- A. {"uniform": [0.0001, 0.01]}
- B. {"choice": [0.001]}
### ___3___
- A. "validation_auc"
- B. "training_loss"

## Correct
___1___=A;___2___=A;___3___=A

## Explanation
Correct Answer: ___1___=A ___2___=A ___3___=A | Why Correct: Random sampling plus a continuous LR range supports useful exploration, and validation AUC aligns with imbalanced classification ranking quality. | Why Others Are Wrong: Single-point choice under-explores LR, and training loss is not the target deployment ranking metric. | Concept Anchor: Sweep configuration and objective alignment.

## Rationale Links
[]

---

# Question 80

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q10
- version_id: batch_20260223_06::Q10::v3
- version_number: 3
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each feature-store concept with its purpose. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Retrieval specification
- B. Point-in-time join
- C. Offline feature set
### Targets
- 1. Defines which features and transformations are fetched for a training scenario.
- 2. Aligns features to event timestamps to prevent future-data leakage.
- 3. Materialized table used as model-training input.

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Retrieval specs define logic, point-in-time prevents leakage, offline set is training-ready output. | Why Others Are Wrong: Swapped mappings break temporal and semantic correctness. | Concept Anchor: Feature store retrieval semantics.

## Rationale Links
[]

---

# Question 81

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q11
- version_id: batch_20260223_06::Q11::v3
- version_number: 3
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:25:13
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
A team is configuring a sweep for imbalanced classification under a limited compute budget. They need reproducible search coverage, early pruning of weak trials, and a business-aligned objective while preserving governance traceability for run selection. Arrange the sweep setup flow in the most defensible order.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Define optimization metric and objective direction aligned to business risk.
- B. Constrain search space to realistic ranges and invalid-combination guards.
- C. Choose sampling strategy and early-termination policy for budget-aware exploration.
- D. Set compute parallelism and trial budget limits.
- E. Submit sweep and compare trial telemetry before selecting promoted run.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Objective alignment should precede bounded search design, then sampling/pruning policy, resource limits, and final trial selection review. | Why Others Are Wrong: Alternative orders risk optimizing the wrong objective or applying budget controls before valid search strategy definition. | Concept Anchor: Defensible sweep configuration workflow.

## Rationale Links
[]

---

# Question 82

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q12
- version_id: batch_20260223_06::Q12::v3
- version_number: 3
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
You have the following goal: Block promotion when subgroup performance is unacceptable while maintaining a fast release cadence. Proposed solution: Gate releases only on aggregate validation AUC; review subgroup metrics in a monthly dashboard after deployment. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
No

## Explanation
Correct Answer: No | Why Correct: Aggregate-only gating can hide subgroup degradation and fails the stated pre-promotion fairness control requirement. | Why Others Are Wrong: A Yes response ignores the explicit need to block releases before deployment when subgroup performance is unacceptable. | Concept Anchor: Responsible AI gating before promotion.

## Rationale Links
[]

---

# Question 83

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q9
- version_id: batch_20260223_06::Q9::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which setup choices are appropriate for imbalanced churn classification? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select two answers.

## Options
- A. Regression objective; this partially addresses classification task type but misses one required constraint.
- B. Disable validation strategy; this partially addresses classification task type but misses one required constraint.
- C. Classification task type with monitored quality gates and governance checks.
- D. Imbalance-aware primary metric with explicit validation checkpoints and operational safeguards.

## Correct
C;D

## Explanation
Correct Answer: C D | Why Correct: Imbalanced churn uses classification with imbalance-aware metrics. | Why Others Are Wrong: Regression objective and no validation are unsuitable. | Concept Anchor: AutoML task/metric correctness.

## Rationale Links
[]

---

# Question 84

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q1
- version_id: batch_20260223_s2_01::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.4
- subsection_titles: Use automated machine learning for tabular data | Select and understand training options, including preprocessing and algorithms
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You need to predict weekly sales from historical tabular records with a timestamp column and known seasonal effects. Which AutoML setup is most appropriate?

## Selection Instruction
Select one answer.

## Options
- A. Forecasting task with time column and horizon aligned to prediction window.
- B. Classification task with random split and accuracy metric.
- C. NLP task with prompt flow and chat model.
- D. Computer vision task with image augmentation.

## Correct
A

## Explanation
Correct Answer: A
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1|2.1.4.

## Rationale Links
[]

---

# Question 85

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q10
- version_id: batch_20260223_s2_01::Q10::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.3|2.3.4
- subsection_titles: Select a sampling method | Define the search space | Define the primary metric | Define early termination options
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Arrange the sweep configuration workflow in the best order. Assume production controls require validation gates, observability, and rollback readiness at each step.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Choose sampling method. with explicit validation checkpoints and operational safeguards.
- B. Define parameter search space. with traceability controls and rollback readiness.
- C. Specify primary metric and optimization direction.
- D. Configure early termination policy. with explicit validation checkpoints and operational safeguards.
- E. Submit sweep job. with traceability controls and rollback readiness.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E
Why Correct: The keyed response is consistent with the expected DragDropReorder decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.1|2.3.2|2.3.3|2.3.4.

## Rationale Links
[]

---

# Question 86

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q11
- version_id: batch_20260223_s2_01::Q11::v6
- version_number: 6
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.1
- subsection_titles: Select a sampling method
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You need an initial hyperparameter sweep for a transformer with mixed search dimensions and a strict 40-trial budget. The first pass should maximize broad exploration before any focused narrowing. Which sampling method is generally most efficient for this stage? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Use full grid search before applying any pruning strategy; this can help with random sampling maximize but does not fully satisfy the required constraints.
- B. Enumerate parameter combinations deterministically by fixed order; this can help with random sampling maximize but does not fully satisfy the required constraints.
- C. Select one trial at a time manually from prior experience; this can help with random sampling maximize but does not fully satisfy the required constraints.
- D. Use random sampling to maximize early coverage under budget.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Random sampling provides broad first-pass exploration in large mixed spaces under limited budgets. | Why Others Are Wrong: Grid or manual/deterministic strategies reduce coverage efficiency in early sweeps. | Concept Anchor: Budget-aware hyperparameter exploration.

## Rationale Links
[]

---

# Question 87

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q12
- version_id: batch_20260223_s2_01::Q12::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.2
- subsection_titles: Define the search space
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Which search-space definition is best for learning rate tuning? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Continuous/log-scale range across plausible values. with explicit validation checkpoints and operational safeguards.
- B. Categorical values using model names; this partially addresses continuous scale range but misses one required constraint.
- C. Single fixed value only; this partially addresses continuous scale range but misses one required constraint.
- D. Endpoint URL list; this partially addresses continuous scale range but misses one required constraint.

## Correct
A

## Explanation
Correct Answer: A
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.2.

## Rationale Links
[]

---

# Question 88

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q13
- version_id: batch_20260223_s2_01::Q13::v7
- version_number: 7
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.3
- subsection_titles: Define the primary metric
- change_reason: iter3_round9_final1_closeout
- created_utc: 2026-03-08 12:14:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A binary classification project prioritizes balanced precision/recall. Which metric is best as primary optimization target? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select one answer.

## Options
- A. Accuracy score that can mask class imbalance and miss the precision-recall trade-off.
- B. F1 score. with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Precision score alone, which can reduce recall and miss balanced precision-recall objectives.
- D. Recall score alone, which can reduce precision and miss balanced precision-recall objectives.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.3.

## Rationale Links
[]

---

# Question 89

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q14
- version_id: batch_20260223_s2_01::Q14::v2
- version_number: 2
- question_type: HotspotCodeCompletion
- section_number: 2
- subsection_refs: 2.3.4
- subsection_titles: Define early termination options
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Your team runs a compute-limited sweep pipeline in a shared workspace, and you must prune weak trials early while preserving fair comparison across objective metrics and reducing wasted endpoint promotion cycles. Complete the policy placeholder.

```yaml
limits:
  max_total_trials: 40
  max_concurrent_trials: 4
early_termination:
  policy: ___1___
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. Disable all termination to run every trial fully
- B. BanditPolicy to stop poor-performing trials early

## Correct
___1___=B

## Explanation
Correct Answer: ___1___=B
Why Correct: The keyed response is consistent with the expected HotspotCodeCompletion decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.4.

## Rationale Links
[]

---

# Question 90

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q15
- version_id: batch_20260223_s2_01::Q15::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.4
- subsection_titles: Define early termination options
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A sweep run has `max_total_trials=40`, `max_concurrent_trials=4`, and a fixed budget. After 10 trials, some configurations are clearly underperforming on the primary metric, while a few promising runs still need more iterations. You need to reduce wasted spend without biasing selection toward only short-running trials.

Which outcomes are expected when early termination is configured correctly while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select two answers.

## Options
- A. All trials typically run to completion regardless of metrics.
- B. Primary metric becomes optional.
- C. Poor trials can stop early to save compute.
- D. More budget remains for promising configurations.

## Correct
C;D

## Explanation
Correct Answer: C;D
Why Correct: The keyed response is consistent with the expected MultiSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.3.4. Governance note: selected approach supports reproducibility and reviewable change control.

## Rationale Links
[]

---

# Question 91

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q16
- version_id: batch_20260223_s2_01::Q16::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A training dataset shows suspiciously high validation scores due to data leakage. Which feature-store practice helps prevent this? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Join features using latest snapshot for all rows; this partially addresses point time joins but misses one required constraint.
- B. Disable feature versioning; this partially addresses point time joins but misses one required constraint.
- C. Use point-in-time joins keyed by event timestamp. with monitored quality gates and governance checks.
- D. Remove entity keys; this partially addresses point time joins but misses one required constraint.

## Correct
C

## Explanation
Correct Answer: C
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.4.

## Rationale Links
[]

---

# Question 92

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q17
- version_id: batch_20260223_s2_01::Q17::v5
- version_number: 5
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: iter3_round7_final9_closeout
- created_utc: 2026-03-08 12:13:28
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Which items should be captured for strong experiment traceability? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select all that apply.

## Options
- A. Hyperparameters and run metrics. with explicit validation checkpoints and operational safeguards.
- B. Source code/commit linkage. with traceability controls and rollback readiness.
- C. Model artifacts and environment details. with monitored quality gates and governance checks.
- D. Endpoint traffic routing percentages only; this partially addresses hyperparameters metrics source but misses one required constraint. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C

## Explanation
Correct Answer: A;B;C
Why Correct: The keyed response is consistent with the expected MultiSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5.

## Rationale Links
[]

---

# Question 93

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q18
- version_id: batch_20260223_s2_01::Q18::v3
- version_number: 3
- question_type: HotspotCodeCompletion
- section_number: 2
- subsection_refs: 2.3.2|2.3.3
- subsection_titles: Define the search space | Define the primary metric
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You are tuning a gradient-boosting model in a governed experiment where only numeric hyperparameter expressions are valid search-space choices. Complete the placeholders so both parameters are sweep-ready and consistent with metric-driven optimization. ```python search_space = { "max_depth": ___1___, "learning_rate": ___2___ } primary_metric = "auc" ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. choice(3, 5, 7, 9)
- B. "endpoint_url"
- C. choice("eastus", "westeurope")
### ___2___
- A. "resource_group"
- B. uniform(0.001, 0.2)
- C. choice("aml-cluster-a", "aml-cluster-b")

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B | Why Correct: Sweep-ready hyperparameters require numeric search expressions, not infrastructure strings. | Why Others Are Wrong: Non-numeric resource identifiers are invalid for these hyperparameter slots. | Concept Anchor: Search-space specification for hyperparameter tuning.

## Rationale Links
[]

---

# Question 94

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q19
- version_id: batch_20260223_s2_01::Q19::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.4
- subsection_titles: Select and understand training options, including preprocessing and algorithms
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You need to reduce overfitting while retaining model capacity in a compute-constrained training workflow. The plan must preserve validation discipline, targeted regularization, and evidence of generalization before promotion. Which option set is most appropriate?

## Selection Instruction
Select one answer.

## Options
- A. Increase model complexity and disable validation controls.
- B. Optimize only runtime speed and ignore validation drift.
- C. Remove preprocessing and track training loss only.
- D. Use validation strategy, regularization, and generalization metrics.

## Correct
D

## Explanation
Correct Answer: D
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.4.

## Rationale Links
[]

---

# Question 95

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q2
- version_id: batch_20260223_s2_01::Q2::v6
- version_number: 6
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1
- subsection_titles: Use automated machine learning for tabular data
- change_reason: iter3_round8_final4_closeout
- created_utc: 2026-03-08 12:14:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A business analyst asks to use AutoML for customer churn where target is `true/false`. Which task type should be selected? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select one answer.

## Options
- A. Regression that predicts churn probability and thresholds later in downstream logic. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- B. Classification with traceability controls and rollback readiness. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Forecasting monthly churn-rate trends by customer segment. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.
- D. Clustering customers into behavior cohorts before supervised modeling. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1.

## Rationale Links
[]

---

# Question 96

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q20
- version_id: batch_20260223_s2_01::Q20::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.1|2.1.5
- subsection_titles: Use automated machine learning for tabular data | Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
After AutoML completes, you need to choose a candidate for deployment in a regulated domain. Which process is best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Evaluate top candidates with explainability/fairness checks, then approve model meeting all gates.
- B. Pick top metric model and deploy immediately.
- C. Select model with shortest training time.
- D. Select model with most generated logs.

## Correct
A

## Explanation
Correct Answer: A
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.1|2.1.5.

## Rationale Links
[]

---

# Question 97

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q3
- version_id: batch_20260223_s2_01::Q3::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.4
- subsection_titles: Select and understand training options, including preprocessing and algorithms
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Your dataset has class imbalance and occasional null values in non-critical features. Which training option choice is best? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Disable all preprocessing and optimize only training duration.
- B. Remove all rows with any null value regardless of impact.
- C. Use appropriate preprocessing with imputation and evaluate imbalance-aware metrics.
- D. Convert all features to categorical text.

## Correct
C

## Explanation
Correct Answer: C
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.4.

## Rationale Links
[]

---

# Question 98

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q4
- version_id: batch_20260223_s2_01::Q4::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A model has the best overall AUC, but subgroup false-negative rate differs significantly. What is the best next step before release? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Deploy immediately because AUC is highest.
- B. Export model without further analysis.
- C. Increase compute size and retrain once.
- D. Run fairness and explainability analysis and mitigate disparities.

## Correct
D

## Explanation
Correct Answer: D
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.1.5.

## Rationale Links
[]

---

# Question 99

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q5
- version_id: batch_20260223_s2_01::Q5::v3
- version_number: 3
- question_type: YesNo
- section_number: 2
- subsection_refs: 2.1.5
- subsection_titles: Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
You have the following goal: Promote only models that meet both performance and responsible AI quality gates while preserving traceable governance decisions for each release. Proposed solution: Use leaderboard rank alone as release approval criteria and skip explicit fairness or subgroup-gate checks unless an incident is reported later. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
No

## Explanation
Correct Answer: No | Why Correct: Leaderboard rank alone does not enforce responsible-AI subgroup gates or controlled exception governance. | Why Others Are Wrong: A Yes answer incorrectly treats aggregate rank as sufficient release control for fairness-sensitive promotion. | Concept Anchor: Multi-gate release criteria for responsible AI.

## Rationale Links
[]

---

# Question 100

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q6
- version_id: batch_20260223_s2_01::Q6::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5
- subsection_titles: Track model training by using MLflow
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A training script logs parameters and metrics with MLflow in a workspace run, but downstream audit shows missing artifacts needed for reproducibility and promotion review. You need artifact lineage in the same run context without changing task type or deployment mode. What is the most likely missing step?

## Selection Instruction
Select one answer.

## Options
- A. Log artifacts explicitly in the MLflow run context.
- B. Change MLflow task type to forecasting mode.
- C. Increase MLflow sweep trial count for coverage.
- D. Switch MLflow tracking to batch endpoint mode.

## Correct
A

## Explanation
Correct Answer: A
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5.

## Rationale Links
[]

---

# Question 101

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q7
- version_id: batch_20260223_s2_01::Q7::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.5|2.3.3
- subsection_titles: Track model training by using MLflow | Define the primary metric
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
A sweep job targets `f1_score`, but the script logs metric as `f1`. What should you do? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Keep both names because Azure automatically maps aliases; this can help with make primary metric but does not fully satisfy the required constraints.
- B. Make primary metric name exactly match the logged metric key.
- C. Disable MLflow logging; this can help with make primary metric but does not fully satisfy the required constraints.
- D. Switch optimization to latency; this can help with make primary metric but does not fully satisfy the required constraints.

## Correct
B

## Explanation
Correct Answer: B
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.5|2.3.3.

## Rationale Links
[]

---

# Question 102

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q8
- version_id: batch_20260223_s2_01::Q8::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Your team needs reproducible feature retrieval for both training and inference. Which artifact is most important? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Ad hoc SQL copied into notebooks; this can help with feature retrieval specification but does not fully satisfy the required constraints.
- B. Endpoint scoring URL; this can help with feature retrieval specification but does not fully satisfy the required constraints.
- C. Feature retrieval specification with entity keys and feature set definitions.
- D. Cluster autoscale policy; this can help with feature retrieval specification but does not fully satisfy the required constraints.

## Correct
C

## Explanation
Correct Answer: C
Why Correct: The keyed response is consistent with the expected SingleSelect decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.4.

## Rationale Links
[]

---

# Question 103

## Identity
- status: current
- bank_question_id: batch_20260223_s2_01::Q9
- version_id: batch_20260223_s2_01::Q9::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 2
- subsection_refs: 2.2.4
- subsection_titles: Retrieve features from a feature store to train a model
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_s2_01_answer_key.csv

## Stem
Match each feature-store concept with its purpose. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Point-in-time join
- B. Offline materialization output
- C. Retrieval specification
### Targets
- 1. Prevents leakage by using features available at event time
- 2. Produces training-ready dataset
- 3. Defines feature retrieval logic and entities

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1;B-2;C-3
Why Correct: The keyed response is consistent with the expected DragDropMatching decision logic for the scoped objective.
Why Others Are Wrong: Alternatives conflict with the constraints, required cardinality, or mapping/order semantics in the prompt.
Concept Anchor: 2.2.4.

## Rationale Links
[]

---

# Question 104

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q1
- version_id: batch_20260303_07::Q1::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.4|2.3.2
- subsection_titles: Select the best trial | Define a search space
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Your team runs 60 HyperDrive trials on an imbalanced fraud dataset with fixed compute budget and model-review SLA. The run used primary metric `accuracy`, broad but mostly insensitive ranges, and no metric constraints, so the winning trial has high overall accuracy but poor minority-class recall and weak reproducibility notes. Compliance requires a finalist that is both performance-robust and reviewable.

Which change set is most appropriate for the next sweep configuration?

## Selection Instruction
Select one answer.

## Options
- A. Keep `accuracy` as primary metric, expand every range, and pick the fastest completed trial.
- B. Switch primary metric to recall/F1 aligned to risk goals, tighten ranges around sensitive parameters, and require logged trial metrics/artifacts for review.
- C. Reduce trial count to five, disable logging, and select the most recent checkpoint by timestamp.
- D. Keep search space fixed, optimize for training duration only, and approve any trial above baseline accuracy.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Reframing the objective metric to business risk, tightening sensitive search ranges, and enforcing experiment logging produces a trial winner that is both technically defensible and auditable under constrained compute. | Why Others Are Wrong: A and D optimize convenience signals rather than the right risk metric, and C removes evidence needed for reliable trial comparison. | Concept Anchor: Hyperparameter search should optimize the right objective while preserving reviewable experimental evidence.

## Rationale Links
[]

---

# Question 105

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q2
- version_id: batch_20260303_07::Q2::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.2|2.3.4
- subsection_titles: Define a search space | Select the best trial
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Your team reviews this workspace sweep configuration for a compute-constrained pipeline, and you need meaningful search coverage while preserving reproducibility and objective-aligned trial comparison before endpoint promotion. Select two changes that strengthen the sweep design.

## Selection Instruction
Select two answers.

## Options
- A. Expand single-value `choice` fields into meaningful ranges for sensitive parameters.
- B. Keep all fixed values because reproducibility and exploration are mutually exclusive; this can help with expand single value but does not fully satisfy the required constraints.
- C. Add an early-termination policy and compare top trials on the same validation metric.
- D. Replace metric-based selection with first-completed trial to reduce queue time; this can help with expand single value but does not fully satisfy the required constraints.

## Correct
A;C

## Explanation
Correct Answer: A C | Why Correct: Single-value choices eliminate meaningful search, so sensitive parameters need exploration ranges, and trial evaluation should use shared metric criteria with early-termination controls to compare candidates fairly under budget constraints. | Why Others Are Wrong: B falsely treats reproducibility as incompatible with exploration, and D substitutes queue timing for model quality evidence. | Concept Anchor: Effective sweep design balances exploration breadth, budget policy, and metric-consistent trial selection.

## Rationale Links
[]

---

# Question 106

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q3
- version_id: batch_20260303_08::Q3::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 2
- subsection_refs: 2.3.1|2.3.2|2.3.4
- subsection_titles: Select a sampling method | Define a search space | Define early termination options
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
A team tunes a model with six sensitive hyperparameters under a strict trial budget. Grid search is too expensive, and random search often spends trials in weak regions. They need faster convergence while avoiding premature cancellation of runs that improve after warm-up.

Which strategy best fits?

## Selection Instruction
Select one answer.

## Options
- A. Use Bayesian sampling with delayed early-termination evaluation.
- B. Use exhaustive grid search and terminate trials after first metric report.
- C. Use random sampling with no metric logging until final epoch only.
- D. Use fixed single-value choices for all parameters to maximize reproducibility.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Bayesian sampling focuses trials toward promising regions, and delayed early-termination checks reduce the risk of stopping late-improving runs too soon. | Why Others Are Wrong: B is budget-inefficient, C prevents actionable early policy signals, and D removes exploration needed for optimization. | Concept Anchor: Effective tuning combines informed sampling with calibrated early-stop policies.

## Rationale Links
[]

---

# Question 107

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q4
- version_id: batch_20260303_08::Q4::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 2
- subsection_refs: 2.3.3|2.1.5
- subsection_titles: Define the primary metric | Evaluate an automated machine learning run, including responsible AI guidelines
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
An emergency-triage classifier determines escalation priority for incoming cases. Missed positives can delay care, while excessive false alarms can overload clinicians and degrade response times. Release governance requires clinically aligned metrics, subgroup safety checks, and a documented approval trail. Which actions are required before production promotion?

## Selection Instruction
Select all that apply.

## Options
- A. Use recall/F1-oriented gating because missed positives create high clinical risk.
- B. Approve promotion using aggregate accuracy alone to simplify governance review.
- C. Require subgroup disparity/error-slice review before final release approval.
- D. Delay subgroup analysis until post-deployment monitoring detects an issue.

## Correct
A;C

## Explanation
Correct Answer: A;C | Why Correct: High-risk missed positives justify recall/F1-centric gating, and subgroup disparity checks are required for safe and governed release approval. | Why Others Are Wrong: Aggregate-only approval and deferred subgroup review can hide harmful subgroup failures. | Concept Anchor: Safety-aligned metric and fairness governance gates.

## Rationale Links
[]

---

# Question 108

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q10
- version_id: batch_20260222_02::Q10::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.1|3.1.5
- subsection_titles: Consume data in a job | Define parameters for a job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
A training script works locally but fails in cloud runs because it reads `./data/train.csv`. You need reproducible jobs with explicit input binding and portable paths. Which correction is best?

## Selection Instruction
Select one answer.

## Options
- A. Replace training input with endpoint scoring URI paths.
- B. Copy data into source tree before every job submission.
- C. Declare job input and pass mounted path as runtime argument.
- D. Keep relative paths and increase timeout/retry settings.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Declared job inputs with runtime-mounted paths provide portable, reproducible cloud execution. | Why Others Are Wrong: Relative/local-copy patterns are fragile and non-portable. | Concept Anchor: Explicit input binding in jobs.

## Rationale Links
[]

---

# Question 109

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q11
- version_id: batch_20260222_02::Q11::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.1.3|3.1.6
- subsection_titles: Configure an environment for a job run | Run a script as a job
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Install packages interactively on compute instance before each run; this can help with version azure environment but does not fully satisfy the required constraints.
- B. Store `pip freeze` in notebook markdown only; this can help with version azure environment but does not fully satisfy the required constraints.
- C. Use latest package versions each time for freshness; this can help with version azure environment but does not fully satisfy the required constraints.
- D. Pin and version the Azure ML environment used by the job.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Configure an environment for a job run | Run a script as a job.

Why Others Are Wrong:
- A: 'Install packages interactively on compute instance before each run.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- B: 'Store `pip freeze` in notebook markdown only.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.
- C: 'Use latest package versions each time for freshness.' does not best satisfy the constraints in the stem for Configure an environment for a job run | Run a script as a job.

Concept Anchor: For Configure an environment for a job run | Run a script as a job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Two team members run the same script and get different results due to package drift. Which practice best improves reproducibility?).

## Rationale Links
[]

---

# Question 110

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q12
- version_id: batch_20260222_02::Q12::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 3
- subsection_refs: 3.2.2|3.2.3
- subsection_titles: Create a pipeline | Pass data between steps in a pipeline
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Pass artifacts through explicit component output/input bindings.
- B. Use hard-coded shared storage paths across all components; this can help with pass artifacts through but does not fully satisfy the required constraints.
- C. Use environment variables to infer previous step paths; this can help with pass artifacts through but does not fully satisfy the required constraints.
- D. Merge all steps into one script to avoid outputs; this can help with pass artifacts through but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Create a pipeline | Pass data between steps in a pipeline.

Why Others Are Wrong:
- B: 'Use hard-coded shared storage paths across all components.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- C: 'Use environment variables to infer previous step paths.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.
- D: 'Merge all steps into one script to avoid outputs.' does not best satisfy the constraints in the stem for Create a pipeline | Pass data between steps in a pipeline.

Concept Anchor: For Create a pipeline | Pass data between steps in a pipeline, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: In a pipeline, preprocessing output path is manually retyped in training step arguments, causing intermittent path mismatches. What is the most robust design?).

## Rationale Links
[]

---
