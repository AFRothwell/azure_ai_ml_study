# Reports Folder

This folder is for optional file-based report outputs.

Most scripts in this project are now run in `db-only` mode by default and store report content in the SQLite DB report store.

Use `--persist-mode both` (or `file-only`) to materialize report files into this folder.

Examples:
```powershell
python backend\scripts\report_question_bank_quality.py --workspace-root . --bank-db backend/question_bank.db --persist-mode both
python backend\scripts\run_calibration_round.py --workspace-root . --persist-mode both
```



