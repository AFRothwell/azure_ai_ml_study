## 2.1.1 Use automated machine learning for tabular data

:::overview id="2.1.1_overview" visibility="both"
Automated machine learning (AutoML) for tabular data is your fastest route to a strong baseline model when time, reproducibility, and metric discipline all matter. The goal is not to avoid understanding ML, but to structure experimentation so the system can search efficiently while you make the high-impact decisions.
:::end

:::goals id="2.1.1_goals" visibility="both"
- Pick the right task setup for tabular AutoML.
- Select a primary metric that matches the business objective.
- Set practical guardrails for cost, time, and compute.
- Interpret results in a way that supports promotion decisions.
:::end

:::definition id="2.1.1_def_primary_metric" term="Primary metric" visibility="both"
The optimization target used to rank candidate runs and select the best model from a search.
:::end

:::definition id="2.1.1_def_metric_alignment" term="Metric alignment" visibility="both"
Matching the optimized metric to the real decision outcome, so model selection does not drift away from business value.
:::end

:::mental-model id="2.1.1_mental_model" visibility="both"
Treat AutoML like a controlled hiring pipeline: it can interview many candidates quickly, but you still decide the job description (task), success rubric (metric), and budget limits (time/compute). If those are wrong, the best candidate can still be the wrong hire.
:::end

:::visual id="2.1.1_visual_metric_tradeoff" kind="chart" path="textbook/assets/generated/charts/2.1.1_metric_tradeoff.png" alt="Tradeoff between precision and recall across candidate models" visibility="both"
Use this chart to explain why an apparently high-accuracy model can still fail a minority-class objective.
:::end

:::example id="2.1.1_example_churn" title="Churn Prediction Baseline" visibility="both"
You are predicting customer churn in an imbalanced dataset. If you optimize for accuracy, the system may prefer a model that predicts the majority class most of the time. By switching the primary metric to F1 or AUC, you re-rank candidates toward better minority-class detection and avoid a misleading \"best run.\"
:::end

:::decision-rule id="2.1.1_rule_metric" visibility="both"
If class imbalance is meaningful to the business risk, do not optimize for raw accuracy first. Start with F1 or AUC and verify cohort-level behavior before promotion.
:::end

:::exam-tip id="2.1.1_tip" visibility="both"
In scenario questions, a metric mismatch is often the hidden failure. If the objective mentions missing positives or costly false negatives, challenge any setup using accuracy as the primary metric.
:::end

:::quick-check id="2.1.1_check" answer="Switch the primary metric from accuracy to F1 or AUC, then compare cohort outcomes and confusion behavior before choosing the model." visibility="both"
A binary classifier shows 97% accuracy on an imbalanced dataset, but business stakeholders care about catching rare positive cases. What should you change first?
:::end

:::callback id="2.1.1_callback_forward" kind="foreshadow" target="2.1.2" visibility="both"
The same metric-discipline logic carries into vision AutoML, where dataset shape and label quality create different but related selection traps.
:::end

:::bridge id="2.1.1_bridge" next="2.1.2" visibility="full"
Next, we move into computer vision AutoML, where input structure, labeling strategy, and evaluation framing shift while decision discipline stays similar.
:::end

## 2.1.2 Use automated machine learning for computer vision

:::overview id="2.1.2_overview" visibility="both"
Computer vision AutoML helps you iterate on image-based models without building every training loop manually. You still control the key quality levers: label integrity, data coverage, and metric interpretation by use case.
:::end

:::goals id="2.1.2_goals" visibility="both"
- Distinguish image classification, detection, and segmentation use cases.
- Set metric expectations that match vision objectives.
- Avoid data/label quality mistakes that invalidate good-looking scores.
:::end

:::definition id="2.1.2_def_map" term="mAP" visibility="both"
Mean Average Precision, a ranking-focused metric commonly used to evaluate object detection quality across thresholds.
:::end

:::mental-model id="2.1.2_mental_model" visibility="both"
Vision AutoML is only as strong as your labels and coverage. Think of model quality as downstream of annotation quality: cleaner labels and representative scenes usually beat brute-force trial count.
:::end

:::visual id="2.1.2_visual_pipeline" kind="diagram" path="textbook/visuals/diagram_specs/2.1.2_vision_flow.mmd" alt="Vision AutoML flow from dataset to evaluation" visibility="full"
Use this diagram to teach the lifecycle: data curation -> labeling -> training -> metric review -> deployment gate.
:::end

:::example id="2.1.2_example_detection" title="Retail Shelf Detection" visibility="both"
A shelf-monitoring model appears strong overall, but misses low-light product instances. Error slicing by lighting cohort reveals label sparsity and weak representation in dark scenes. Expanding labeled low-light examples improves practical performance more than changing model family.
:::end

:::warning id="2.1.2_warning_labels" visibility="both"
High aggregate score does not guarantee operational safety. Label inconsistency or missing edge-case cohorts can produce brittle deployment behavior.
:::end

:::exam-tip id="2.1.2_tip_metric" visibility="both"
If a question asks you to choose a vision metric, map the task first: classification may accept accuracy/F1 framing, but object detection usually requires mAP-centric evaluation language.
:::end

:::callback id="2.1.2_callback_back" kind="recall" target="2.1.1" visibility="both"
Revisit chapter 2.1.1 if metric selection feels ambiguous: metric alignment remains the core gate even when modality changes from tables to images.
:::end

:::bridge id="2.1.2_bridge" next="2.1.3" visibility="full"
From here, we extend into NLP-focused AutoML where tokenization, context framing, and label semantics introduce a different validation profile.
:::end
