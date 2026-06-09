import sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Official Grade 9 Semester 1 Bab 1 lessons
lessons = [
    'سورة مريم (1-11) - المد - تلاوة وتجويد',
    'سورة مريم (12-26) - المد - تلاوة وتجويد',
    'سورة مريم (27-39) - المد - تلاوة وتجويد',
    'سورة مريم (40-50) - المد - تلاوة وتجويد',
    'سورة التغابن (1-6) – (حفظ)',
    'سورة التغابن (1-6) – تسميع',
    'سورة التغابن (7-12) – (حفظ)',
    'سورة التغابن (7-12) – (تسميع)',
    'سورة التغابن (13-18) – (حفظ)',
    'الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1 - تفسير',
    'الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج2 – تفسير',
    'البر والإثم ج 1 - شرح وحفظ',
    'البر والإثم ج 2 - شرح وحفظ',
    'الشرك ج1',
    'الشرك ج2',
    'مشروعية الزكاة وأحكامها ج 1',
    'مشروعية الزكاة وأحكامها ج 2',
    'الأموال التي تجب سيها الزكاة ج 1',
    'الأموال التي تجب سيها الزكاة ج 2',
    'الأموال التي تجب سيها الزكاة ج 3',
    'يوم حنين (8 ه) ج1',
    'يوم حنين (8 ه) ج2',
    'الصبر (أهميته وثماره) ج 1',
    'الصبر (أهميته وثماره) ج 2',
]

all_ok = True
print(f"{'Lesson':<70} {'Count':>5}")
print("=" * 75)
for l in lessons:
    c = html.count("'" + l + "'")
    status = "✓" if c >= 2 else "✗"
    if c < 2: all_ok = False
    print(f"{l:<65} {c:>3} {status}")

print(f"\nTotal: {len(lessons)}/{len(lessons)}")
print(f"Result: {'ALL OK' if all_ok else 'ISSUES'}")

# Also verify count per section
print("\n--- Per section ---")
tq_marker = "TEST_QUESTIONS = {"
ws_marker = "WS_DATA = {"
g9_marker = "var GRADE9_DATA = {"

tq_start = html.find(tq_marker)
ws_start = html.find(ws_marker)
g9_start = html.find(g9_marker)

tq_section = html[tq_start:tq_start+50000]
ws_section = html[ws_start:ws_start+50000]
g9_section = html[g9_start:g9_start+15000]

t9 = "'" + 'التاسع' + "'"
print("TEST_QUESTIONS grade 9 section count:", tq_section.count(t9))
print("WS_DATA grade 9 section count:", ws_section.count(t9))

tq_count = sum(1 for l in lessons if l in tq_section)
ws_count = sum(1 for l in lessons if l in ws_section)
g9_count = sum(1 for l in lessons if l in g9_section)

print(f"Lessons in TEST_QUESTIONS grade 9: {tq_count}/24")
print(f"Lessons in WS_DATA grade 9: {ws_count}/24")
print(f"Lessons in GRADE9_DATA: {g9_count}/24")
