import sqlite3
conn = sqlite3.connect('dp100_questions.db')
c = conn.cursor()
c.execute('SELECT COUNT(*) FROM questions WHERE correct_indices_json IS NULL OR correct_indices_json = ""')
null_correct = c.fetchone()[0]
c.execute('SELECT COUNT(*) FROM questions WHERE rationale_text IS NULL OR rationale_text = ""')
null_rationale = c.fetchone()[0]
c.execute('SELECT COUNT(*) FROM questions')
total = c.fetchone()[0]

# Duplicate detection by text_hash
c.execute('SELECT text_hash, COUNT(*) as cnt FROM questions GROUP BY text_hash HAVING cnt > 1')
duplicate_groups = c.fetchall()
num_duplicate_groups = len(duplicate_groups)
total_duplicates = sum(cnt for _, cnt in duplicate_groups)

# Robust incomplete options: parse options_json and count non-empty after strip
c.execute('SELECT options_json FROM questions')
incomplete_options = 0
for row in c.fetchall():
    try:
        import json
        opts = json.loads(row[0])
        non_empty = [o for o in opts if o.strip()]
        if len(non_empty) < 4:
            incomplete_options += 1
    except:
        incomplete_options += 1  # If can't parse, consider incomplete

# Mojibake scan
mojibake_chars = ['â€™', 'â€œ', 'â€', 'â€“', 'â€”', 'Â®', 'Â™', 'Â£', 'Â€']
c.execute('SELECT question_text, options_json, rationale_text FROM questions')
mojibake_count = 0
for q, o, r in c.fetchall():
    texts = [q or '', r or '']
    try:
        opts = json.loads(o)
        texts.extend(opts)
    except:
        pass
    for t in texts:
        if any(char in t for char in mojibake_chars):
            mojibake_count += 1
            break

print('Total questions:', total)
print('Questions with missing correct_indices_json:', null_correct)
print('Questions with missing rationale_text:', null_rationale)
print('Questions with incomplete options (<4 non-empty):', incomplete_options)
print('Duplicate groups by text_hash:', num_duplicate_groups, '(total duplicate entries:', total_duplicates, ')')
print('Questions with mojibake:', mojibake_count)

# Sample duplicate groups
if duplicate_groups:
    print('\nSample duplicate groups:')
    for th, cnt in duplicate_groups[:3]:
        c.execute('SELECT question_hash FROM questions WHERE text_hash = ?', (th,))
        hashes = [r[0][:8] + '...' for r in c.fetchall()]
        print(f"  Text hash {th[:8]}...: {cnt} entries - {', '.join(hashes)}")

conn.close()