# 01 Questions Current (Part 4/4)

- records in this file: 55
- status bucket: current

---

# Question 166

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q17
- version_id: batch_20260222_02::Q17::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You need to determine whether a rewritten system prompt improves groundedness in a governed workspace flow. The experiment must isolate prompt effects, keep model settings fixed, and preserve step-level tracing for audit. Which design is best?

## Selection Instruction
Select one answer.

## Options
- A. Keep model/settings fixed, compare prompt variants, and inspect traces.
- B. Change prompt, model, and temperature together for maximum gain.
- C. Compare only latency metrics and skip output review.
- D. Disable tracing to avoid observer effects.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Define and track prompt variants | Use tracing to evaluate your flow.

Why Others Are Wrong:
- B: 'Change prompt, model, and temperature together for maximum gain.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.
- C: 'Compare only latency metrics and skip output review.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.
- D: 'Disable tracing to avoid observer effects.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.

Concept Anchor: For Define and track prompt variants | Use tracing to evaluate your flow, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You need to determine whether a rewritten system prompt improves groundedness. Which experiment design is best?).

## Rationale Links
[]

---

# Question 167

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q18
- version_id: batch_20260222_02::Q18::v5
- version_number: 5
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round8_final4_closeout
- created_utc: 2026-03-08 12:14:04
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
Which actions are part of robust RAG data preparation? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk. Decisions must remain valid across CI/CD promotion gates, rollback drills, and compliance audits. Choose the option set that satisfies all constraints while preserving reproducibility and rollback safety.

## Selection Instruction
Select all that apply.

## Options
- A. Remove boilerplate/noise and normalize source text. with explicit constraints for reproducibility, traceability, and rollback safety.
- B. Chunk content using semantic or overlap-aware strategy. with explicit constraints for reproducibility, traceability, and rollback safety.
- C. Store chunk metadata such as source and section identifiers. with explicit constraints for reproducibility, traceability, and rollback safety.
- D. Generate embeddings only at query time and skip vector indexing during ingestion. This still relies on mutable environment versions, ad-hoc runtime changes, or missing source-control traceability.

## Correct
A;B;C

## Explanation
Correct Answer: A;B;C;D

Why Correct: This answer is consistent with MultiSelect requirements ('Select all that apply.') and aligns with the Azure AI/ML concept in Prepare data for RAG, including cleaning, chunking, and embedding.

Why Others Are Wrong: Not applicable for this keyed response.

Concept Anchor: For Prepare data for RAG, including cleaning, chunking, and embedding, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Which actions are part of robust RAG data preparation?).

## Rationale Links
[]

---

# Question 168

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q19
- version_id: batch_20260222_02::Q19::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
You need hybrid retrieval with semantic ranking and metadata filters by `region`. Which index configuration best supports this?

## Selection Instruction
Select one answer.

## Options
- A. Keep only vector field and filter by prompt instructions.
- B. Include vector field and configure `region` as filterable metadata.
- C. Store metadata inside plain text body only.
- D. Avoid schema fields and depend on default parser behavior.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Configure an Azure AI Search-based index store.

Why Others Are Wrong:
- A: 'Keep only vector field and filter by prompt instructions.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.
- C: 'Store metadata inside plain text body only.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.
- D: 'Avoid schema fields and depend on default parser behavior.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.

Concept Anchor: For Configure an Azure AI Search-based index store, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You need hybrid retrieval with semantic ranking and metadata filters by `region`. Which index configuration best supports this?).

## Rationale Links
[]

---

# Question 169

## Identity
- status: current
- bank_question_id: batch_20260222_02::Q20
- version_id: batch_20260222_02::Q20::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_02_answer_key.csv

## Stem
```python job = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:chat_train:2", "validation_data": "azureml:chat_val:2" } # Observed: # - train loss decreases # - validation loss worsens after early epochs ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. Decrease epochs
- B. Increase epochs significantly
### ___2___
- A. Increase learning rate sharply
- B. Keep validated conservative learning rate

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Run a fine-tuning job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Run a fine-tuning job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```python job = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:chat_train:2", "validation_data": "azureml:chat_val:2" } # Observed: # - train loss decreases ).

## Rationale Links
[]

---

# Question 170

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q15
- version_id: batch_20260222_03::Q15::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You need managed deployment for a generative model with enterprise API governance, predictable scaling, and low operational overhead in an Azure workspace. The solution must support production traffic patterns without custom infrastructure maintenance. Which choice is best?

## Selection Instruction
Select one answer.

## Options
- A. Global Standard model-catalog deployment with managed scaling.
- B. Manual VM deployment with custom app-managed scaling.
- C. Static blob hosting with app-layer request handling.
- D. Batch endpoint deployment for interactive chat traffic.

## Correct
A

## Explanation
Correct Answer: A

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Select and deploy a language model from the model catalog.

Why Others Are Wrong:
- B: 'Manual VM hosting with custom Flask app only.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.
- C: 'Blob storage static hosting.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.
- D: 'Batch endpoint for chat requests.' does not best satisfy the constraints in the stem for Select and deploy a language model from the model catalog.

Concept Anchor: For Select and deploy a language model from the model catalog, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You need managed deployment for a generative model with enterprise-ready API access and reduced ops burden. Which choice is best?).

## Rationale Links
[]

---

# Question 171

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q16
- version_id: batch_20260222_03::Q16::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: iter3_round4_ssms_residual_closeout
- created_utc: 2026-03-08 11:49:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You must shortlist models for multilingual customer support. Which evidence should be prioritized first? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Number of training GPUs reported; this partially addresses relevant benchmark leaderboard but misses one required constraint.
- B. Relevant benchmark/leaderboard performance for multilingual tasks.
- C. Newest release timestamp only; this partially addresses relevant benchmark leaderboard but misses one required constraint.
- D. Highest context window only; this partially addresses relevant benchmark leaderboard but misses one required constraint.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Compare language models using benchmarks.

Why Others Are Wrong:
- A: 'Number of training GPUs reported.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.
- C: 'Newest release timestamp only.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.
- D: 'Highest context window only.' does not best satisfy the constraints in the stem for Compare language models using benchmarks.

Concept Anchor: For Compare language models using benchmarks, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You must shortlist models for multilingual customer support. Which evidence should be prioritized first?).

## Rationale Links
[]

---

# Question 172

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q17
- version_id: batch_20260222_03::Q17::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You are comparing two prompt variants for grounded answers in the same workspace, and leadership requires a fair experiment with reproducible evidence before endpoint rollout. You must isolate prompt impact from model and temperature changes while preserving trace-based diagnostics. What should you do?

## Selection Instruction
Select one answer.

## Options
- A. Evaluate only with one anecdotal example.
- B. Change model deployment and prompt together.
- C. Keep model and parameters fixed, vary prompt, and compare traces.
- D. Turn off tracing to reduce latency.

## Correct
C

## Explanation
Correct Answer: C

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Define and track prompt variants | Use tracing to evaluate your flow.

Why Others Are Wrong:
- A: 'Evaluate only with one anecdotal example.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.
- B: 'Change model deployment and prompt together.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.
- D: 'Turn off tracing to reduce latency.' does not best satisfy the constraints in the stem for Define and track prompt variants | Use tracing to evaluate your flow.

Concept Anchor: For Define and track prompt variants | Use tracing to evaluate your flow, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: You want to compare two system prompts for grounded answers while keeping the experiment fair. What should you do?).

## Rationale Links
[]

---

# Question 173

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q18
- version_id: batch_20260222_03::Q18::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
For a RAG pipeline, which steps should be completed before retrieval evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select two answers.

## Options
- A. Normalize source text and remove irrelevant boilerplate.
- B. Chunk content and preserve metadata per chunk.
- C. Disable embeddings and use lexical search only; this can help with normalize source text but does not fully satisfy the required constraints.
- D. Skip document-level identifiers; this can help with normalize source text but does not fully satisfy the required constraints.

## Correct
A;B

## Explanation
Correct Answer: A;B

Why Correct: This answer is consistent with MultiSelect requirements ('Select two answers.') and aligns with the Azure AI/ML concept in Prepare data for RAG, including cleaning, chunking, and embedding.

Why Others Are Wrong:
- C: 'Disable embeddings and use lexical search only.' does not best satisfy the constraints in the stem for Prepare data for RAG, including cleaning, chunking, and embedding.
- D: 'Skip document-level identifiers.' does not best satisfy the constraints in the stem for Prepare data for RAG, including cleaning, chunking, and embedding.

Concept Anchor: For Prepare data for RAG, including cleaning, chunking, and embedding, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: For a RAG pipeline, which steps should be completed before retrieval evaluation?).

## Rationale Links
[]

---

# Question 174

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q19
- version_id: batch_20260222_03::Q19::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
Your solution needs vector search plus metadata filtering by `product_line`. Which index design is correct? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Use vector field only and perform filtering in prompts.
- B. Avoid schema definitions to keep ingestion fast.
- C. Store metadata exclusively in external files.
- D. Configure vector field and mark `product_line` as filterable.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: This answer is consistent with SingleSelect requirements ('Select one answer.') and aligns with the Azure AI/ML concept in Configure an Azure AI Search-based index store.

Why Others Are Wrong:
- A: 'Use vector field only and perform filtering in prompts.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.
- B: 'Avoid schema definitions to keep ingestion fast.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.
- C: 'Store metadata exclusively in external files.' does not best satisfy the constraints in the stem for Configure an Azure AI Search-based index store.

Concept Anchor: For Configure an Azure AI Search-based index store, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: Your solution needs vector search plus metadata filtering by `product_line`. Which index design is correct?).

## Rationale Links
[]

---

# Question 175

## Identity
- status: current
- bank_question_id: batch_20260222_03::Q20
- version_id: batch_20260222_03::Q20::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260222_03_answer_key.csv

## Stem
You are fine-tuning a model where validation loss rises while training loss keeps falling, and release governance requires controlling overfitting before promotion. Complete the placeholders to choose a conservative stabilization strategy.

```python
config = {
  "epochs": ___1___,
  "learning_rate": ___2___,
  "train_data": "azureml:dialog_train:5",
  "validation_data": "azureml:dialog_val:5"
}
# Observation:
# validation loss starts increasing while training loss keeps decreasing
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. Reduce epochs to limit overfitting drift
- B. Increase epochs to force memorization
### ___2___
- A. Increase learning rate aggressively
- B. Keep conservative validated learning rate

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A;___2___=B

Why Correct: This answer is consistent with HotspotCodeCompletion requirements ('Select the correct option for each placeholder.') and aligns with the Azure AI/ML concept in Run a fine-tuning job.

Why Others Are Wrong: Alternative mappings/orders/placeholders conflict with the keyed structure for this hotspotcodecompletion item.

Concept Anchor: For Run a fine-tuning job, choose the option pattern that satisfies the operational constraints in the prompt (prompt focus: ```python config = { "epochs": ___1___, "learning_rate": ___2___, "train_data": "azureml:dialog_train:5", "validation_data": "azureml:dialog_val:5" } # Observation: # validation lo).

## Rationale Links
[]

---

# Question 176

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q16
- version_id: batch_20260223_01::Q16::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:12:56
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
A team needs enterprise-grade chat-model hosting with managed scaling, access controls, endpoint lifecycle governance, and minimal infrastructure overhead. They also require versioned promotion and rollback control. Which option best matches these constraints?

## Selection Instruction
Select one answer.

## Options
- A. Deploy from model catalog to a managed online endpoint with governance controls.
- B. Host only on self-managed VMs and control scaling manually.
- C. Use a batch endpoint as the primary runtime for interactive chat traffic.
- D. Store prompts externally and skip formal model-serving deployment.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Managed online endpoints from catalog models provide enterprise controls, governed versioning, and minimal infra burden. | Why Others Are Wrong: VM-only, batch-first, or no-deployment approaches fail interactive managed-serving requirements. | Concept Anchor: Managed chat model hosting.

## Rationale Links
[]

---

# Question 177

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q17
- version_id: batch_20260223_01::Q17::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
You are comparing two prompt variants and need a fair experiment in a shared workspace pipeline. You must hold model settings stable, evaluate the same dataset, and preserve trace evidence for review before any endpoint change. Which setup is best?

## Selection Instruction
Select one answer.

## Options
- A. Change model deployment and prompts at the same time.
- B. Keep model settings fixed and compare prompt traces on the same test set.
- C. Use one anecdotal example per prompt.
- D. Disable tracing to simplify logs.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Holding model settings constant isolates prompt effects and tracing supports fair comparison. | Why Others Are Wrong: A introduces confounding changes and C and D weaken evaluation evidence. | Concept Anchor: Prompt variant experiment design.

## Rationale Links
[]

---

# Question 178

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q18
- version_id: batch_20260223_01::Q18::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Which preparation tasks should be completed before retrieval testing? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select two answers.

## Options
- A. Clean text and remove boilerplate noise.
- B. Chunk documents and preserve metadata per chunk.
- C. Skip embeddings and rely only on random sampling.
- D. Remove all source identifiers.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Cleaning and chunking with metadata are prerequisite RAG preparation steps. | Why Others Are Wrong: C and D degrade retrieval quality and traceability. | Concept Anchor: RAG data preparation pipeline.

## Rationale Links
[]

---

# Question 179

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q19
- version_id: batch_20260223_01::Q19::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Your workspace retrieval system requires vector similarity while enforcing filters by `region` and `product_line` for governance. You must keep semantic relevance and deterministic query constraints in the same index schema. Which design is correct?

## Selection Instruction
Select one answer.

## Options
- A. Store metadata externally and keep index schema minimal.
- B. Use vector search only and apply filters in prompt text.
- C. Create vector fields and mark `region` as filterable.
- D. Disable schema fields to improve ingestion speed.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Vector field plus filterable metadata enables similarity retrieval with structured constraints. | Why Others Are Wrong: B pushes filtering to prompts C fragments metadata and D removes needed schema. | Concept Anchor: Azure AI Search vector index design.

## Rationale Links
[]

---

# Question 180

## Identity
- status: current
- bank_question_id: batch_20260223_01::Q20
- version_id: batch_20260223_01::Q20::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 21:32:15
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_01_answer_key.csv

## Stem
Which actions are most appropriate when validation loss increases while training loss keeps decreasing while ensuring reproducibility across reruns and auditable configuration changes?

## Selection Instruction
Select all that apply.

## Options
- A. Increase regularization and monitor validation metrics.
- B. Ignore validation loss and optimize only training loss.
- C. Reduce epochs or add early stopping.
- D. Evaluate checkpoint quality and stop when generalization degrades.

## Correct
A;C;D

## Explanation
Correct Answer: A, C, D

Why Correct: A, C, and D are the expected responses to an overfitting signal where validation loss rises while training loss falls. A is correct because stronger regularization and explicit validation monitoring constrain memorization and improve generalization. C is correct because reducing epochs or using early stopping limits continued over-training once validation quality degrades. D is correct because checkpoint evaluation lets teams keep the best generalizing model state instead of the final epoch by default.

These actions are complementary: they combine prevention (regularization), control (early stopping), and evidence-based model selection (checkpoint review). Together they satisfy governance expectations that overfitting is detected and mitigated before promotion.

Why Others Are Wrong: B: Ignoring validation loss and optimizing only training loss is a textbook anti-pattern in model governance. When validation worsens, continuing unchanged typically increases overfitting risk and produces models that look strong in development logs but fail under real-world data shift. It also weakens audit posture because no credible mitigation is documented despite a clear warning signal. A production-safe response requires acting on validation evidence, not suppressing it.

Concept Anchor: Use a three-step overfitting response policy: detect with validation trends, mitigate with regularization/early stopping, and select based on best validation checkpoint. If training and validation diverge, promotion should pause until a documented mitigation path is applied and validated.

## Rationale Links
[]

---

# Question 181

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q16
- version_id: batch_20260223_02::Q16::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You need enterprise-managed API serving for a foundation model with minimal infrastructure work. Which path is best? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Deploy a supported catalog model to a managed endpoint.
- B. Build custom GPU VM serving stack for every team; this can help with deploy supported catalog but does not fully satisfy the required constraints.
- C. Use batch endpoints for conversational real-time use; this can help with deploy supported catalog but does not fully satisfy the required constraints.
- D. Skip deployment and call local files; this can help with deploy supported catalog but does not fully satisfy the required constraints.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Managed catalog deployment provides production-ready serving with lower operations overhead. | Why Others Are Wrong: B adds heavy ops burden and C and D do not fit real-time managed serving needs. | Concept Anchor: Model catalog deployment strategy.

## Rationale Links
[]

---

# Question 182

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q17
- version_id: batch_20260223_02::Q17::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You are testing two prompt templates. Which setup produces the fairest comparison? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Evaluate with a single hand-picked prompt input.
- B. Keep model and generation parameters fixed, then compare trace outcomes.
- C. Change model and prompt together for each run.
- D. Disable trace capture to reduce cost.

## Correct
B

## Explanation
Correct Answer: B

Why Correct: B is correct because fair prompt-template comparison requires isolation of variables. Keeping the model and generation parameters fixed while comparing trace outcomes ensures that observed quality differences can be attributed to prompt changes rather than hidden runtime changes. Trace capture also provides the diagnostic evidence needed to explain behavior, troubleshoot regressions, and defend decisions in review.

This setup supports reproducibility and governance simultaneously: same model, same parameter regime, same evaluation basis, and observable execution evidence. That is the minimum standard for controlled prompt experimentation in production-oriented Azure ML or Azure OpenAI workflows.

Why Others Are Wrong: A: Evaluating with a single hand-picked input creates sampling bias and cannot support a fair, reproducible comparison.

C: Changing model and prompt together introduces confounding variables, so you cannot determine whether outcome differences came from prompt design or model behavior changes.

D: Disabling trace capture removes crucial observability evidence and weakens both debugging and compliance posture, even if it appears cheaper in the short term.

These alternatives undermine either experimental validity, diagnostic quality, or governance traceability.

Concept Anchor: Prompt experiments should follow controlled isolation: change one variable, keep model and parameters fixed, compare on consistent inputs, and retain trace evidence. If multiple variables change at once or traces are removed, treat conclusions as non-defensible and do not promote.

## Rationale Links
[]

---

# Question 183

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q18
- version_id: batch_20260223_02::Q18::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
Which tasks are required before building retrieval evaluation sets? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
- A. Chunk content with metadata retained. with explicit validation checkpoints and operational safeguards.
- B. Remove document provenance identifiers; this partially addresses chunk content with but misses one required constraint.
- C. Clean and normalize source text. with monitored quality gates and governance checks.
- D. Generate embeddings for indexed chunks. with explicit validation checkpoints and operational safeguards.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: RAG prep needs cleaned text, chunk metadata, and embeddings for effective retrieval tests. | Why Others Are Wrong: C harms provenance and downstream analysis. | Concept Anchor: RAG preparation prerequisites.

## Rationale Links
[]

---

# Question 184

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q19
- version_id: batch_20260223_02::Q19::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
You need semantic vector retrieval and strict metadata filtering by `product`. What should you configure?

## Selection Instruction
Select one answer.

## Options
- A. Dynamic schema with no declared filterable fields.
- B. Vector field only; apply product filter in system prompt.
- C. Vector field plus `product` marked filterable in index schema.
- D. Separate metadata file outside the index.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Vector plus filterable metadata fields supports semantic retrieval with structured constraints. | Why Others Are Wrong: B C and D weaken correctness or query capability. | Concept Anchor: Azure AI Search index schema design.

## Rationale Links
[]

---

# Question 185

## Identity
- status: current
- bank_question_id: batch_20260223_02::Q20
- version_id: batch_20260223_02::Q20::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_02_answer_key.csv

## Stem
During fine-tuning, training loss steadily decreases, but validation loss has increased for the last four checkpoints. Your team must deliver a model this week, but governance requires evidence that overfitting is actively mitigated before promotion.

What are the best responses?

## Selection Instruction
Select two answers.

## Options
- A. Ignore validation because training loss is lower.
- B. Increase regularization or reduce epochs.
- C. Stop early and keep the best validation checkpoint.
- D. Increase model size immediately without diagnosis.

## Correct
B;C

## Explanation
Correct Answer: B, C

Why Correct: B and C are the best responses because they directly address the observed overfitting pattern in the scenario. B is correct: increasing regularization or reducing epochs limits excessive fit to training noise and helps recover generalization. C is correct: early stopping with best-validation checkpoint selection preserves the model state with strongest out-of-sample behavior instead of blindly using the latest checkpoint.

These actions satisfy governance expectations for active mitigation because they are measurable, reproducible, and tied to validation evidence. They also support delivery pressure this week by giving a practical path to stabilize quality quickly without hiding risk signals.

Why Others Are Wrong: A: Ignoring validation because training loss is lower is unsafe; it treats overfitting evidence as irrelevant and increases deployment risk.

D: Increasing model size immediately without diagnosis often makes overfitting worse, raises compute cost, and delays root-cause correction.

Both options fail governance intent because they avoid targeted mitigation and reduce confidence that promotion decisions are evidence-based. A defensible response must react to validation trends directly and preserve traceable reasoning for release review.

Concept Anchor: For fine-tuning promotion gates, prioritize validation-driven controls: regularize when curves diverge, stop early, and select the best validation checkpoint. Do not ship based on training loss alone. If mitigation is not explicit and traceable, treat the model as not promotion-ready.

## Rationale Links
[]

---

# Question 186

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q11
- version_id: batch_20260223_03::Q11::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Which approach best supports managed enterprise deployment of a foundation model? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Choose the single best option that satisfies all constraints and avoids hidden operational trade-offs.

## Selection Instruction
Select one answer.

## Options
- A. Keep model local with no endpoint.
- B. Build custom VM serving from scratch for every team.
- C. Use only batch inference for interactive chat.
- D. Deploy a supported model from the model catalog to a managed endpoint.

## Correct
D

## Explanation
Correct Answer: D | Why Correct: Managed catalog deployment meets enterprise hosting needs with lower ops burden. | Why Others Are Wrong: B is operationally heavy and C and D do not support managed real-time serving. | Concept Anchor: Managed LLM deployment path.

## Rationale Links
[]

---

# Question 187

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q12
- version_id: batch_20260223_03::Q12::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
When shortlisting models for multilingual support scenarios, what evidence should carry most weight first? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Relevant benchmark performance for multilingual tasks. with explicit validation checkpoints and operational safeguards.
- B. Newest release date only; this partially addresses relevant benchmark performance but misses one required constraint.
- C. Highest parameter count only; this partially addresses relevant benchmark performance but misses one required constraint.
- D. Longest context window only; this partially addresses relevant benchmark performance but misses one required constraint.

## Correct
A

## Explanation
Correct Answer: A | Why Correct: Task-relevant multilingual benchmark evidence is strongest for model selection. | Why Others Are Wrong: B C and D are weak single-factor proxies. | Concept Anchor: Benchmark-driven model comparison.

## Rationale Links
[]

---

# Question 188

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q13
- version_id: batch_20260223_03::Q13::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Which steps are appropriate for fair prompt-variant evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select two answers.

## Options
- A. Keep model deployment and parameters fixed.
- B. Compare traces over the same evaluation dataset.
- C. Change model and prompt together each run.
- D. Use only one anecdotal test query.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Controlled variables and shared eval sets are required for fair prompt comparisons. | Why Others Are Wrong: C introduces confounding and D lacks sufficient evidence. | Concept Anchor: Prompt variant experimental rigor.

## Rationale Links
[]

---

# Question 189

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q14
- version_id: batch_20260223_03::Q14::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
You are designing an Azure AI Search index for RAG where retrieval must support vector similarity and deterministic metadata filtering by product and region while preserving lexical quality. Complete the placeholder so metadata fields can participate in governance filters at query time.

```json
{
  "fields": [
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "product", "type": "Edm.String", "___1___": true},
    {"name": "content", "type": "Edm.String", "searchable": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. filterable
- B. searchableOnly
- C. retrievableOnly

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata fields must be marked filterable to support deterministic query-time filtering policies. | Why Others Are Wrong: Searchable/retrievable settings do not substitute for filter semantics. | Concept Anchor: Azure AI Search index field capabilities.

## Rationale Links
[]

---

# Question 190

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q15
- version_id: batch_20260223_03::Q15::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Match each RAG preparation step to its primary purpose. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Cleaning and normalization
- B. Chunking with metadata
- C. Embedding generation
### Targets
- 1. Remove noisy boilerplate and harmonize text
- 2. Preserve retrievable context boundaries and provenance
- 3. Represent chunk semantics for vector retrieval

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Cleaning removes noise, chunk metadata preserves context, embeddings power vector similarity. | Why Others Are Wrong: Incorrect mapping breaks retrieval quality foundations. | Concept Anchor: RAG data preparation roles.

## Rationale Links
[]

---

# Question 191

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q16
- version_id: batch_20260223_03::Q16::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:03:51
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Your retrieval system requires vector search with strict metadata filters by `region` and `product_line`, and the index must support both similarity quality and deterministic policy constraints. Which design is best?

## Selection Instruction
Select one answer.

## Options
- A. Use external metadata files and keep index schema minimal.
- B. Define vector field and mark metadata fields as filterable.
- C. Use vector retrieval only and apply metadata rules in prompts.
- D. Disable schema metadata fields to optimize ingestion only.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Vector field with filterable metadata is required for hybrid semantic + structured retrieval. | Why Others Are Wrong: B C and D undermine index query capability or maintainability. | Concept Anchor: Index schema for vector + filters.

## Rationale Links
[]

---

# Question 192

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q17
- version_id: batch_20260223_03::Q17::v2
- version_number: 2
- question_type: YesNo
- section_number: 4
- subsection_refs: 4.2.5
- subsection_titles: Use tracing to evaluate your flow
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
You have the following goal:
Diagnose where answer quality drops in a multi-step prompt-flow pipeline while preserving reproducible evidence for deployment review.

Proposed solution:
Enable tracing and inspect per-step inputs, outputs, and latency, and correlate failures with node-level compute behavior before endpoint changes.

Does the solution meet the goal?

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: Tracing surfaces per-step behavior and latency needed for root-cause analysis in flows. | Why Others Are Wrong: No contradicts the direct diagnostic value of traces. | Concept Anchor: Trace-based flow evaluation.

## Rationale Links
[]

---

# Question 193

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q18
- version_id: batch_20260223_03::Q18::v4
- version_number: 4
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Validation loss rises while training loss falls after epoch 4. Which actions are appropriate? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
- A. Increase regularization and apply early stopping based on validation metrics.
- B. Continue training unchanged because training loss is still decreasing; this can help with increase regularization apply but does not fully satisfy the required constraints.
- C. Augment data or adjust sampling to improve generalization.
- D. Reduce model capacity or tune dropout to limit overfitting.

## Correct
A;C;D

## Explanation
Correct Answer: A, C, D

Why Correct: A, C, and D are the right interventions when validation loss rises while training loss continues to improve, because that pattern signals overfitting risk. A is correct: regularization plus validation-driven early stopping directly counter memorization behavior. C is correct: data augmentation or sampling adjustments can improve generalization under distribution limitations. D is correct: reducing model capacity or tuning dropout can lower variance and improve robustness on unseen data.

Together, these options form a practical mitigation stack across optimization, data strategy, and model complexity control. That is stronger than relying on one tactic and better aligned with governance expectations for evidence-based fine-tuning decisions.

Why Others Are Wrong: B: Continuing training unchanged because training loss is still decreasing ignores the key warning signal: validation quality is already degrading. This behavior usually deepens overfitting, increases promotion risk, and produces models that underperform in real inference contexts despite apparently good training metrics. From a governance standpoint, it is difficult to justify shipping when known degradation signals were explicitly observed and not mitigated. A safer process responds to validation evidence with controlled corrective actions before release.

Concept Anchor: When train and validation curves diverge, treat it as an explicit overfitting incident. Apply mitigation across three levers: optimization controls (regularization/early stop), data strategy (augmentation/sampling), and model complexity tuning. Promote only after validation behavior stabilizes and mitigation evidence is documented.

## Rationale Links
[]

---

# Question 194

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q19
- version_id: batch_20260223_03::Q19::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
What is the strongest reason to keep document/source IDs attached to chunks in RAG data? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Choose the single best option that satisfies all constraints and avoids creating downstream operational risk.

## Selection Instruction
Select one answer.

## Options
- A. It guarantees perfect model answers.
- B. It speeds GPU provisioning.
- C. It supports citation, traceability, and targeted updates.
- D. It removes the need for embeddings.

## Correct
C

## Explanation
Correct Answer: C | Why Correct: Source IDs enable citation, auditability, and efficient update propagation in RAG systems. | Why Others Are Wrong: B C and D are incorrect or exaggerated claims. | Concept Anchor: Provenance in RAG pipelines.

## Rationale Links
[]

---

# Question 195

## Identity
- status: current
- bank_question_id: batch_20260223_03::Q20
- version_id: batch_20260223_03::Q20::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.1.1|4.2.2
- subsection_titles: Select and deploy a language model from the model catalog | Define and track prompt variants
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-04 22:09:23
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_03_answer_key.csv

## Stem
Your team is rolling out a new prompt variant for a customer-support copilot on a managed endpoint. Arrange the release workflow so prompt impact is isolated from model settings, safety review is explicit, and production behavior is monitored after gated deployment.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Define baseline and candidate prompt variants with fixed success criteria.
- B. Run controlled evaluation with frozen model/temperature settings.
- C. Review quality and safety results, then approve one variant.
- D. Deploy the approved prompt configuration to the managed endpoint.
- E. Monitor production outcomes and incident signals post-release.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Prompt rollout must isolate variable changes, apply quality/safety gating, then deploy and monitor. | Why Others Are Wrong: Reordered sequences skip controlled comparison or governance review. | Concept Anchor: Prompt-change release governance.

## Rationale Links
[]

---

# Question 196

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q11
- version_id: batch_20260223_04::Q11::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which steps are required before retrieval-quality evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
- A. Skip chunking and evaluate retrieval quality directly on raw documents.
- B. Clean and normalize source content to reduce noisy retrieval signals.
- C. Chunk content with stable boundaries and keep source metadata.
- D. Generate embeddings for the chunked corpus before running retrieval evaluation.

## Correct
B;C;D

## Explanation
Correct Answer: B C D | Why Correct: Cleaning, chunking with metadata, and embeddings are prerequisites for retrieval evaluation. | Why Others Are Wrong: D removes provenance needed for traceability. | Concept Anchor: RAG preparation prerequisites.

## Rationale Links
[]

---

# Question 197

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q12
- version_id: batch_20260223_04::Q12::v5
- version_number: 5
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```json {"name":"product","type":"Edm.String","___1___":true} ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. filterable
- B. sortable

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filtering requires fields marked `filterable`. | Why Others Are Wrong: B is not the field capability needed for filtering queries. | Concept Anchor: Azure AI Search filter configuration.

## Rationale Links
[]

---

# Question 198

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q13
- version_id: batch_20260223_04::Q13::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the controlled prompt-evaluation process. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Define baseline and candidate prompts.
- B. Keep model/deployment parameters fixed.
- C. Run evaluation set and collect traces.
- D. Compare outcomes and select candidate.
- E. Deploy approved prompt and monitor.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Controlled prompt testing requires fixed settings, trace-based evaluation, decision, then deployment. | Why Others Are Wrong: Reordered steps introduce confounds or skip governance checks. | Concept Anchor: Prompt experiment governance.

## Rationale Links
[]

---

# Question 199

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q14
- version_id: batch_20260223_04::Q14::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Match each selection criterion with the strongest interpretation. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Task-relevant benchmark score
- B. Safety/performance trade-off evidence
- C. Latency and cost profile
### Targets
- 1. Measures fit to intended workload
- 2. Indicates operational risk posture
- 3. Estimates serving feasibility at scale

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Benchmark fit, safety trade-off evidence, and cost-latency profile map to selection priorities. | Why Others Are Wrong: Incorrect mapping weakens model-selection reasoning. | Concept Anchor: Benchmark-based model evaluation.

## Rationale Links
[]

---

# Question 200

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q15
- version_id: batch_20260223_04::Q15::v2
- version_number: 2
- question_type: YesNo
- section_number: 4
- subsection_refs: 4.2.5
- subsection_titles: Use tracing to evaluate your flow
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
You have the following goal: Locate which prompt-flow step causes factual grounding failures. Proposed solution: Enable tracing and compare step-level inputs/outputs on failing cases. Does the solution meet the goal? Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Answer based on whether the proposal satisfies the technical and governance constraints in this scenario.

## Selection Instruction
Select one answer.

## Options
- Yes
- No

## Correct
Yes

## Explanation
Correct Answer: Yes | Why Correct: Step-level traces directly support diagnosing where grounding failures occur. | Why Others Are Wrong: No contradicts tracing purpose in flow diagnostics. | Concept Anchor: Trace-guided failure analysis.

## Rationale Links
[]

---

# Question 201

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q16
- version_id: batch_20260223_04::Q16::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: iter3_round1_td_retirement
- created_utc: 2026-03-07 11:05:18
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Validation loss rises while training loss falls after several epochs in a scheduled training pipeline. You must address overfitting risk while preserving evaluation rigor and avoiding premature deployment decisions. Which actions are appropriate?

## Selection Instruction
Select two answers.

## Options
- A. Enable early stopping based on validation metrics.
- B. Reduce epochs or increase regularization strength.
- C. Ignore validation drift and continue unchanged training; this can help with enable early stopping but does not fully satisfy the required constraints.
- D. Re-check split integrity and leakage before promotion; this can help with enable early stopping but does not fully satisfy the required constraints.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Overfitting signals call for early stopping and regularization/epoch adjustments. | Why Others Are Wrong: C ignores generalization and D is supportive but secondary to immediate control actions for two-answer instruction. | Concept Anchor: Fine-tuning overfitting response.

## Rationale Links
[]

---

# Question 202

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q17
- version_id: batch_20260223_04::Q17::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
```yaml deployment: model: ___1___ endpoint_type: ___2___ ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. random local file path
- B. supported model-catalog asset
### ___2___
- A. managed online endpoint
- B. notebook cell output

## Correct
___1___=B;___2___=A

## Explanation
Correct Answer: ___1___=B ___2___=A | Why Correct: Managed deployment uses supported catalog models and managed online endpoints. | Why Others Are Wrong: Local files and notebook outputs are not valid deployment primitives. | Concept Anchor: Enterprise-ready model deployment setup.

## Rationale Links
[]

---

# Question 203

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q18
- version_id: batch_20260223_04::Q18::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Arrange the RAG data-preparation sequence. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Clean and normalize source content.
- B. Chunk documents and attach metadata.
- C. Generate embeddings for chunks.
- D. Index vectors and metadata.
- E. Run retrieval-quality evaluation.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: RAG readiness follows clean, chunk, embed, index, then evaluate. | Why Others Are Wrong: Other orders produce incomplete or low-quality retrieval setup. | Concept Anchor: RAG pipeline sequencing.

## Rationale Links
[]

---

# Question 204

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q19
- version_id: batch_20260223_04::Q19::v7
- version_number: 7
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: session24_nearpass_gap_le_4
- created_utc: 2026-03-05 01:41:56
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
A production RAG system must balance semantic relevance, lexical fallback, tenant/date policy filtering, and citation-grade provenance. Match each index design choice to its primary retrieval or governance role. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Match each item to the target that preserves end-to-end correctness and traceability across the workflow.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Vector field configuration
- B. Filterable metadata field
- C. Analyzer and searchable text settings
- D. Semantic ranker profile
- E. Source/citation field
### Targets
- 1. Improves semantic relevance ranking
- 2. Enables nearest-neighbor similarity retrieval
- 3. Preserves citation/provenance for grounded responses
- 4. Supports tenant/date filtering constraints
- 5. Improves lexical recall and tokenization behavior

## Correct
A-2;B-4;C-5;D-1;E-3

## Explanation
Correct Answer: A-2;B-4;C-5;D-1;E-3 | Why Correct: Vector fields drive similarity, metadata fields enforce filters, analyzers improve lexical recall, semantic rankers improve relevance, and source fields preserve citations. | Why Others Are Wrong: Mis-mappings weaken retrieval quality or governance guarantees. | Concept Anchor: Governed hybrid retrieval.

## Rationale Links
[]

---

# Question 205

## Identity
- status: current
- bank_question_id: batch_20260223_04::Q20
- version_id: batch_20260223_04::Q20::v3
- version_number: 3
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.1.1
- subsection_titles: Select and deploy a language model from the model catalog
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_04_answer_key.csv

## Stem
Which deployment path best fits enterprise-managed real-time inferencing with minimal infrastructure burden? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select one answer.

## Options
- A. Avoid deployment and use local prompt files; this partially addresses deploy supported model but misses one required constraint.
- B. Build custom serving stack on unmanaged VMs for every team; this partially addresses deploy supported model but misses one required constraint.
- C. Use batch endpoints for interactive chat-only workloads; this partially addresses deploy supported model but misses one required constraint.
- D. Deploy supported model-catalog asset to managed endpoint. with explicit validation checkpoints and operational safeguards.

## Correct
D

## Explanation
Correct Answer: D

Why Correct: D is correct because deploying a supported model-catalog asset to a managed endpoint aligns with enterprise real-time inference goals while minimizing infrastructure burden. Managed endpoints provide standardized serving, integrated scaling controls, and operational guardrails that reduce platform maintenance overhead for product teams. This path also improves governance by giving consistent deployment surfaces, clearer lineage, and safer rollback patterns than custom unmanaged stacks.

For enterprise programs, the best choice is not just technical feasibility but repeatable operations under policy. Catalog-to-managed deployment supports reliability objectives, compliance review, and faster incident response because environment and serving behavior are easier to standardize and audit.

Why Others Are Wrong: A: Avoiding deployment and relying on local prompt files is not a production serving strategy and does not satisfy enterprise real-time inference requirements.

B: Building custom serving stacks on unmanaged VMs for every team creates high operational toil, inconsistent controls, and elevated security/maintenance risk.

C: Batch endpoints are designed for asynchronous/batch scoring patterns, not interactive low-latency chat or real-time request-response workloads.

Each alternative misses key operational constraints around standardization, reliability, or latency fit for managed enterprise inferencing.

Concept Anchor: When selecting enterprise real-time deployment paths, prioritize managed serving surfaces that standardize scaling, observability, rollback, and policy controls. Use batch endpoints for batch patterns, and avoid unmanaged per-team stacks unless a documented exception justifies the added operational and governance burden.

## Rationale Links
[]

---

# Question 206

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q17
- version_id: batch_20260223_05::Q17::v3
- version_number: 3
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: iter3_round5_lowparallel_residual_closeout
- created_utc: 2026-03-08 11:52:30
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Which steps are required before retrieval quality evaluation? Your team must satisfy multiple constraints in an Azure ML production workflow, including reproducibility, rollback safety, and governance traceability while controlling operational risk.

## Selection Instruction
Select all that apply.

## Options
- A. Clean/normalize source text. with explicit validation checkpoints and operational safeguards.
- B. Remove provenance identifiers; this partially addresses clean normalize source but misses one required constraint.
- C. Generate embeddings for chunks. with monitored quality gates and governance checks.
- D. Chunk documents with metadata retained. with explicit validation checkpoints and operational safeguards.

## Correct
A;C;D

## Explanation
Correct Answer: A C D | Why Correct: Cleaning, chunking+metadata, and embeddings are core RAG preparation steps. | Why Others Are Wrong: D harms citation and traceability. | Concept Anchor: RAG preparation pipeline.

## Rationale Links
[]

---

# Question 207

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q18
- version_id: batch_20260223_05::Q18::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
```json { "name": "region", "type": "Edm.String", "___1___": true } ```. Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Pick the completion that enforces required behavior for robust pipeline and endpoint execution.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. vectorOnly
- B. filterable

## Correct
___1___=B

## Explanation
Correct Answer: ___1___=B | Why Correct: Structured metadata filtering requires `filterable` field configuration. | Why Others Are Wrong: B is not the capability used for metadata filter queries. | Concept Anchor: Azure AI Search metadata filtering.

## Rationale Links
[]

---

# Question 208

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q19
- version_id: batch_20260223_05::Q19::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Match each criterion to its strongest purpose. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Task-relevant benchmark score
- B. Safety evaluation evidence
- C. Cost/latency profile
### Targets
- 1. Indicates workload fit
- 2. Indicates risk profile for deployment
- 3. Indicates operational feasibility

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Benchmark fit, safety evidence, and cost/latency each map to selection feasibility dimensions. | Why Others Are Wrong: Misaligned mappings distort model-selection criteria. | Concept Anchor: Benchmark-led model comparison.

## Rationale Links
[]

---

# Question 209

## Identity
- status: current
- bank_question_id: batch_20260223_05::Q20
- version_id: batch_20260223_05::Q20::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_05_answer_key.csv

## Stem
Arrange the prompt-variant rollout process. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Define baseline and candidate prompts.
- B. Hold model/deployment parameters constant.
- C. Run evaluation set and collect traces.
- D. Choose candidate based on evidence.
- E. Deploy and monitor outcomes.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Controlled variant design, fixed settings, trace evidence, decision, then monitored rollout is best practice. | Why Others Are Wrong: Reordering introduces confounds or skips governance gates. | Concept Anchor: Prompt variant rollout discipline.

## Rationale Links
[]

---

# Question 210

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q17
- version_id: batch_20260223_06::Q17::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding
- change_reason: session25_gap_5_7_nonhard
- created_utc: 2026-03-05 08:57:47
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Which tasks are required before retrieval evaluation? Your team is operating a shared Azure ML workspace with strict reliability, compliance, and cost constraints. Select an approach that preserves reproducibility and lineage across retraining cycles, while preventing endpoint drift and rollback risk unless a documented exception is approved. Select all options that are jointly necessary under the constraints and exclude actions that weaken governance controls.

## Selection Instruction
Select all that apply.

## Options
- A. Clean and normalize source text.
- B. Generate embeddings for chunks.
- C. Remove source identifiers.
- D. Chunk with metadata retained.

## Correct
A;B;D

## Explanation
Correct Answer: A B D | Why Correct: Cleaning, chunking with metadata, and embeddings are foundational RAG preparation steps. | Why Others Are Wrong: Removing source identifiers harms provenance and citation quality. | Concept Anchor: RAG preparation essentials.

## Rationale Links
[]

---

# Question 211

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q18
- version_id: batch_20260223_06::Q18::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
```json { "name": "product_line", "type": "Edm.String", "___1___": true } ```. Your team is operating a shared Azure ML workspace and you need a decision that maintains reproducibility, lineage traceability, and deployment safety while controlling compute spend and endpoint compatibility unless an approved exception is documented. Pick the completion that enforces required behavior in pipeline and endpoint execution without unintended side effects.

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. filterable
- B. hiddenOnly

## Correct
___1___=A

## Explanation
Correct Answer: ___1___=A | Why Correct: Metadata filters require fields marked filterable in index schema. | Why Others Are Wrong: HiddenOnly does not provide filter query capability. | Concept Anchor: Azure AI Search field capabilities.

## Rationale Links
[]

---

# Question 212

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q19
- version_id: batch_20260223_06::Q19::v2
- version_number: 2
- question_type: DragDropMatching
- section_number: 4
- subsection_refs: 4.1.2
- subsection_titles: Compare language models using benchmarks
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Match each model-selection criterion with its strongest use. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Match each concept with its description.

## Options
### Items
- A. Task benchmark score
- B. Safety evidence
- C. Cost/latency profile
### Targets
- 1. Workload fitness estimate
- 2. Deployment risk estimate
- 3. Operational feasibility estimate

## Correct
A-1;B-2;C-3

## Explanation
Correct Answer: A-1 B-2 C-3 | Why Correct: Benchmarks indicate fit, safety evidence indicates risk, and cost/latency indicate feasibility. | Why Others Are Wrong: Misaligned criteria weaken model selection rigor. | Concept Anchor: Multi-factor model evaluation.

## Rationale Links
[]

---

# Question 213

## Identity
- status: current
- bank_question_id: batch_20260223_06::Q20
- version_id: batch_20260223_06::Q20::v2
- version_number: 2
- question_type: DragDropReorder
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: iter3_round3_weak_struct_gap4
- created_utc: 2026-03-08 11:48:26
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260223_06_answer_key.csv

## Stem
Arrange the controlled prompt rollout process. Your team is operating this in an Azure ML workspace with strict reproducibility, governance, and deployment safety constraints. Choose the answer that satisfies dependency order, minimizes rollback risk, and preserves traceability across pipeline runs.

## Selection Instruction
Drag and drop all options into the correct order.

## Options
- A. Define baseline and candidate prompts.
- B. Keep model/deployment settings fixed.
- C. Run evaluation set with tracing.
- D. Select candidate from evidence.
- E. Deploy and monitor outcomes.

## Correct
A>B>C>D>E

## Explanation
Correct Answer: A>B>C>D>E | Why Correct: Define candidates, control variables, evaluate via traces, decide, then deploy/monitor. | Why Others Are Wrong: Other sequences introduce confounds or skip safeguards. | Concept Anchor: Prompt-variant rollout discipline.

## Rationale Links
[]

---

# Question 214

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q6
- version_id: batch_20260303_07::Q6::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Your team is validating two prompt-flow variants in the same workspace pipeline, and leadership requires defensible evidence before endpoint rollout while controlling for model and compute changes. Which actions are required to make the comparison valid?

## Selection Instruction
Select all that apply.

## Options
- A. Hold deployment and model parameters constant while varying only the prompt.
- B. Evaluate both variants on the same representative dataset and compare trace-level outputs.
- C. Rotate deployment, prompt, and sampling settings together to maximize exploration speed.
- D. Record per-step traces and failure categories to support reproducible analysis.

## Correct
A;B;D

## Explanation
Correct Answer: A B D | Why Correct: Controlled comparisons require fixed model settings, shared evaluation datasets, and trace-level diagnostics so observed quality differences can be attributed to prompt variants rather than confounders. | Why Others Are Wrong: C changes multiple variables simultaneously and breaks causal interpretability. | Concept Anchor: Prompt experiments need controlled variables plus tracing for defensible evidence.

## Rationale Links
[]

---

# Question 215

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q7
- version_id: batch_20260303_07::Q7::v1
- version_number: 1
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.3.1|4.3.3
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding | Configure an Azure AI Search-based index store
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
You are building a support copilot for regulated products. Retrieval must support vector similarity plus filters by region and product line, and responses must include source traceability for audit reviews. Current prototype stores chunk text and vectors but omits metadata normalization and source IDs.

Which design best meets the requirements?

## Selection Instruction
Select one answer.

## Options
- A. Store vectors only, skip metadata fields, and rely on prompt instructions for filtering.
- B. Include chunk embeddings, normalized metadata fields marked filterable, and stable source IDs for citation and update targeting.
- C. Keep metadata in external spreadsheets and perform filtering after generation.
- D. Avoid chunking to preserve full-document context in every retrieval call.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: A production RAG index for regulated use needs embeddings for semantic retrieval, filterable normalized metadata for policy constraints, and stable source IDs for citation and lifecycle updates. | Why Others Are Wrong: A and D degrade retrieval precision/efficiency, and C externalizes metadata in a way that breaks deterministic indexed filtering. | Concept Anchor: High-trust RAG combines semantic vectors, structured metadata filtering, and provenance-aware chunk design.

## Rationale Links
[]

---

# Question 216

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q8
- version_id: batch_20260303_07::Q8::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
Your team is configuring an Azure AI Search index for a workspace RAG endpoint, and you need region and sensitivity metadata for strict compute-time filtering while preserving vector recall and lexical relevance. Complete the placeholders in the schema snippet.

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "sensitivity", "type": "Edm.String", "___2___": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. filterable
- B. facetableOnly
### ___2___
- A. sortableOnly
- B. filterable

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Fields used for retrieval constraints must be marked filterable so vector search can be intersected with structured conditions at query time. | Why Others Are Wrong: `facetableOnly` and `sortableOnly` do not satisfy required filter semantics for constrained retrieval. | Concept Anchor: Azure AI Search hybrid retrieval depends on correctly modeled filterable metadata fields.

## Rationale Links
[]

---

# Question 217

## Identity
- status: current
- bank_question_id: batch_20260303_07::Q9
- version_id: batch_20260303_07::Q9::v1
- version_number: 1
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.4.3
- subsection_titles: Run a fine-tuning job
- change_reason: legacy_import_baseline
- created_utc: 2026-03-04 16:03:09
- author: system_legacy_import
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_07_answer_key.csv

## Stem
During supervised fine-tuning, training loss steadily decreases while validation loss rises across several checkpoints, and qualitative evaluation shows narrower response diversity. You must improve generalization before the release gate while preserving an auditable model-selection decision.

Which responses are most appropriate?

## Selection Instruction
Select all that apply.

## Options
- A. Keep the checkpoint with best validation metrics and enable early stopping.
- B. Increase regularization or reduce effective training duration.
- C. Ignore validation behavior and promote the final epoch because training loss improved.
- D. Re-check data split quality and leakage risk before the next run.

## Correct
A;B;D

## Explanation
Correct Answer: A B D | Why Correct: Overfitting indicators require checkpoint discipline, regularization or shorter training, and split-quality checks to improve generalization before promotion. | Why Others Are Wrong: C ignores the validation signal and increases release risk despite lower training loss. | Concept Anchor: Fine-tuning decisions should prioritize validation behavior and robust model-selection governance.

## Rationale Links
[]

---

# Question 218

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q7
- version_id: batch_20260303_08::Q7::v2
- version_number: 2
- question_type: MultiSelect
- section_number: 4
- subsection_refs: 4.3.1|4.3.3
- subsection_titles: Prepare data for RAG, including cleaning, chunking, and embedding | Configure an Azure AI Search-based index store
- change_reason: iteration2_round8_strict_near_pass_conversion
- created_utc: 2026-03-04 21:56:31
- author: iteration2-round8-near-pass-conversion
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
Your team operates a workspace RAG pipeline that must answer with citations from internal policy docs, and retrieval precision is dropping while chunk noise and metadata quality vary across compute runs. Which actions improve retrieval quality without weakening provenance?

## Selection Instruction
Select all that apply.

## Options
- A. Clean repetitive boilerplate and preserve source metadata per chunk.
- B. Use coherent chunk sizes with overlap and keep a stable embedding model.
- C. Remove chunk IDs and source fields to reduce index payload size.
- D. Store only generated summaries and discard original chunk text.

## Correct
A;B

## Explanation
Correct Answer: A B | Why Correct: Cleaning noise, preserving metadata, and using coherent chunking plus stable embeddings improve retrieval precision and citation traceability in RAG systems. | Why Others Are Wrong: C and D remove provenance or source fidelity, reducing grounded answer quality. | Concept Anchor: High-quality RAG retrieval depends on disciplined chunk preparation and metadata-aware indexing.

## Rationale Links
[]

---

# Question 219

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q8
- version_id: batch_20260303_08::Q8::v2
- version_number: 2
- question_type: SingleSelect
- section_number: 4
- subsection_refs: 4.2.2|4.2.5
- subsection_titles: Define and track prompt variants | Use tracing to evaluate your flow
- change_reason: iteration2_db_native_rewrite
- created_utc: 2026-03-05 00:17:26
- author: iteration2-db-native
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
Two prompt variants are evaluated for a support assistant. Trial A changes model deployment, temperature, and prompt together. Trial B changes only prompt text while keeping model/deployment settings fixed and using the same evaluation set. Which trial provides stronger attribution of prompt impact?

## Selection Instruction
Select one answer.

## Options
- A. Trial A offers stronger attribution because more variables changed together.
- B. Trial B offers stronger attribution because non-prompt factors stayed fixed.
- C. Neither trial can inform prompt quality when tracing is enabled.
- D. Both trials are equally attributable if output quality appears similar.

## Correct
B

## Explanation
Correct Answer: B | Why Correct: Holding non-prompt variables constant isolates prompt impact and improves causal attribution. | Why Others Are Wrong: Simultaneous model/temperature changes confound attribution. | Concept Anchor: Controlled A/B prompt evaluation.

## Rationale Links
[]

---

# Question 220

## Identity
- status: current
- bank_question_id: batch_20260303_08::Q9
- version_id: batch_20260303_08::Q9::v4
- version_number: 4
- question_type: HotspotCodeCompletion
- section_number: 4
- subsection_refs: 4.3.3
- subsection_titles: Configure an Azure AI Search-based index store
- change_reason: iter3_round2b_hotspot_rollback
- created_utc: 2026-03-07 11:12:02
- author: copilot
- source_question_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_questions.md
- source_key_file: C:/Users/andre/OneDrive/Work/azure_ai_ml_study/azure_ai_ml_question_maker/batches/batch_20260303_08_answer_key.csv

## Stem
Your team is hardening an Azure AI Search index used by a workspace retrieval pipeline, and query-time governance requires metadata filters while semantic/vector quality must remain stable under endpoint load. Complete the placeholders in the schema snippet.

```json
{
  "fields": [
    {"name": "content", "type": "Edm.String", "searchable": true},
    {"name": "contentVector", "type": "Collection(Edm.Single)", "searchable": true},
    {"name": "region", "type": "Edm.String", "___1___": true},
    {"name": "sensitivity", "type": "Edm.String", "___2___": true}
  ]
}
```

## Selection Instruction
Select the correct option for each placeholder.

## Options
### ___1___
- A. filterable
- B. facetableOnly
### ___2___
- A. sortableOnly
- B. filterable

## Correct
___1___=A;___2___=B

## Explanation
Correct Answer: ___1___=A ___2___=B | Why Correct: Metadata fields used for query constraints must be filterable to support retrieval-time filtering with vector similarity. | Why Others Are Wrong: facetableOnly and sortableOnly do not satisfy required filter semantics for constrained retrieval. | Concept Anchor: Azure AI Search hybrid retrieval requires correctly configured filterable metadata fields.

## Rationale Links
[]

---
