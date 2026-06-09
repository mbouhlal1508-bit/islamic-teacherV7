import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Check old حدث titles
old_events = ['أحداث يوم تبوك (9 هـ) ج1', 'أحداث يوم تبوك (9 هـ) ج2']
for e in old_events:
    c = html.count(e)
    print(f"'{e}': {c} remaining" if c > 0 else f"'{e}': clean")

# Check old "فيها" in grade 9
old_zakah = ['الأموال التي تجب فيها الزكاة ج1', 'الأموال التي تجب فيها الزكاة ج2', 'الأموال التي تجب فيها الزكاة ج3']
for z in old_zakah:
    c = html.count(z)
    if c > 0:
        print(f"WARNING: '{z}' still exists ({c}x)")
    else:
        print(f"'{z}': clean")

# Check old format سورة التغابن
old_tagh = ['سورة التغابن (1-6) - حفظ', 'سورة التغابن (1-6) - تسميع',
            'سورة التغابن (7-12) - حفظ', 'سورة التغابن (7-12) - تسميع',
            'سورة التغابن (13-18) - حفظ']
for t in old_tagh:
    c = html.count(t)
    if c > 0:
        print(f"WARNING: '{t}' still exists ({c}x)")

# Verify empty array in GRADE9_B2
marker = "'المجال الخامس: السيرة النبوية والبحوث': []"
b2_start = html.find("var GRADE9_B2 = {")
if b2_start > 0:
    idx = html.find(marker, b2_start)
    if idx > 0:
        print("GRADE9_B2 المجال الخامس: empty array ✓")
    else:
        print("WARNING: GRADE9_B2 المجال الخامس NOT found as empty array")

print("\nAll checks complete.")
