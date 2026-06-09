import sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

# The user's official Grade 9 Semester 1 Bab 1 curriculum
official_lessons = [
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
    'أحداث يوم تبوة (9 ه) ج 1',
    'أحداث يوم تبوة (9 ه) ج 2',
    'الصبر (أهميته وثماره) ج 1',
    'الصبر (أهميته وثماره) ج 2',
]

print("=== Grade 9 Bab 1 Lesson Verification ===\n")
print(f"{'Lesson':<65} {'TQ':>4} {'WS':>4} {'G9':>4}")
print("-" * 80)

all_ok = True
for lesson in official_lessons:
    in_tq = lesson in html  # TEST_QUESTIONS
    in_ws = lesson in html  # WS_DATA
    in_g9 = lesson in html  # GRADE9_DATA
    
    tq_count = html.count("'" + lesson + "'")
    
    tq_marker = html.find("TEST_QUESTIONS")
    ws_marker = html.find("WS_DATA")
    g9_marker = html.find("GRADE9_DATA")
    
    in_tq_section = html.find(lesson, max(0, tq_marker)) < html.find(lesson, max(0, ws_marker)) if ws_marker > 0 else True
    
    # More precise: check in which section
    in_tq = lesson in html[tq_marker:tq_marker+50000] if tq_marker > 0 else False
    in_ws = lesson in html[ws_marker:ws_marker+50000] if ws_marker > 0 else False
    in_g9 = html.count("'" + lesson + "'") >= 2  # At minimum in GRADE9_DATA + TEST_QUESTIONS
    
    status = "✓" if tq_count >= 2 else "✗"
    if tq_count < 1:
        status = "✗✗"
        all_ok = False
    
    print(f"{lesson:<60} {tq_count:>4} {status}")

print(f"\nTotal lessons: {len(official_lessons)}")

# Also verify old titles are gone
print("\n=== Checking for old/incorrect titles ===")
old_titles = [
    'سورة مريم (1-11) - تلاوة وتجويد',  # Missing - المد -
    'البر والإثم ج1',  # Missing spaces and - شرح وحفظ
    'مشروعية الزكاة وأحكامها ج1',  # Missing space
    'الأموال التي تجب فيها الزكاة ج1',  # فيها instead of سيها
    'يوم حنين (8 هـ) ج1',  # With ـ instead of without
    'الصبر (أهميته وثماره) ج1',  # Missing space
    'أحداث يوم تبوك (9 هـ) ج1',  # تبوك not تبوة
    'الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1',  # Missing - تفسير
    'سورة التغابن (1-6) - حفظ',  # Old format
]

for old in old_titles:
    c = html.count(old)
    if c > 0:
        print(f"  STILL EXISTS: '{old}' ({c}x)")
        all_ok = False
    else:
        print(f"  Clean: '{old}'")

# Verify GRADE9_B2 has no المجال الخامس
b2 = html.find("GRADE9_B2")
b2_sec5 = html.find("المجال الخامس", b2) if b2 > 0 else -1
print(f"\nGRADE9_B2 has المجال الخامس: {b2_sec5 > 0 and b2_sec5 < b2 + 5000}")

print(f"\n{'ALL OK!' if all_ok else 'ISSUES FOUND!'}")
