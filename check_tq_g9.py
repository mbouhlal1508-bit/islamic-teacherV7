import sys
sys.stdout.reconfigure(encoding='utf-8')
with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()
g9 = 'التاسع'
tq = html.find('TEST_QUESTIONS = {')
g9_start = html.find("'" + g9 + "'", tq)
# Find the end: '  };' after the section
g9_end = html.find('  };', g9_start + 50)
# Print the section
section = html[g9_start:g9_end+5]
if len(section) > 600:
    print(section[:300])
    print("...")
    print(section[-300:])
else:
    print(section)
print(f"\nSection length: {len(section)}")
# Check if الحصة lessons are in this section
print(f"\nContains 'الحصة': {'الحصة' in section}")
