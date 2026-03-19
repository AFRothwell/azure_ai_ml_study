#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

TOOLS_HEADER = "## Tools & Services"
AZURE_PHRASE_RE = re.compile(r"\bAzure(?:\s+[A-Z][A-Za-z0-9/&()+.-]*){1,6}\b")
TABLE_ROW_SPLIT_RE = re.compile(r"\s*\|\s*")

NON_AZURE_CANDIDATES = [
    "MLflow",
    "Prompt flow",
    "GitHub",
    "Azure DevOps",
    "Databricks",
    "Synapse Spark",
    "Jupyter",
    "Azure CLI",
    "Azure ML CLI v2",
    "Azure ML Python SDK",
    "Python SDK",
    "REST API",
    "Application Insights",
    "Key Vault",
    "Storage Account",
    "Document Intelligence",
    "Azure Cosmos DB",
    "Fairlearn",
    "InterpretML",
    "SHAP",
    "LIME",
    "PyTorch",
    "TensorFlow",
    "scikit-learn",
]

TRAILING_GENERIC_WORDS = {
    "resource",
    "resources",
    "setting",
    "settings",
    "page",
    "pages",
    "portal",
    "studio",
    "model",
    "models",
    "run",
    "runs",
    "job",
    "jobs",
    "workspace",
    "workspaces",
    "endpoint",
    "endpoints",
    "deployment",
    "deployments",
}

EXCLUDED_AZURE_PHRASES = {
    "Azure portal",
    "Azure Portal",
}

AZURE_INCLUDE_PATTERNS = [
    "Azure Machine Learning",
    "Azure ML",
    "Azure OpenAI",
    "Azure AI Search",
    "Azure AI Foundry",
    "Azure AI Services",
    "Azure Databricks",
    "Azure Synapse",
    "Azure Blob",
    "Azure Storage",
    "Azure Data Lake",
    "Azure Cosmos",
    "Azure Container Registry",
    "Azure DevOps",
    "Azure Monitor",
    "Azure Cognitive Search",
    "Azure Cognitive Services",
    "Azure SQL",
    "Azure Arc",
    "Azure CLI",
    "Azure SDK",
    "Azure Machine Learning Studio",
    "Azure Machine Learning Compute",
    "Azure Machine Learning Designer",
    "Azure Machine Learning Workspace",
    "Azure Open Datasets",
    "Azure Application Insights",
    "Azure Key Vault",
    "Azure AI Document Intelligence",
]

EXCLUDED_CANDIDATES = {
    "Azure AI",
    "Azure Features",
    "Azure Subscription",
    "Azure Account",
    "Azure Machine Learning A",
    "Azure Machine Learning To",
    "Azure CLI. All",
}

ALIASES_TO_CANONICAL = {
    "Azure ML": "Azure Machine Learning",
    "Azure ML Compute": "Azure Machine Learning Compute",
    "Azure ML Python": "Azure ML Python SDK",
    "Azure ML CLI": "Azure CLI",
    "Azure ML SDK": "Azure ML Python SDK",
    "Prompt flow": "Prompt Flow",
    "Azure OpenAI Service": "Azure OpenAI",
}


def _normalize_space(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip())


def _normalize_key(value: str) -> str:
    cleaned = value.lower()
    cleaned = re.sub(r"\([^)]*\)", "", cleaned)
    cleaned = re.sub(r"[^a-z0-9]+", "", cleaned)
    return cleaned


def _canonicalize_name(value: str) -> str:
    normalized = _normalize_space(value)
    return ALIASES_TO_CANONICAL.get(normalized, normalized)


def _dedupe_preserve(items: Iterable[str]) -> List[str]:
    seen: set[str] = set()
    out: List[str] = []
    for item in items:
        key = _normalize_key(item)
        if not key or key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out


def _parse_tools_from_glossary(glossary_text: str) -> List[str]:
    lines = glossary_text.splitlines()
    start = -1
    for idx, line in enumerate(lines):
        if line.strip().lower() == TOOLS_HEADER.lower():
            start = idx + 1
            break
    if start < 0:
        return []

    tools: List[str] = []
    for line in lines[start:]:
        stripped = line.strip()
        if stripped.startswith("## "):
            break
        if not stripped.startswith("|"):
            continue
        if "---" in stripped and "Tool/Service" not in stripped:
            continue

        row = stripped.strip("|")
        parts = TABLE_ROW_SPLIT_RE.split(row)
        if not parts:
            continue
        name = _normalize_space(parts[0])
        if not name or name.lower() == "tool/service":
            continue
        tools.append(name)
    return _dedupe_preserve(tools)


def _count_phrase_hits(text: str, phrase: str) -> int:
    if not phrase:
        return 0
    return len(re.findall(re.escape(phrase), text, flags=re.IGNORECASE))


def _simplify_azure_phrase(raw_phrase: str) -> str:
    phrase = _normalize_space(raw_phrase.strip(" \t\r\n.,;:()[]{}"))
    if not phrase:
        return ""
    words = phrase.split()
    while len(words) > 2 and words[-1].lower() in TRAILING_GENERIC_WORDS:
        words.pop()
    simplified = " ".join(words)
    if simplified in EXCLUDED_AZURE_PHRASES:
        return ""
    if simplified in EXCLUDED_CANDIDATES:
        return ""
    if len(simplified.split()) < 2:
        return ""
    if any(len(word) == 1 and word.lower() not in {"ai", "ml"} for word in simplified.split()):
        return ""
    if not any(pattern.lower() in simplified.lower() for pattern in AZURE_INCLUDE_PATTERNS):
        return ""
    return simplified


def _parse_labs_text(labs_content_json: Path) -> str:
    data = json.loads(labs_content_json.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        return ""

    chunks: List[str] = []
    for row in data:
        if not isinstance(row, dict):
            continue
        chunks.append(str(row.get("title") or ""))
        chunks.append(str(row.get("markdown_text") or ""))

        headers = row.get("section_headers")
        if isinstance(headers, list):
            chunks.extend(str(item) for item in headers if item is not None)

        steps = row.get("numbered_steps")
        if isinstance(steps, list):
            chunks.extend(str(item) for item in steps if item is not None)

    return "\n".join(chunks)


def _build_inventory_rows(
    glossary_tools: List[str],
    syllabus_text: str,
    labs_text: str,
) -> List[Dict[str, str]]:
    inventory: Dict[str, Dict[str, str]] = {}

    def upsert(name: str, status: str) -> None:
        if not name:
            return
        canonical_name = _canonicalize_name(name)
        if status == "candidate" and canonical_name in EXCLUDED_CANDIDATES:
            return
        key = _normalize_key(canonical_name)
        if not key:
            return

        syllabus_hits = _count_phrase_hits(syllabus_text, canonical_name)
        labs_hits = _count_phrase_hits(labs_text, canonical_name)
        if canonical_name != name:
            syllabus_hits = max(syllabus_hits, _count_phrase_hits(syllabus_text, name))
            labs_hits = max(labs_hits, _count_phrase_hits(labs_text, name))
        total_hits = syllabus_hits + labs_hits

        existing = inventory.get(key)
        if existing is not None:
            existing["syllabus_hits"] = str(max(int(existing["syllabus_hits"]), syllabus_hits))
            existing["labs_hits"] = str(max(int(existing["labs_hits"]), labs_hits))
            existing["total_hits"] = str(max(int(existing["total_hits"]), total_hits))
            if status == "existing":
                existing["status"] = "existing"
                existing["display_name"] = canonical_name
            return

        inventory[key] = {
            "display_name": canonical_name,
            "normalized_key": key,
            "status": status,
            "in_glossary": "yes" if status == "existing" else "no",
            "syllabus_hits": str(syllabus_hits),
            "labs_hits": str(labs_hits),
            "total_hits": str(total_hits),
        }

    for tool in glossary_tools:
        upsert(tool, "existing")

    azure_candidates = [_simplify_azure_phrase(match.group(0)) for match in AZURE_PHRASE_RE.finditer(syllabus_text + "\n" + labs_text)]
    for candidate in _dedupe_preserve(azure_candidates):
        upsert(candidate, "candidate")

    for candidate in NON_AZURE_CANDIDATES:
        upsert(candidate, "candidate")

    rows = list(inventory.values())
    rows = [row for row in rows if int(row["total_hits"]) > 0 and (row["status"] == "existing" or int(row["total_hits"]) >= 2)]
    rows.sort(key=lambda row: (-int(row["total_hits"]), row["display_name"].lower()))
    return rows


def _write_csv(path: Path, rows: List[Dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "display_name",
                "normalized_key",
                "status",
                "in_glossary",
                "syllabus_hits",
                "labs_hits",
                "total_hits",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)


def _build_inventory_markdown(rows: List[Dict[str, str]], glossary_tools_count: int) -> str:
    existing_count = sum(1 for row in rows if row["status"] == "existing")
    candidate_rows = [row for row in rows if row["status"] == "candidate"]
    high_signal_candidates = [row for row in candidate_rows if int(row["total_hits"]) >= 4]

    lines: List[str] = []
    lines.append("# Tool/Service Inventory (Syllabus + Labs)")
    lines.append("")
    lines.append(f"- Glossary tools parsed: **{glossary_tools_count}**")
    lines.append(f"- Inventory tools with evidence: **{len(rows)}**")
    lines.append(f"- Existing glossary tools with evidence: **{existing_count}**")
    lines.append(f"- Candidate additions (not in glossary): **{len(candidate_rows)}**")
    lines.append("")
    lines.append("## Top Evidence")
    lines.append("")
    lines.append("| Tool/Service | Status | Syllabus hits | Labs hits | Total |")
    lines.append("|---|---:|---:|---:|---:|")
    for row in rows[:80]:
        lines.append(
            f"| {row['display_name']} | {row['status']} | {row['syllabus_hits']} | {row['labs_hits']} | {row['total_hits']} |"
        )

    lines.append("")
    lines.append("## High-Signal Candidate Additions")
    lines.append("")
    if not high_signal_candidates:
        lines.append("_No candidate additions crossed the default evidence threshold._")
    else:
        for row in high_signal_candidates[:60]:
            lines.append(
                f"- {row['display_name']} (total={row['total_hits']}, syllabus={row['syllabus_hits']}, labs={row['labs_hits']})"
            )
    lines.append("")
    return "\n".join(lines)


def _build_deep_research_prompt(rows: List[Dict[str, str]]) -> str:
    candidates = [row for row in rows if row["status"] == "candidate" and int(row["total_hits"]) >= 4]
    top_existing = [row for row in rows if row["status"] == "existing"][:40]

    lines: List[str] = []
    lines.append("# Deep Research Prompt: Tool/Service Expansion")
    lines.append("")
    lines.append("Use this prompt in ChatGPT Deep Research:")
    lines.append("")
    lines.append("```text")
    lines.append("Objective: Expand an Azure AI/ML glossary with precise, exam-relevant tool/service coverage.")
    lines.append("")
    lines.append("Instructions:")
    lines.append("1) For each item in the candidate list, verify official name, current scope, and where it fits in DP-100 style workflows.")
    lines.append("2) Return concise glossary rows with: Tool/Service | What it is | When to use | Common confusion.")
    lines.append("3) Keep each row practical and decision-focused; no marketing text.")
    lines.append("4) If an item is obsolete, merged, or alias-only, mark it and suggest canonical replacement.")
    lines.append("5) Prefer Microsoft Learn and official product docs for factual grounding.")
    lines.append("")
    lines.append("Candidate additions to investigate:")
    if candidates:
        for row in candidates[:60]:
            lines.append(f"- {row['display_name']} (evidence: total={row['total_hits']}, syllabus={row['syllabus_hits']}, labs={row['labs_hits']})")
    else:
        lines.append("- No high-signal candidates found; focus on enriching definitions for existing tools list.")
    lines.append("")
    lines.append("Existing tool list to refine/expand:")
    for row in top_existing:
        lines.append(f"- {row['display_name']}")
    lines.append("```")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build tool/service inventory from syllabus and lab content")
    parser.add_argument("--workspace-root", default=".")
    parser.add_argument("--glossary-md", default="data/glossary/glossary.md")
    parser.add_argument("--syllabus-md", default="data/syllabus.md")
    parser.add_argument("--labs-content-json", default="tools/azure_ai_ml_lab_fetcher/labs_content_data.json")
    parser.add_argument("--out-csv", default="data/glossary/working_files/tool_service_inventory.csv")
    parser.add_argument("--out-md", default="data/glossary/working_files/tool_service_inventory.md")
    parser.add_argument(
        "--out-research-prompt-md",
        default="data/glossary/working_files/deep_research_tool_service_prompt.md",
    )
    args = parser.parse_args()

    root = Path(args.workspace_root).resolve()
    glossary_path = root / args.glossary_md
    syllabus_path = root / args.syllabus_md
    labs_path = root / args.labs_content_json
    out_csv = root / args.out_csv
    out_md = root / args.out_md
    out_prompt = root / args.out_research_prompt_md

    missing = [path for path in [glossary_path, syllabus_path, labs_path] if not path.exists()]
    if missing:
        for path in missing:
            print(f"ERROR missing input: {path.as_posix()}")
        return 2

    glossary_text = glossary_path.read_text(encoding="utf-8")
    syllabus_text = syllabus_path.read_text(encoding="utf-8")
    labs_text = _parse_labs_text(labs_path)

    glossary_tools = _parse_tools_from_glossary(glossary_text)
    rows = _build_inventory_rows(glossary_tools=glossary_tools, syllabus_text=syllabus_text, labs_text=labs_text)

    _write_csv(out_csv, rows)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_md.write_text(_build_inventory_markdown(rows, len(glossary_tools)), encoding="utf-8")
    out_prompt.parent.mkdir(parents=True, exist_ok=True)
    out_prompt.write_text(_build_deep_research_prompt(rows), encoding="utf-8")

    print(f"WROTE_TOOL_SERVICE_INVENTORY_CSV {out_csv.as_posix()} rows={len(rows)}")
    print(f"WROTE_TOOL_SERVICE_INVENTORY_MD {out_md.as_posix()}")
    print(f"WROTE_TOOL_SERVICE_RESEARCH_PROMPT {out_prompt.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
