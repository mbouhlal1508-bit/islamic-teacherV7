import re, sys, os, shutil
sys.stdout.reconfigure(encoding='utf-8')

html_path = r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html'

with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

# ============================================================
# 1. Apply all lesson title mappings (old -> new)
# ============================================================
# IMPORTANT: order matters - apply more specific before general
mappings = [
    # تغابن lessons (add parentheses, use long dash)
    ("سورة التغابن (1-6) - تسميع", "سورة التغابن (1-6) – تسميع"),
    ("سورة التغابن (7-12) - تسميع", "سورة التغابن (7-12) – (تسميع)"),
    ("سورة التغابن (7-12) - حفظ", "سورة التغابن (7-12) – (حفظ)"),
    ("سورة التغابن (1-6) - حفظ", "سورة التغابن (1-6) – (حفظ)"),
    ("سورة التغابن (13-18) - حفظ", "سورة التغابن (13-18) – (حفظ)"),
    # الندامة lessons (add - تفسير suffix) - MUST be before generic ج1/ج2 patterns
    ("الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1", "الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1 - تفسير"),
    ("الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج2", "الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج2 – تفسير"),
    # أحداث يوم (replace تبوك -> تبوة, remove ـ, add spaces)
    ("أحداث يوم تبوك (9 هـ) ج1", "أحداث يوم تبوة (9 ه) ج 1"),
    ("أحداث يوم تبوك (9 هـ) ج2", "أحداث يوم تبوة (9 ه) ج 2"),
    # البر والإثم
    ("البر والإثم ج1", "البر والإثم ج 1 - شرح وحفظ"),
    ("البر والإثم ج2", "البر والإثم ج 2 - شرح وحفظ"),
    # مشروعية الزكاة
    ("مشروعية الزكاة وأحكامها ج1", "مشروعية الزكاة وأحكامها ج 1"),
    ("مشروعية الزكاة وأحكامها ج2", "مشروعية الزكاة وأحكامها ج 2"),
    # الأموال that تجب سيها (replace فيها with سيها)
    ("الأموال التي تجب فيها الزكاة ج3", "الأموال التي تجب سيها الزكاة ج 3"),
    ("الأموال التي تجب فيها الزكاة ج2", "الأموال التي تجب سيها الزكاة ج 2"),
    ("الأموال التي تجب فيها الزكاة ج1", "الأموال التي تجب سيها الزكاة ج 1"),
    # يوم حنين (remove ـ from هـ)
    ("يوم حنين (8 هـ) ج1", "يوم حنين (8 ه) ج1"),
    ("يوم حنين (8 هـ) ج2", "يوم حنين (8 ه) ج2"),
    # الصبر (add space before ج)
    ("الصبر (أهميته وثماره) ج1", "الصبر (أهميته وثماره) ج 1"),
    ("الصبر (أهميته وثماره) ج2", "الصبر (أهميته وثماره) ج 2"),
]

print("=== Applying title mappings ===")
for old_t, new_t in mappings:
    count = html.count(old_t)
    if count > 0:
        html = html.replace(old_t, new_t)
        print(f"  OK: '{old_t}' -> '{new_t}' ({count}x)")
    else:
        print(f"  NOT FOUND: '{old_t}'")

# ============================================================
# 2. Remove duplicate entries from GRADE9_B2
# ============================================================

# Remove "أحداث يوم تبوة (9 ه) ج 1/2" from GRADE9_B2
# Find the range of GRADE9_B2
b2_start = html.find("var GRADE9_B2 = {")
if b2_start < 0:
    print("ERROR: GRADE9_B2 not found!")
    sys.exit(1)

# Find the المجال الخامس in GRADE9_B2 and remove those two entries
# Pattern: locate the specific block in GRADE9_B2
b2_field5 = html.find("'المجال الخامس: السيرة النبوية والبحوث'", b2_start)
if b2_field5 > 0:
    # Find the matching closing bracket of this field's array
    arr_start = html.index("[", html.index(":", b2_field5))
    arr_end = html.index("]", arr_start) + 1
    
    field5_block = html[arr_start:arr_end]
    print(f"\nGRADE9_B2 المجال الخامس block length: {len(field5_block)} chars")
    
    # The entries we want to remove contain "أحداث يوم تبوة"
    # After our replacement, they should now have the new title
    has_taboo = "أحداث يوم تبوة" in field5_block
    has_tabuk = "أحداث يوم تبوك" in field5_block
    print(f"Contains 'أحداث يوم تبوة': {has_taboo}")
    print(f"Contains 'أحداث يوم تبوك': {has_tabuk}")
    
    # Remove the two entries
    # Pattern: \s*{ [^}]*أحداث يوم تبوة[^}]*},\s*{ [^}]*أحداث يوم تبوة[^}]*}\s*
    new_field5 = re.sub(
        r'\s*\{\s*title:\s*\'أحداث يوم تبوة \(9 ه\) ج 1\'[^}]*\},\s*\{\s*title:\s*\'أحداث يوم تبوة \(9 ه\) ج 2\'[^}]*\}\s*,?\s*',
        '',
        field5_block
    )
    
    if new_field5 != field5_block:
        html = html[:arr_start] + new_field5 + html[arr_end:]
        print("  Removed 'أحداث يوم تبوة' entries from GRADE9_B2")
    else:
        print("  No 'أحداث يوم تبوة' entries found in GRADE9_B2 (regex didn't match)")
        # Try with old title
        new_field5 = re.sub(
            r'\s*\{\s*title:\s*\'أحداث يوم تبوك \(9 هـ\) ج1\'[^}]*\},\s*\{\s*title:\s*\'أحداث يوم تبوك \(9 هـ\) ج2\'[^}]*\}\s*,?\s*',
            '',
            field5_block
        )
        if new_field5 != field5_block:
            html = html[:arr_start] + new_field5 + html[arr_end:]
            print("  Removed 'أحداث يوم تبوك' entries from GRADE9_B2")
        else:
            print("  WARNING: Regex didn't match either title format")

# Remove duplicate "سورة التغابن (13-18) – (حفظ)" from GRADE9_B2 only
# Find it in GRADE9_B2 section specifically
if b2_start > 0:
    b2_quran = html.find("'المجال الأول: القرآن الكريم'", b2_start)
    if b2_quran > 0:
        quran_arr_start = html.index("[", html.index(":", b2_quran))
        quran_arr_end = html.index("]", quran_arr_start) + 1
        quran_block = html[quran_arr_start:quran_arr_end]
        
        # Count occurrences of التغابن 13-18 in this block
        taghabun_count = quran_block.count("سورة التغابن (13-18)")
        print(f"\n'سورة التغابن (13-18)' in GRADE9_B2 Quran block: {taghabun_count}")
        
        if taghabun_count > 0:
            # Remove the entry
            new_quran = re.sub(
                r'\s*\{\s*title:\s*\'سورة التغابن \(13-18\) – \(حفظ\)\'[^}]*\}\s*,?\s*',
                '',
                quran_block
            )
            if new_quran != quran_block:
                html = html[:quran_arr_start] + new_quran + html[quran_arr_end:]
                print("  Removed duplicate 'سورة التغابن (13-18)' from GRADE9_B2")

# ============================================================
# 3. Add "أحداث يوم تبوة" to GRADE9_DATA المجال الخامس
# ============================================================
g9_start = html.find("var GRADE9_DATA = {")
if g9_start > 0:
    g9_field5 = html.find("'المجال الخامس: السيرة النبوية والبحوث'", g9_start)
    if g9_field5 > 0:
        arr_start = html.index("[", html.index(":", g9_field5))
        arr_end = html.index("]", arr_start) + 1
        field5_block = html[arr_start:arr_end]
        
        # Check if already contains "أحداث يوم تبوة"
        if "أحداث يوم تبوة" not in field5_block:
            # Add after the last entry in the array
            new_entries = ''',
        { title: 'أحداث يوم تبوة (9 ه) ج 1', outcomes: 'يعرّف بيوم تبوك\\nيوضح أسباب يوم تبوك\\nيسرد أحداث اليوم', obj: ['أن يعرّف بيوم تبوك','أن يوضح أسباب يوم تبوك','أن يسرد أحداث اليوم'], strategery: [0,1,2,6,7], toolsIdx: [0,2,3,4,5] },
        { title: 'أحداث يوم تبوة (9 ه) ج 2', outcomes: 'يستنتج الدروس المستفادة من اليوم\\nيربط بين الأحداث والعبر\\nيلخص نتائج اليوم', obj: ['أن يستنتج الدروس المستفادة من اليوم','أن يربط بين الأحداث والعبر','أن يلخص نتائج اليوم'], strategery: [0,1,2,6,7,15], toolsIdx: [0,2,3,4,5] }'''
            # Insert before the closing ]
            html = html[:arr_end - 1] + new_entries + "\n      " + html[arr_end - 1:]
            print("\nAdded 'أحداث يوم تبوة' entries to GRADE9_DATA")
        else:
            print("\n'أحداث يوم تبوة' already in GRADE9_DATA")

# ============================================================
# 4. Write output
# ============================================================
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"\n=== Done! File size: {len(html)} bytes ===")

# Final validation
print("\n=== Validation ===")
checks = [
    "سورة التغابن (1-6) – (حفظ)",
    "سورة التغابن (1-6) – تسميع",
    "سورة التغابن (7-12) – (حفظ)",
    "سورة التغابن (7-12) – (تسميع)",
    "سورة التغابن (13-18) – (حفظ)",
    "الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1 - تفسير",
    "الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج2 – تفسير",
    "البر والإثم ج 1 - شرح وحفظ",
    "البر والإثم ج 2 - شرح وحفظ",
    "مشروعية الزكاة وأحكامها ج 1",
    "مشروعية الزكاة وأحكامها ج 2",
    "الأموال التي تجب سيها الزكاة ج 1",
    "الأموال التي تجب سيها الزكاة ج 2",
    "الأموال التي تجب سيها الزكاة ج 3",
    "يوم حنين (8 ه) ج1",
    "يوم حنين (8 ه) ج2",
    "الصبر (أهميته وثماره) ج 1",
    "الصبر (أهميته وثماره) ج 2",
    "أحداث يوم تبوة (9 ه) ج 1",
    "أحداث يوم تبوة (9 ه) ج 2",
]

for check in checks:
    count = html.count(check)
    if count > 0:
        print(f"  OK: '{check}' appears {count}x")
    else:
        print(f"  MISSING: '{check}'")

# Also check for remaining old titles
old_checks = [
    "سورة التغابن (1-6) - حفظ",
    "سورة التغابن (1-6) - تسميع",
    "الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1" + " - تفسير",
]
# Check if old titles still exist without the new suffix
for old_t, _ in mappings:
    # Only check if the old title is NOT a substring of the new
    old_is_substr = any(old_t in new_t and old_t != new_t for _, new_t in mappings)
    if not old_is_substr:
        c = html.count(old_t)
        if c > 0:
            # But it could be part of the new title if the new title contains old_t
            new_t = dict(mappings).get(old_t, "")
            if old_t in new_t:
                continue  # It's part of the replacement, not a leftover
            print(f"  WARNING: Old title '{old_t}' still appears {c}x")
