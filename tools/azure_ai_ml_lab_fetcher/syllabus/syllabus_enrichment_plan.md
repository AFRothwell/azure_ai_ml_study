# Syllabus Enrichment Plan (Labs → `syllabus_new.md`)

## 1) Goal

Enrich `syllabus_new.md` with practical, exam-relevant lab content that is currently underrepresented in the strict gap analysis, while preserving the existing syllabus structure and style.

## 2) Gap Baseline

From strict core comparison (`labs_vs_syllabus_core_strict_gap_report.md`):
- Required labs analyzed: 22
- Labs with material gaps: 19
- Gap pattern: practical execution workflows (CLI, SDK, jobs, pipelines, Foundry lab procedures) are less explicit than conceptual coverage.

## 3) Enrichment Strategy

Use a layered approach inside `syllabus_new.md`:

1. Keep current conceptual bullets.
2. Add **Practical Execution Add-ons** under each impacted subsection.
3. Add **Hands-on Lab Mapping** lines that point to exact lab(s) for each skill area.
4. Add **Code/Command Patterns** (minimal snippets) for high-frequency exam topics.
5. Add **Validation Checklists** (what successful completion looks like).

## 4) What to Add by Syllabus Area

## Section 1: Design and Prepare a Machine Learning Solution

### Additions
- Workspace setup flows from labs:
  - portal-based workspace creation + resource dependencies
  - CLI-based setup (`az ml` + terminal workflow)
  - compute instance and compute cluster provisioning sequence
- Datastore/data asset operational steps:
  - create datastore, register data asset, validate paths
  - common setup and auth touchpoints
- Environment and developer tooling workflows:
  - clone lab repo, terminal usage, notebook kernel + package prep
  - environment reuse patterns and practical setup checks

### Source labs
- `02-Explore-Azure-Machine-Learning`
- `02-Explore-developer-tools`
- `03-Make-data-available`
- `04-Work-with-compute`
- `04-Work-with-environments`

## Section 2: Explore Data and Run Experiments

### Additions
- AutoML practical runbook:
  - tabular classification setup sequence
  - experiment configuration choices and result interpretation
- MLflow tracking in notebooks:
  - tracking setup, logging patterns, reviewing runs
- Sweep job practicals:
  - search space, sampling, primary metric, early termination in applied workflow
- Pipeline execution workflow:
  - step wiring, data passing, run monitoring

### Source labs
- `06-AutoML-classification-model`
- `07-Notebooks-mlflow-tracking`
- `09-Hyperparameter-tuning`
- `09-Run-pipelines`

## Section 3: Train and Deploy Models

### Additions
- Command job execution pattern:
  - convert notebook/script usage into command jobs
  - submit, monitor logs, troubleshoot run failures
- MLflow model registration flow:
  - log model, register model, verify artifact and model version
- Deployment runbooks:
  - managed online endpoint: deploy, test, monitor
  - batch endpoint: scoring script behavior, mini-batch settings, output handling

### Source labs
- `08-Script-command-job`
- `08-Script-mlflow-tracking`
- `10-Log-mlflow-models`
- `11-Deploy-online-endpoint`
- `11-Deploy-batch-endpoint`

## Section 4: Optimize Language Models for AI Applications

### Additions
- Foundry project setup and model deployment workflow:
  - create hub/project, deploy model, test in chat/playground
- Prompt flow execution patterns:
  - flow creation, configuration, evaluation/tracing
- RAG practical process:
  - add data, index creation, grounding-oriented testing prompts
- Fine-tuning and safety workflow:
  - dataset prep + mapping, fine-tuning job lifecycle, output evaluation
  - content filters setup and verification
- Model evaluation workflow:
  - manual + automated evaluation execution sequence

### Source labs
- `01-Explore-ai-studio`
- `02-Explore-model-catalog`
- `02a-AI-foundry-sdk`
- `03-Use-prompt-flow-chat`
- `04-Use-own-data`
- `05-Finetune-model`
- `06-Explore-content-filters`
- `07-Evaluate-prompt-flow`

## 5) Proposed Update Plan (Execution)

## Phase A — Structural Enrichment (Day 1)

- Add a “Practical Execution Add-ons” block to each impacted subsection.
- Add 3–6 bullet workflow steps per block derived from labs.
- Add a “Hands-on Lab Mapping” line at the end of each block.

## Phase B — Code/Command Enrichment (Day 1–2)

- Insert concise command/code patterns under:
  - workspace + compute setup
  - command jobs
  - MLflow tracking
  - pipeline submission
  - endpoint deployment
  - Foundry prompt flow and evaluation
- Keep snippets minimal and exam-focused; avoid long scripts.

## Phase C — Validation Layer (Day 2)

- Add “Success checks” bullets per major workflow (what to verify in Studio/Foundry).
- Add “Common failure points” bullets (quota, permissions, wrong compute type, schema mismatch).

## Phase D — Final Consistency Pass (Day 2)

- Ensure terminology aligns with existing syllabus language.
- Remove duplicate conceptual bullets now covered by practical blocks.
- Keep this as a learning roadmap (not exam dump style).

## 6) Content Prioritization (Highest ROI First)

1. Command jobs + MLflow tracking + model registration
2. Pipeline execution and sweep tuning workflows
3. Online/batch deployment operational steps
4. Foundry: prompt flow, RAG index setup, content filtering, evaluation
5. Datastore/data assets and environment setup refinements

## 7) Deliverables to Produce

1. Updated `syllabus_new.md` with practical add-ons integrated in-place.
2. Optional companion file: `syllabus_lab_mapping.md` (section-to-lab matrix).
3. Optional companion file: `syllabus_practical_checklists.md` (quick revision checklists).

## 8) Definition of Done

- Every major skill area in `syllabus_new.md` has both conceptual and practical execution coverage.
- Missing strict-gap topics from labs are represented as actionable bullets.
- Readers can move from syllabus topic → concrete lab workflow without ambiguity.
