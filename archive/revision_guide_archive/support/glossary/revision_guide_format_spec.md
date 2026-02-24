# Revision Guide Format Spec

Use this exact section structure for each syllabus sub-subsection.

## Global structure
- `# Azure AI/ML Revision Guide`
- `## How to Use This Guide` (short)
- `## Section Index`
- Then all sub-subsections in syllabus order.

## Per-sub-subsection template

`## X.Y.Z <Title>`

`### Core Definition`
- 1 to 3 stable definitions.

`### Plain-English Breakdown`
- Explain what is happening first.
- Introduce jargon only after context is clear.

`### Tools and When to Use Them`
- Name concrete services/tools.
- State when each is the right choice.

`### Required Concepts and Terms`
- Short bullets, one-line meaning each.

`### Code/Config Hotspots`
- Small snippet only when exam-relevant.
- Immediately explain what the snippet does.

`### Common Traps and Fixes`
- trap -> why wrong -> correct approach.

`### Fast Recall`
- 3 to 6 memory anchors.

## Explicitly disallowed sections
- Executive Map
- Standalone Metrics/Evaluation chapter separate from syllabus flow
- Source-anchoring report chapter
- Large QA chapter

## Heading rules
- All major labels must be actual headings (`##` / `###`), not plain text labels.
- Keep heading names consistent across all sub-subsections.

## Example section heading
If the syllabus has `3.3.1`, use:
- `## 3.3.1 Define the signature in the MLmodel file`

If `3.3.3` exists in a future syllabus revision, use the same template exactly.
