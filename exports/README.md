# Exports

This folder is a timestamped export library.
Each subfolder is one export package.

## Naming convention
- `YYYYMMDD_HHMMSS_<export-name>`
- Example: `20260312_191530_glossary-expansion-pack`

## What belongs here
- Prompt packs for external AI workflows
- Data snapshots for handoff or research
- Context bundles (syllabus, glossary, style guides, stats)

## Generate a new glossary expansion export
From workspace root:

```powershell
python tools/create_glossary_export.py --name glossary-expansion-pack
```
