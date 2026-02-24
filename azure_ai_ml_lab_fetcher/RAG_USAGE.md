# Labs RAG Usage

## 1) Build the index

```powershell
C:/Users/andre/OneDrive/Work/dp_100_lab_fetcher/.venv/Scripts/python.exe build_labs_rag.py --input labs_content_data.json --out-dir labs_rag --required-only
```

Outputs:
- `labs_rag/rag.db` (SQLite + FTS index)
- `labs_rag/chunks.jsonl` (all chunks with metadata)
- `labs_rag/meta.json`

## 2) Ask questions

General lookup:

```powershell
C:/Users/andre/OneDrive/Work/dp_100_lab_fetcher/.venv/Scripts/python.exe query_labs_rag.py "how to track model training with mlflow" --db labs_rag/rag.db --top-k 8 --required-only
```

Code-only lookup:

```powershell
C:/Users/andre/OneDrive/Work/dp_100_lab_fetcher/.venv/Scripts/python.exe query_labs_rag.py "azure ml sdk command job code" --db labs_rag/rag.db --top-k 8 --required-only --code-only
```

## 3) Useful query ideas

- "how to register models with mlflow"
- "what steps create a managed online endpoint"
- "azure cli commands for workspace setup"
- "prompt flow evaluation metrics"
- "fine tune language model commands"

## Notes

- Results include source lab metadata so you can trace each answer.
- Use `--code-only` when you want runnable snippets only.
- Remove `--required-only` if you want search across all labs.
