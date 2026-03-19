import csv
import json
from collections import defaultdict

# Read CSV and handle missing is_complete
with open('dp100_questions_bank.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

incomplete = []
duplicate_groups = defaultdict(list)

for row in rows:
    # Handle missing is_complete
    is_comp = row.get('is_complete', '').strip()
    if is_comp == '' or is_comp == '0':
        incomplete.append(row)
    
    # Detect duplicates by normalized question_text
    q_text = row.get('question_text', '').strip().lower()
    duplicate_groups[q_text].append(row['question_hash'][:8] + '...')

# Filter actual duplicates
actual_duplicates = {k: v for k, v in duplicate_groups.items() if len(v) > 1}

print(f'Incomplete questions: {len(incomplete)}')
if incomplete:
    print('Sample incomplete:')
    for row in incomplete[:2]:
        print(f"  Hash: {row['question_hash'][:20]}..., Options: {row['options_json']}")

print(f'Duplicate groups by question text: {len(actual_duplicates)}')
if actual_duplicates:
    print('Sample duplicates:')
    for text, hashes in list(actual_duplicates.items())[:2]:
        print(f"  Text: {text[:50]}... - Hashes: {', '.join(hashes)}")

# Mojibake scan in CSV
mojibake_chars = ['â€™', 'â€œ', 'â€', 'â€“', 'â€”', 'Â®', 'Â™', 'Â£', 'Â€']
mojibake_rows = 0
for row in rows:
    texts = [row.get('question_text', ''), row.get('rationale_text', '')]
    try:
        opts = json.loads(row.get('options_json', '[]'))
        texts.extend(opts)
    except:
        pass
    if any(any(char in t for char in mojibake_chars) for t in texts):
        mojibake_rows += 1

print(f'Rows with mojibake in CSV: {mojibake_rows}')