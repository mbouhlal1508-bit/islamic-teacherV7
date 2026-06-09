import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

g9 = 'التاسع'
g8 = 'الثامن'

# Find TEST_QUESTIONS grade 9 section
tq = html.find('TEST_QUESTIONS = {')
start = html.find("'" + g9 + "'", tq)
end = html.find("'" + g8 + "'", start + 10)
tq_g9_block = html[start:end]

# Extract all keys
keys = re.findall(r"'([^']+?)':\s*\{", tq_g9_block)
from collections import Counter
cnt = Counter(keys)
dups = {k: v for k, v in cnt.items() if v > 1}

print(f"TEST_QUESTIONS['التاسع']: {len(keys)} keys, {len(cnt)} unique")
if dups:
    print(f"DUPLICATES ({len(dups)}):")
    for k, v in dups.items():
        print(f"  {k} ({v}x)")
else:
    print("No duplicates ✓")

# WS_DATA
ws = html.find('WS_DATA = {')
ws_start = html.find("'" + g9 + "'", ws)
ws_end = html.find("'" + g8 + "'", ws_start + 10)
ws_g9_block = html[ws_start:ws_end]
ws_keys = re.findall(r"'([^']+?)':\s*\{", ws_g9_block)
ws_cnt = Counter(ws_keys)
ws_dups = {k: v for k, v in ws_cnt.items() if v > 1}

print(f"\nWS_DATA['التاسع']: {len(ws_keys)} keys, {len(ws_cnt)} unique")
if ws_dups:
    print(f"DUPLICATES ({len(ws_dups)}):")
    for k, v in ws_dups.items():
        print(f"  {k} ({v}x)")
else:
    print("No duplicates ✓")

# Also print all keys for reference
print(f"\nTEST_QUESTIONS keys:")
for k in sorted(cnt.keys()):
    print(f"  {k}")

print(f"\nWS_DATA keys:")
for k in sorted(ws_cnt.keys()):
    print(f"  {k}")
