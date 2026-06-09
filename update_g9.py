import re, sys, os
sys.stdout.reconfigure(encoding='utf-8')

html_path = r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html'
backup_path = html_path.replace('.html', '_BACKUP2.html')

with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

# ============================================================
# Define old->new title mappings for Grade 9 Bab 1
# ============================================================
title_mappings = [
    # (old_title, new_title)
    ('سورة التغابن (1-6) - حفظ', 'سورة التغابن (1-6) – (حفظ)'),
    ('سورة التغابن (1-6) - تسميع', 'سورة التغابن (1-6) – تسميع'),
    ('سورة التغابن (7-12) - حفظ', 'سورة التغابن (7-12) – (حفظ)'),
    ('سورة التغابن (7-12) - تسميع', 'سورة التغابن (7-12) – (تسميع)'),
    ('سورة التغابن (13-18) - حفظ', 'سورة التغابن (13-18) – (حفظ)'),
    ('الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1', 'الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1 - تفسير'),
    ('الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج2', 'الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج2 – تفسير'),
    ('البر والإثم ج1', 'البر والإثم ج 1 - شرح وحفظ'),
    ('البر والإثم ج2', 'البر والإثم ج 2 - شرح وحفظ'),
    ('مشروعية الزكاة وأحكامها ج1', 'مشروعية الزكاة وأحكامها ج 1'),
    ('مشروعية الزكاة وأحكامها ج2', 'مشروعية الزكاة وأحكامها ج 2'),
    ('الأموال التي تجب فيها الزكاة ج1', 'الأموال التي تجب سيها الزكاة ج 1'),
    ('الأموال التي تجب فيها الزكاة ج2', 'الأموال التي تجب سيها الزكاة ج 2'),
    ('الأموال التي تجب فيها الزكاة ج3', 'الأموال التي تجب سيها الزكاة ج 3'),
    ('يوم حنين (8 هـ) ج1', 'يوم حنين (8 ه) ج1'),
    ('يوم حنين (8 هـ) ج2', 'يوم حنين (8 ه) ج2'),
    ('الصبر (أهميته وثماره) ج1', 'الصبر (أهميته وثماره) ج 1'),
    ('الصبر (أهميته وثماره) ج2', 'الصبر (أهميته وثماره) ج 2'),
]

# Additional: "أحداث يوم تبوك" moves from B2 to Bab 1
# We'll add it to GRADE9_DATA and remove from GRADE9_B2
title_mappings_remove = [
    'أحداث يوم تبوك (9 هـ) ج1',
    'أحداث يوم تبوك (9 هـ) ج2',
]

# The new "أحداث يوم تبوة" lessons to add
new_events_lessons = [
    "{ title: 'أحداث يوم تبوة (9 ه) ج 1', outcomes: 'يعرّف بيوم تبوك\\nيوضح أسباب يوم تبوك\\nيسرد أحداث اليوم', obj: ['أن يعرّف بيوم تبوك','أن يوضح أسباب يوم تبوك','أن يسرد أحداث اليوم'], strategery: [0,1,2,6,7], toolsIdx: [0,2,3,4,5] }",
    "{ title: 'أحداث يوم تبوة (9 ه) ج 2', outcomes: 'يستنتج الدروس المستفادة من اليوم\\nيربط بين الأحداث والعبر\\nيلخص نتائج اليوم', obj: ['أن يستنتج الدروس المستفادة من اليوم','أن يربط بين الأحداث والعبر','أن يلخص نتائج اليوم'], strategery: [0,1,2,6,7,15], toolsIdx: [0,2,3,4,5] }",
]

print("=== Applying lesson title mappings ===")

# Apply each old->new replacement across the entire HTML
for old_title, new_title in title_mappings:
    count = html.count(old_title)
    if count > 0:
        html = html.replace(old_title, new_title)
        print(f"  Replaced '{old_title}' -> '{new_title}' ({count} occurrences)")
    else:
        print(f"  WARNING: '{old_title}' not found!")

# ============================================================
# Handle "أحداث يوم تبوك" -> "أحداث يوم تبوة" + move to GRADE9_DATA
# ============================================================

# First, replace the titles wherever they appear
for old_title in title_mappings_remove:
    count = html.count(old_title)
    if count > 0:
        print(f"  Found '{old_title}' ({count} occurrences) - will remove from GRADE9_B2")

# Find the "أحداث يوم تبوك" entries in GRADE9_B2 and remove them
# The block is in المجال الخامس: السيرة النبوية والبحوث within GRADE9_B2
# We need to remove these two entries and potentially the whole field if empty

# The specific entries in GRADE9_B2:
#         { title: 'أحداث يوم تبوك (9 هـ) ج1', ... },
#         { title: 'أحداث يوم تبوك (9 هـ) ج2', ... }
# After replacement, they become:
#         { title: 'أحداث يوم تبوة (9 ه) ج 1', ... },
#         { title: 'أحداث يوم تبوة (9 ه) ج 2', ... }

# Remove them from GRADE9_B2 المجال الخامس section
# Find the block in GRADE9_B2
b2_start = html.find("var GRADE9_B2 = {")
b2_end_marker = "};" 
# Find the matching end of GRADE9_B2
depth = 0
b2_end = -1
brace_start = html.index("{", b2_start)
for i in range(brace_start, len(html)):
    if html[i] == '{': depth += 1
    elif html[i] == '}':
        depth -= 1
        if depth == 0:
            b2_end = i + 1
            break

# Within GRADE9_B2, find and modify المجال الخامس
# Remove the two "أحداث يوم تبوة" entries and the field if empty
# Pattern: 'المجال الخامس: السيرة النبوية والبحوث': [ ...two entries... ],
field5_pattern = r"'المجال الخامس: السيرة النبوية والبحوث':\s*\[\s*\{[^}]*\},\s*\{[^}]*\}\s*\],?"
# Replace with empty array or remove
html = re.sub(
    r"'المجال الخامس: السيرة النبوية والبحوث':\s*\[\s*\{[^}]*?title:\s*'أحداث يوم تبوة \(9 ه\) ج 1'[^}]*\},\s*\{[^}]*?title:\s*'أحداث يوم تبوة \(9 ه\) ج 2'[^}]*\}\s*\],?\s*",
    "",
    html
)

print("\n=== Removed 'أحداث يوم تبوة' entries from GRADE9_B2 ===")

# Now add them to GRADE9_DATA المجال الخامس
# Find the المجال الخامس section in GRADE9_DATA and add the new entries
g9_field5_pattern = r"('المجال الخامس: السيرة النبوية والبحوث':\s*\[\s*\{[^}]*?\},\s*\{[^}]*?\}\s*\])"

# After title replacements, the field 5 in GRADE9_DATA should have يوم حنين entries
# We'll insert the new entries after them
g9_data_field5 = html.find("'المجال الخامس: السيرة النبوية والبحوث'", html.find("var GRADE9_DATA = {"))
# Find the closing bracket of this field's array
field5_array_start = html.index("[", html.index(":", g9_data_field5))
depth = 0
field5_array_end = -1
for i in range(field5_array_start, len(html)):
    if html[i] == '[': depth += 1
    elif html[i] == ']':
        depth -= 1
        if depth == 0:
            field5_array_end = i
            break

# Insert new entries before the closing ]
insert_text = ",\n        { title: 'أحداث يوم تبوة (9 ه) ج 1', outcomes: 'يعرّف بيوم تبوك\\nيوضح أسباب يوم تبوك\\nيسرد أحداث اليوم', obj: ['أن يعرّف بيوم تبوك','أن يوضح أسباب يوم تبوك','أن يسرد أحداث اليوم'], strategery: [0,1,2,6,7], toolsIdx: [0,2,3,4,5] },\n        { title: 'أحداث يوم تبوة (9 ه) ج 2', outcomes: 'يستنتج الدروس المستفادة من اليوم\\nيربط بين الأحداث والعبر\\nيلخص نتائج اليوم', obj: ['أن يستنتج الدروس المستفادة من اليوم','أن يربط بين الأحداث والعبر','أن يلخص نتائج اليوم'], strategery: [0,1,2,6,7,15], toolsIdx: [0,2,3,4,5] }"

html = html[:field5_array_end] + insert_text + "\n      " + html[field5_array_end:]

print("\n=== Added 'أحداث يوم تبوة' entries to GRADE9_DATA ===")

# Also remove the duplicate سورة التغابن (13-18) from GRADE9_B2
# After replacement, the title is now: سورة التغابن (13-18) – (حفظ)
# Let's find and remove it from GRADE9_B2
html = re.sub(
    r"\{\s*title:\s*'سورة التغابن \(13-18\) – \(حفظ\)'[^}]*\},\s*",
    "",
    html
)

print("=== Removed duplicate 'سورة التغابن (13-18)' from GRADE9_B2 ===")

# ============================================================
# Write output
# ============================================================

# Create backup of current state
if not os.path.exists(backup_path):
    import shutil
    shutil.copy2(html_path, backup_path)
    print(f"\nBackup saved to: {backup_path}")

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"Written to: {html_path}")
print(f"File size: {len(html)} bytes")

# Validation
print("\n=== Validation ===")
for old, new in title_mappings:
    oc = html.count(old)
    nc = html.count(new)
    if oc > 0:
        print(f"  WARNING: '{old}' still has {oc} remaining occurrences")
    if nc == 0:
        print(f"  WARNING: '{new}' has 0 occurrences!")

# Check new titles
print(f"  'أحداث يوم تبوة (9 ه) ج 1' count: {html.count('أحداث يوم تبوة (9 ه) ج 1')}")
print(f"  'أحداث يوم تبوة (9 ه) ج 2' count: {html.count('أحداث يوم تبوة (9 ه) ج 2')}")
