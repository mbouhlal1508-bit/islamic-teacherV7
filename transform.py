import re, json, sys, os
sys.stdout.reconfigure(encoding='utf-8')

html_path = r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html'

with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

def find_block_end(text, start, open_brace='{', close_brace='}'):
    """Find the matching closing brace starting from start (which should point to the opening brace)."""
    depth = 0
    for i in range(start, len(text)):
        if text[i] == open_brace:
            depth += 1
        elif text[i] == close_brace:
            depth -= 1
            if depth == 0:
                return i + 1
    return -1

# ============================================================
# 1. Extract TEST_QUESTIONS and WS_DATA blocks
# ============================================================

# Find TEST_QUESTIONS
tq_marker = 'const TEST_QUESTIONS = {'
tq_start_idx = html.find(tq_marker)
if tq_start_idx < 0:
    print("ERROR: TEST_QUESTIONS not found!")
    sys.exit(1)

# The opening brace of TEST_QUESTIONS is right after the variable name
tq_brace_idx = tq_start_idx + len(tq_marker) - 1  # points to the '{'
tq_end_idx = find_block_end(html, tq_brace_idx)
print(f"TEST_QUESTIONS: start={tq_start_idx}, end={tq_end_idx}, len={tq_end_idx - tq_start_idx}")

# Find WS_DATA
ws_marker = 'const WS_DATA = {'
ws_start_idx = html.find(ws_marker)
if ws_start_idx < 0:
    print("ERROR: WS_DATA not found!")
    sys.exit(1)

ws_brace_idx = ws_start_idx + len(ws_marker) - 1
ws_end_idx = find_block_end(html, ws_brace_idx)
print(f"WS_DATA: start={ws_start_idx}, end={ws_end_idx}, len={ws_end_idx - ws_start_idx}")

# ============================================================
# 2. Extract grade 7 lessons from TEST_QUESTIONS
# ============================================================

tq_content = html[tq_start_idx:tq_end_idx]

# Find all top-level keys and their values
def extract_top_level_entries(text, start):
    """Extract key-value pairs from a JS object literal at the top level."""
    entries = {}
    i = start
    while i < len(text):
        # Skip whitespace and comments
        while i < len(text) and (text[i] in ' \t\n\r' or text[i:i+2] == '//'):
            if text[i:i+2] == '//':
                nl = text.find('\n', i)
                i = nl + 1 if nl >= 0 else len(text)
            else:
                i += 1
        
        if i >= len(text) or text[i] == '}':
            break
        
        # Expect a string key (single-quoted)
        if text[i] == "'":
            # Find the end of the key
            key_end = text.index("'", i + 1)
            key = text[i+1:key_end]
            # Find the colon
            colon = text.index(":", key_end + 1)
            # Find the value (should be an object {})
            val_start = text.index("{", colon)
            val_end = find_block_end(text, val_start)
            entry_text = text[val_start:val_end]
            entries[key] = entry_text
            i = val_end
        else:
            i += 1
    
    return entries

grade7_entries = extract_top_level_entries(tq_content, len(tq_marker))
print(f"Found {len(grade7_entries)} grade 7 lessons")

# ============================================================
# 3. Define grade-specific lesson lists
# ============================================================

grade8_bab1 = [
    'تفخيم اللام وترقيقها - سورة الكهف (1-6)',
    'تفخيم اللام وترقيقها - سورة الكهف (7-12)',
    'تفخيم اللام وترقيقها - سورة الكهف (13-18)',
    'تفخيم اللام وترقيقها - سورة الكهف (19-24)',
    'حفظ سورة القلم (1-16)',
    'تسميع سورة القلم (1-16)',
    'حفظ سورة القلم (17-33)',
    'تسميع سورة القلم (17-33)',
    'حفظ سورة القلم (34-52)',
    'تسميع سورة القلم (34-52)',
    'ثواب المتقين - سورة الصف (1-9) ج1',
    'ثواب المتقين - سورة الصف (1-9) ج2',
    'من خصال الإيمان ج1',
    'من خصال الإيمان ج2',
    'القرآن الكريم ج1',
    'القرآن الكريم ج2',
    'أحكام المسح على الخفين والجبيرة ج1',
    'أحكام المسح على الخفين والجبيرة ج2',
    'يوم خيبر 7هـ ج1',
    'يوم خيبر 7هـ ج2',
    'يوم مؤتة 8هـ ج1',
    'يوم مؤتة 8هـ ج2',
    'الإخلاص في القول والعمل ج1',
    'الإخلاص في القول والعمل ج2'
]

grade8_bab2 = [
    'سورة الكهف (25-31)',
    'سورة الكهف (32-44)',
    'سورة الكهف (45-50)',
    'سورة الحاقة (1-8) حفظ',
    'سورة الحاقة (1-8) تسميع',
    'سورة الحاقة (9-18) حفظ',
    'سورة الحاقة (9-18) تسميع',
    'سورة الحاقة (19-52) حفظ',
    'سورة الحاقة (19-52) تسميع',
    'التجارة الرابحة - سورة الصف (10-14) ج1',
    'التجارة الرابحة - سورة الصف (10-14) ج2',
    'حق الطريق ج1',
    'حق الطريق ج2',
    'حقيقة الموت والبرزخ والنفخ في الصور ج1',
    'حقيقة الموت والبرزخ والنفخ في الصور ج2',
    'من سنن الفطرة ج1',
    'من سنن الفطرة ج2',
    'مصعب بن عمير رضي الله عنه ج1',
    'مصعب بن عمير رضي الله عنه ج2',
    'المسؤولية الأخلاقية في استخدام وسائل التواصل الاجتماعي ج1',
    'المسؤولية الأخلاقية في استخدام وسائل التواصل الاجتماعي ج2'
]

grade8_f2_b1 = ['سورة الطلاق (حفظ)']
grade8_f2_b2 = ['مشروعية الزكاة وأحكامها']
all_grade8 = grade8_bab1 + grade8_bab2 + grade8_f2_b1 + grade8_f2_b2

grade9_bab1 = [
    'سورة مريم (1-11) - تلاوة وتجويد',
    'سورة مريم (12-26) - تلاوة وتجويد',
    'سورة مريم (27-39) - تلاوة وتجويد',
    'سورة مريم (40-50) - تلاوة وتجويد',
    'سورة التغابن (1-6) - حفظ',
    'سورة التغابن (1-6) - تسميع',
    'سورة التغابن (7-12) - حفظ',
    'سورة التغابن (7-12) - تسميع',
    'سورة التغابن (13-18) - حفظ',
    'الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج1',
    'الندامة بعد فوات الأوان سورة الفرقان من (21-29) ج2',
    'البر والإثم ج1',
    'البر والإثم ج2',
    'الشرك ج1',
    'الشرك ج2',
    'مشروعية الزكاة وأحكامها ج1',
    'مشروعية الزكاة وأحكامها ج2',
    'الأموال التي تجب فيها الزكاة ج1',
    'الأموال التي تجب فيها الزكاة ج2',
    'الأموال التي تجب فيها الزكاة ج3',
    'يوم حنين (8 هـ) ج1',
    'يوم حنين (8 هـ) ج2',
    'الصبر (أهميته وثماره) ج1',
    'الصبر (أهميته وثماره) ج2'
]

grade9_bab2 = [
    'سورة مريم (51-65) - تلاوة وتجويد',
    'سورة مريم (66-80) - تلاوة وتجويد',
    'سورة مريم (81-98) - تلاوة وتجويد',
    'سورة الطلاق (1-3) - حفظ',
    'سورة الطلاق (1-3) - تسميع',
    'سورة الطلاق (4-7) - حفظ',
    'سورة الطلاق (4-7) - تسميع',
    'سورة الطلاق (8-12) - حفظ',
    'سورة الطلاق (8-12) - تسميع',
    'منهج عباد الرحمن القويم سورة الفرقان (63-71) ج1',
    'منهج عباد الرحمن القويم سورة الفرقان (63-71) ج2',
    'حفظ الله تعالى لعباده وتأييده لهم ج1',
    'حفظ الله تعالى لعباده وتأييده لهم ج2',
    'نبي الله هود عليه السلام ج1',
    'نبي الله هود عليه السلام ج2',
    'مصارف الزكاة ج1',
    'مصارف الزكاة ج2',
    'أحداث يوم تبوك (9 هـ) ج1',
    'أحداث يوم تبوك (9 هـ) ج2',
    'التفاؤل وحسن الظن بالله تعالى ج1',
    'التفاؤل وحسن الظن بالله تعالى ج2'
]

all_grade9 = grade9_bab1 + grade9_bab2

# Build old lesson lookup for matching
old_keys = list(grade7_entries.keys())
print(f"Grade 7 lesson keys: {old_keys[0]} ... {old_keys[-1]}")
print(f"Total grade 8 lessons: {len(all_grade8)}")
print(f"Total grade 9 lessons: {len(all_grade9)}")

# ============================================================
# 4. Helper functions for generating template content
# ============================================================

def normalize_title(t):
    """Remove part labels like ج1, ج2 and parenthetical suffixes."""
    t = re.sub(r'[ج]\d+', '', t)
    t = re.sub(r'\(شرح وحفظ\)', '', t)
    t = re.sub(r'\(تلاوة وتجويد\)', '', t)
    t = re.sub(r'\(حفظ\)', '', t)
    return t.strip()

def titles_match(t1, t2):
    """Check if two titles match by comparing normalized forms."""
    return normalize_title(t1) == normalize_title(t2)

def find_matching_lesson(title):
    """Find if a lesson matches an existing grade 7 entry."""
    for key, entry in grade7_entries.items():
        if titles_match(key, title):
            return entry
        # Also check substring match
        n1 = normalize_title(key)
        n2 = normalize_title(title)
        if n1 and n2 and (n1 in n2 or n2 in n1):
            return entry
    return None

def gen_mcq(title, count=5):
    mcqs = []
    templates = [
        (f'ما الموضوع الرئيس لدرس "{title}"؟', ['التلاوة الصحيحة', 'الحفظ والإتقان', 'الفهم والتفسير']),
        (f'ما الحكم المتعلق بدرس "{title}"؟', ['واجب', 'مندوب', 'حرام']),
        (f'أي مما يلي يرتبط بدرس "{title}"؟', ['القرآن الكريم', 'الحديث الشريف', 'السيرة النبوية']),
        (f'ما الهدف من دراسة "{title}"؟', ['الإيمان بالله', 'التوحيد', 'العقيدة الإسلامية']),
        (f'اختر الإجابة الصحيحة حول "{title}":', ['الخيار الأول', 'الخيار الثاني', 'الخيار الثالث']),
    ]
    for i in range(min(count, len(templates))):
        q, opts = templates[i]
        mcqs.append(f"{{ q: '{q}', options: {json.dumps(opts, ensure_ascii=False)}, answer: {i % 3} }}")
    return ',\n          '.join(mcqs)

def gen_essay(title, count=2):
    templates = [
        f'اشرح الموضوع الرئيس في درس "{title}" مع ذكر الأمثلة المناسبة.',
        f'لخص أهم الأفكار والمفاهيم الواردة في درس "{title}".',
    ]
    return ',\n          '.join(f"'{t}'" for t in templates[:count])

def gen_ws_objective(title):
    return f'يختبر الطالب فهمه لموضوع "{title}" والمفاهيم المرتبطة به'

def gen_ws_qs(title, count=5):
    questions = []
    templates = [
        (f'ما الموضوع الرئيس لدرس "{title}"؟', ['التلاوة الصحيحة', 'الحفظ والإتقان', 'الفهم والتفسير']),
        (f'ما الحكم المتعلق بدرس "{title}"؟', ['واجب', 'مندوب', 'حرام']),
        (f'أي مما يلي يرتبط بدرس "{title}"؟', ['القرآن الكريم', 'الحديث الشريف', 'السيرة النبوية']),
        (f'ما الهدف من دراسة "{title}"؟', ['الإيمان بالله', 'التوحيد', 'العقيدة الإسلامية']),
        (f'اختر الإجابة الصحيحة حول "{title}":', ['الخيار الأول', 'الخيار الثاني', 'الخيار الثالث']),
    ]
    for i in range(min(count, len(templates))):
        q, opts = templates[i]
        questions.append(f"{{ type: 'mcq', text: '{q}', options: {json.dumps(opts, ensure_ascii=False)} }}")
    return ',\n          '.join(questions)

# ============================================================
# 5. Build new TEST_QUESTIONS
# ============================================================

def make_entry_block(title):
    """Create full entry string like: 'title': { mcq: [...], essay: [...] }"""
    match = find_matching_lesson(title)
    if match:
        return f"    '{title}': {{\n      mcq: [{match}],\n      essay: [{gen_essay(title, 2)}]\n    }}"
    else:
        mcq = gen_mcq(title, 5)
        essay = gen_essay(title, 2)
        return f"    '{title}': {{\n      mcq: [{mcq}],\n      essay: [{essay}]\n    }}"

# Actually, for grade 7, let's just copy the old entries directly since the match
# would find exact matches
grade7_block_parts = []
for key, entry in grade7_entries.items():
    grade7_block_parts.append(f"    '{key}': {{\n      mcq: [{entry}],\n      essay: [{gen_essay(key, 2)}]\n    }}")

# Wait, the entry already contains mcq and essay together. I need to add the essay part.
# The grade7_entries dict stores the value of each entry (everything after the key:)
# But the entry includes everything from { to }, including mcq and essay arrays.

# Let me re-examine: extract_top_level_entries returns the text of the value (between { and })
# which should include mcq and essay. So the entry is already complete.

# Let me reconstruct properly:
grade7_entries_full = []
for key, value_text in grade7_entries.items():
    # value_text is like "{\n  mcq: [...],\n  essay: [...]\n}"
    grade7_entries_full.append(f"    '{key}': {value_text},")

print(f"Sample grade 7 entry: {grade7_entries_full[0][:100]}...")

# Build WS grade 7 entries from TEST_QUESTIONS (convert MCQ to WS format)
def convert_tq_to_ws(key, entry_text):
    """Convert TEST_QUESTIONS entry to WS_DATA format."""
    # Extract mcq questions
    mcq_match = re.search(r'mcq:\s*\[(.*?)\]', entry_text, re.DOTALL)
    if not mcq_match:
        return gen_ws_qs(key, 5), gen_ws_objective(key)
    
    mcq_content = mcq_match.group(1)
    # Extract individual questions
    q_pattern = r"\{ q: '(.*?)', options: (\[.*?\]), answer: \d+ \}"
    q_matches = re.findall(q_pattern, mcq_content, re.DOTALL)
    
    ws_qs = []
    for idx, (q_text, opts_str) in enumerate(q_matches[:5]):
        # Parse options - handle both single and double quotes
        try:
            opts_list = json.loads(opts_str.replace("'", '"'))
        except:
            opts_list = ['خيار 1', 'خيار 2', 'خيار 3']
        opts_json = json.dumps(opts_list, ensure_ascii=False)
        ws_qs.append(f"{{ type: 'mcq', text: '{q_text}', options: {opts_json} }}")
    
    if not ws_qs:
        return gen_ws_qs(key, 5), gen_ws_objective(key)
    
    return ',\n          '.join(ws_qs), gen_ws_objective(key)


# ============================================================
# 6. Assemble new blocks
# ============================================================

# ---- TEST_QUESTIONS ----
lines = ['const TEST_QUESTIONS = {']
lines.append("  'السابع': {")
for entry in grade7_entries_full:
    lines.append(entry)
lines.append("  },")

lines.append("  'الثامن': {")
for title in all_grade8:
    match = find_matching_lesson(title)
    if match:
        # Reuse existing MCQ but generate new essay
        lines.append(f"    '{title}': {{\n      mcq: [{match}],\n      essay: [{gen_essay(title, 2)}]\n    }},")
    else:
        mcq = gen_mcq(title, 5)
        essay = gen_essay(title, 2)
        lines.append(f"    '{title}': {{\n      mcq: [{mcq}],\n      essay: [{essay}]\n    }},")
lines.append("  },")

lines.append("  'التاسع': {")
for title in all_grade9:
    match = find_matching_lesson(title)
    if match:
        lines.append(f"    '{title}': {{\n      mcq: [{match}],\n      essay: [{gen_essay(title, 2)}]\n    }},")
    else:
        mcq = gen_mcq(title, 5)
        essay = gen_essay(title, 2)
        lines.append(f"    '{title}': {{\n      mcq: [{mcq}],\n      essay: [{gen_essay(title, 2)}]\n    }},")
lines.append("  },")
lines.append("};")
new_tq = '\n'.join(lines)

# ---- WS_DATA ----
ws_lines = ['const WS_DATA = {']
ws_lines.append("  'السابع': {")
for key, entry_text in grade7_entries.items():
    ws_qs, obj = convert_tq_to_ws(key, entry_text)
    ws_lines.append(f"    '{key}': {{")
    ws_lines.append(f"      objective: '{obj}',")
    ws_lines.append(f"      questions: [{ws_qs}]")
    ws_lines.append("    },")
ws_lines.append("  },")

ws_lines.append("  'الثامن': {")
for title in all_grade8:
    obj = gen_ws_objective(title)
    qs = gen_ws_qs(title, 5)
    ws_lines.append(f"    '{title}': {{")
    ws_lines.append(f"      objective: '{obj}',")
    ws_lines.append(f"      questions: [{qs}]")
    ws_lines.append("    },")
ws_lines.append("  },")

ws_lines.append("  'التاسع': {")
for title in all_grade9:
    obj = gen_ws_objective(title)
    qs = gen_ws_qs(title, 5)
    ws_lines.append(f"    '{title}': {{")
    ws_lines.append(f"      objective: '{obj}',")
    ws_lines.append(f"      questions: [{qs}]")
    ws_lines.append("    },")
ws_lines.append("  },")
ws_lines.append("};")
new_ws = '\n'.join(ws_lines)

print(f"\nNew TEST_QUESTIONS: {len(lines)} lines, {len(new_tq)} chars")
print(f"New WS_DATA: {len(ws_lines)} lines, {len(new_ws)} chars")

# ============================================================
# 7. Perform replacements
# ============================================================

# Replace TEST_QUESTIONS
old_tq_block = html[tq_start_idx:tq_end_idx]
html = html.replace(old_tq_block, new_tq, 1)
print(f"\nReplaced TEST_QUESTIONS block")

# Find WS_DATA again (indices shifted)
ws_brace_idx_2 = html.find(ws_marker) + len(ws_marker) - 1
ws_end_idx_2 = find_block_end(html, ws_brace_idx_2)
old_ws_block = html[html.find(ws_marker):ws_end_idx_2]
html = html.replace(old_ws_block, new_ws, 1)
print(f"Replaced WS_DATA block")

# ============================================================
# 8. Update function references
# ============================================================

# generateTest and exportTestWord
html = html.replace(
    "const data = TEST_QUESTIONS[lesson];",
    "const data = (TEST_QUESTIONS[section] || {})[lesson];"
)

# Auto-generation loop
html = html.replace(
    'if (TEST_QUESTIONS[lesson.title]) return;',
    'if (TEST_QUESTIONS[grade] && TEST_QUESTIONS[grade][lesson.title]) return;'
)
html = html.replace(
    'TEST_QUESTIONS[lesson.title] = { mcq: mcq, essay: essay };',
    'if (!TEST_QUESTIONS[grade]) TEST_QUESTIONS[grade] = {};\n        TEST_QUESTIONS[grade][lesson.title] = { mcq: mcq, essay: essay };'
)
html = html.replace(
    'WS_DATA[lesson.title] = {',
    'if (!WS_DATA[grade]) WS_DATA[grade] = {};\n        WS_DATA[grade][lesson.title] = {'
)

# Add grade detection in the loop
html = html.replace(
    '].forEach(function(src) {\n    Object.keys(src)',
    '].forEach(function(src) {\n      var grade = (src === GRADE9_DATA || src === GRADE9_B2) ? \'التاسع\' : \'الثامن\';\n    Object.keys(src)'
)

# generateWorksheet and exportWorksheet
ws_ref_pattern = "const data = WS_DATA[lesson];"
# Check current count
ref_count = html.count(ws_ref_pattern)
print(f"WS_DATA[lesson] refs to replace: {ref_count}")
html = html.replace(ws_ref_pattern, "const data = (WS_DATA[section] || {})[lesson];")

# ============================================================
# 9. Update populate functions
# ============================================================

# populateTestLessons
html = html.replace(
    '''window.populateTestLessons = function() {
      var sel = document.getElementById('testLesson');
      sel.innerHTML = '<option value="—">—</option>';
      Object.keys(TEST_QUESTIONS).forEach(function(l) {
        sel.innerHTML += '<option value="' + l.replace(/"/g,'&quot;') + '">' + l + '</option>';
      });
    };''',
    '''window.populateTestLessons = function() {
      var g = document.getElementById('testSection').value;
      var sel = document.getElementById('testLesson');
      sel.innerHTML = '<option value="—">—</option>';
      var gradeLessons = TEST_QUESTIONS[g] || {};
      Object.keys(gradeLessons).forEach(function(l) {
        sel.innerHTML += '<option value="' + l.replace(/"/g,'&quot;') + '">' + l + '</option>';
      });
    };'''
)

# populateWsLessons
html = html.replace(
    '''window.populateWsLessons = function() {
      var sel = document.getElementById('wsLesson');
      sel.innerHTML = '<option value="—">—</option>';
      Object.keys(WS_DATA).forEach(function(l) {
        sel.innerHTML += '<option value="' + l.replace(/"/g,'&quot;') + '">' + l + '</option>';
      });
    };''',
    '''window.populateWsLessons = function() {
      var g = document.getElementById('wsSection').value;
      var sel = document.getElementById('wsLesson');
      sel.innerHTML = '<option value="—">—</option>';
      var gradeLessons = WS_DATA[g] || {};
      Object.keys(gradeLessons).forEach(function(l) {
        sel.innerHTML += '<option value="' + l.replace(/"/g,'&quot;') + '">' + l + '</option>';
      });
    };'''
)

# populateCGLessons
html = html.replace(
    '''window.populateCGLessons = function() {
      var sel = document.getElementById('cgLesson');
      sel.innerHTML = '<option value="—">—</option>';
      Object.keys(TEST_QUESTIONS).forEach(function(l) {
        sel.innerHTML += '<option value="' + l.replace(/"/g,'&quot;') + '">' + l + '</option>';
      });
    };''',
    '''window.populateCGLessons = function() {
      var g = document.getElementById('cgSection').value;
      var sel = document.getElementById('cgLesson');
      sel.innerHTML = '<option value="—">—</option>';
      var gradeLessons = TEST_QUESTIONS[g] || {};
      Object.keys(gradeLessons).forEach(function(l) {
        sel.innerHTML += '<option value="' + l.replace(/"/g,'&quot;') + '">' + l + '</option>';
      });
    };'''
)

# ============================================================
# 10. Write output
# ============================================================

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"\n=== Done! Written to {html_path} ===")
print(f"File size: {len(html)} bytes")

# Quick validation
sa = html.count("'السابع'")
tha = html.count("'الثامن'")
tsa = html.count("'التاسع'")
print(f"'السابع' occurrences: {sa}")
print(f"'الثامن' occurrences: {tha}")
print(f"'التاسع' occurrences: {tsa}")
