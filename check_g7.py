import sys, re
sys.stdout.reconfigure(encoding='utf-8')
with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

g7 = 'السابع'
g9 = 'التاسع'
g8 = 'الثامن'

# TEST_QUESTIONS Grade 7 count
tq = html.find('TEST_QUESTIONS = {')
g7_start = tq  # grade 7 comes first in TEST_QUESTIONS
g7_end = html.find("'" + g7 + "'", g7_start)
g7_end = html.find("'" + g8 + "'", g7_end + 10)
g7_block = html[g7_start:g7_end]
keys = re.findall(r"'([^']+?)':\s*\{", g7_block)
print(f"TEST_QUESTIONS Grade 7: {len(keys)} lesson keys")
for k in keys[:5]:
    print(f"  {k[:60]}")

# WS_DATA Grade 7 count  
ws = html.find('WS_DATA = {')
ws_g7_start = ws
ws_g7_end = html.find("'" + g7 + "'", ws)
ws_g7_end = html.find("'" + g9 + "'", ws_g7_end + 10)
ws_block = html[ws_g7_start:ws_g7_end]
ws_keys = re.findall(r"'([^']+?)':\s*\{", ws_block)
print(f"\nWS_DATA Grade 7: {len(ws_keys)} lesson keys")
for k in ws_keys[:5]:
    print(f"  {k[:60]}")
