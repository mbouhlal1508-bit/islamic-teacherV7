import sys
sys.stdout.reconfigure(encoding='utf-8')
with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

g9 = 'التاسع'

for data_name in ["TEST_QUESTIONS", "WS_DATA"]:
    dstart = html.find(data_name + " = {")
    g9_start = html.find("'" + g9 + "'", dstart)
    
    # Read a reasonable chunk after grade 9 key
    chunk = html[g9_start:g9_start+30000]
    
    # Count unique lesson keys (words after ' that look like lesson names)
    import re
    keys = re.findall(r"'([^']+?)':\s*\{", chunk)
    # Filter out the grade key
    lesson_keys = [k for k in keys if k not in (g9, 'السابع', 'الثامن')]
    from collections import Counter
    cnt = Counter(lesson_keys)
    dups = {k: v for k, v in cnt.items() if v > 1}
    
    print(f"\n{data_name}['{g9}']:")
    print(f"  Lesson keys found: {len(set(lesson_keys))}")
    print(f"  Authorized (24): 24")
    if dups:
        print(f"  DUPLICATES: {dups}")
    else:
        print(f"  No duplicates ✓")
    
    # Verify which of the 24 authorized lessons are present
    authorized = [
        "سورة مريم (1-11) - المد - تلاوة وتجويد",
        "سورة مريم (12-26) - المد - تلاوة وتجويد",
        "سورة مريم (27-39) - المد - تلاوة وتجويد",
        "سورة مريم (40-50) - المد - تلاوة وتجويد",
        "سورة التغابن (1-6) \u2013 (حفظ)",
        "سورة التغابن (1-6) \u2013 تسميع",
        "سورة التغابن (7-12) \u2013 (حفظ)",
        "سورة التغابن (7-12) \u2013 (تسميع)",
        "سورة التغابن (13-18) \u2013 (حفظ)",
        "الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1 - تفسير",
        "الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج2 \u2013 تفسير",
        "البر والإثم ج 1 - شرح وحفظ",
        "البر والإثم ج 2 - شرح وحفظ",
        "الشرك ج1",
        "الشرك ج2",
        "مشروعية الزكاة وأحكامها ج 1",
        "مشروعية الزكاة وأحكامها ج 2",
        "الأموال التي تجب سيها الزكاة ج 1",
        "الأموال التي تجب سيها الزكاة ج 2",
        "الأموال التي تجب سيها الزكاة ج 3",
        "يوم حنين (8 ه) ج1",
        "يوم حنين (8 ه) ج2",
        "الصبر (أهميته وثماره) ج 1",
        "الصبر (أهميته وثماره) ج 2",
    ]
    
    present = [l for l in authorized if l in lesson_keys]
    missing = [l for l in authorized if l not in lesson_keys]
    print(f"  Authorized lessons present: {len(present)}/24")
    if missing:
        for m in missing:
            print(f"    MISSING: {m[:60]}")
