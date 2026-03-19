# Question Blueprint (converted from `question_blueprint.yaml`)

```yaml
version: 1
name: exam_like_balanced_blueprint

generation_modes:
  - name: full_exam_mix
    section_weights:
      section_1_design_prepare_ml_solution: 0.20
      section_2_explore_data_experiments: 0.25
      section_3_train_deploy_models: 0.25
      section_4_optimize_language_models: 0.30
  - name: single_section_focus
    section_selector_required: true
    allowed_section_values:
      - section_1_design_prepare_ml_solution
      - section_2_explore_data_experiments
      - section_3_train_deploy_models
      - section_4_optimize_language_models
    selected_section_weight: 1.0

section_weights:
  section_1_design_prepare_ml_solution: 0.20
  section_2_explore_data_experiments: 0.25
  section_3_train_deploy_models: 0.25
  section_4_optimize_language_models: 0.30

difficulty_mix:
  easy: 0.15
  medium: 0.45
  hard: 0.40

type_mix:
  multiple_choice_single_select: 0.45
  case_study_scenario: 0.20
  code_snippet_interpretation: 0.15
  hotspot_code_completion: 0.08
  yes_no_judgment: 0.07
  drag_drop_reorder: 0.03
  drag_drop_matching: 0.02

rules:
  generate_separate_answer_key_file: true
  no_answer_key_in_question_output: true
  strict_template_compliance: true
  regenerate_on_template_failure: true
  regenerate_on_invalid_subsection_reference: true
  regenerate_on_answer_cardinality_failure: true
  avoid_near_duplicate_questions: true
  min_same_family_distractors: 2
  enforce_single_select_exactly_one_correct: true
  enforce_multi_select_correct_count_matches_instruction: true

rotation:
  disallow_consecutive_same_sub_subsection: true
  max_share_per_sub_subsection_per_batch: 0.25

code_question_policy:
  prioritize_realistic_patterns:
    - azure_ai_ml_sdk_v2_command_job
    - azure_ai_ml_sweep_config
    - mlflow_metric_logging
    - input_output_parameter_wiring
  avoid_trivia_only_items: true
  avoid_obscure_log_filename_memorization: true

answer_key_schema:
  - question_id
  - question_type
  - selection_instruction
  - correct_answers
  - correct_count
  - subsection_refs
  - rationale_text
  - rationale_links
```
