import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Find all lesson titles in TEST_QUESTIONS['التاسع']
tq_start = html.find("TEST_QUESTIONS = {")
tq_g9 = html.find("'" + 'التاسع' + "'", tq_start)
tq_g9_end = html.find("'" + 'الثامن' + "'", tq_start)  # next grade

# Extract all quoted keys between these positions
tq_block = html[tq_g9:tq_g9_end]
keys = re.findall(r"'([^']+?)':\s*\{", tq_block)

# Find duplicates
from collections import Counter
counts = Counter(keys)
dups = {k: v for k, v in counts.items() if v > 1}

print("=== TEST_QUESTIONS Grade 9 keys ===")
print(f"Total keys: {len(keys)}, Unique: {len(counts)}")
if dups:
    print(f"\nDUPLICATES FOUND: {len(dups)}")
    for k, v in dups.items():
        print(f"  '{k}' appears {v}x")
else:
    print("No duplicates in TEST_QUESTIONS ✓")

# Same for WS_DATA
ws_start = html.find("WS_DATA = {")
ws_g9 = html.find("'" + 'التاسع' + "'", ws_start)
ws_g9_end = html.find("'" + 'الثامن' + "'", ws_start)

ws_block = html[ws_g9:ws_g9_end]
ws_keys = re.findall(r"'([^']+?)':\s*\{", ws_block)
ws_counts = Counter(ws_keys)
ws_dups = {k: v for k, v in ws_counts.items() if v > 1}

print(f"\n=== WS_DATA Grade 9 keys ===")
print(f"Total keys: {len(ws_keys)}, Unique: {len(ws_counts)}")
if ws_dups:
    print(f"\nDUPLICATES FOUND: {len(ws_dups)}")
    for k, v in ws_dups.items():
        print(f"  '{k}' appears {v}x")
else:
    print("No duplicates in WS_DATA ✓")

# Also check GRADE9_DATA
g9_start = html.find("var GRADE9_DATA = {")
g9_b2_start = html.find("var GRADE9_B2 = {")
g9_block = html[g9_start:g9_b2_start]
g9_titles = re.findall(r"title:\s*'([^']+?)'", g9_block)
g9_counts = Counter(g9_titles)
g9_dups = {k: v for k, v in g9_counts.items() if v > 1}

print(f"\n=== GRADE9_DATA titles ===")
print(f"Total titles: {len(g9_titles)}, Unique: {len(g9_counts)}")
if g9_dups:
    print(f"\nDUPLICATES FOUND: {len(g9_dups)}")
    for k, v in g9_dups.items():
        print(f"  '{k}' appears {v}x")
else:
    print("No duplicates in GRADE9_DATA ✓")
