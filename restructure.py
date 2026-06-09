import re, sys, json
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

# ============================================================
# 1. Extract old TEST_QUESTIONS (grade 7) from the file
# ============================================================
tq_start = html.find("const TEST_QUESTIONS = {")
tq_end = html.find("function _an(n)", tq_start)
old_tq = html[tq_start:tq_end]

# Find all grade 7 lesson entries with their mcq and essay
grade7_entries = re.findall(
    r"'([^']+?)':\s*\{\s*(?://[^\n]*\n\s*)?mcq:\s*\[(.*?)\]\s*,\s*(?://[^\n]*\n\s*)?essay:\s*\[(.*?)\]\s*\}",
    old_tq, re.DOTALL
)

print(f"Found {len(grade7_entries)} grade 7 lessons")

# ============================================================
# 2. Define grade-specific lesson lists based on actual data
# ============================================================

# Lesson names for each grade (from the existing data structures)
grade7_lessons = [e[0] for e in grade7_entries]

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

# Map old lessons for reuse (grade 7 specific ones match some grade 8/9 lessons)
old_lesson_map = {}
for name, mcq, essay in grade7_entries:
    # Find base name (remove الحصة X: prefix for matching)
    base = name.split(' - ')[-1] if 'الحصة' in name else name
    old_lesson_map[name] = (mcq, essay)

# Template questions for auto-generated lessons
def make_auto_mcq(title, count=5):
    mcqs = []
    topics = title.replace('ج1', '').replace('ج2', '').replace('ج3', '').strip()
    for i in range(count):
        mcqs.append(f"{{ q: 'سؤال حول {topics}: اختر الإجابة الصحيحة؟', options: ['الإجابة الأولى', 'الإجابة الثانية', 'الإجابة الثالثة'], answer: {i % 3} }}")
    return ',\n          '.join(mcqs)

def make_auto_essay(title, count=2):
    topics = title.replace('ج1', '').replace('ج2', '').replace('ج3', '').strip()
    essays = []
    for i in range(count):
        essays.append(f"'اشرح الموضوع الرئيس في درس: {topics} مع ذكر الأمثلة المناسبة.'")
    return ',\n          '.join(essays)

# Build new TEST_QUESTIONS object
lines = []
lines.append('''    const TEST_QUESTIONS = {''')

# GRADE 7
lines.append("      'السابع': {")
for name, mcq_str, essay_str in grade7_entries:
    # Use existing data
    lines.append(f"        '{name}': {{")
    lines.append(f"          mcq: [{mcq_str}],")
    lines.append(f"          essay: [{essay_str}]")
    lines.append("        },")
lines.append("      },")

# GRADE 8
lines.append("      'الثامن': {")
for name in all_grade8:
    # Try to match with old lessons
    found = False
    for oname, (mcq, essay) in old_lesson_map.items():
        if oname in name or name in oname:
            lines.append(f"        '{name}': {{")
            lines.append(f"          mcq: [{mcq}],")
            lines.append(f"          essay: [{essay}]")
            lines.append("        },")
            found = True
            break
    if not found:
        lines.append(f"        '{name}': {{")
        lines.append(f"          mcq: [{make_auto_mcq(name, 5)}],")
        lines.append(f"          essay: [{make_auto_essay(name, 2)}]")
        lines.append("        },")
lines.append("      },")

# GRADE 9
lines.append("      'التاسع': {")
for name in all_grade9:
    found = False
    for oname, (mcq, essay) in old_lesson_map.items():
        if oname in name or name in oname:
            lines.append(f"        '{name}': {{")
            lines.append(f"          mcq: [{mcq}],")
            lines.append(f"          essay: [{essay}]")
            lines.append("        },")
            found = True
            break
    if not found:
        lines.append(f"        '{name}': {{")
        lines.append(f"          mcq: [{make_auto_mcq(name, 5)}],")
        lines.append(f"          essay: [{make_auto_essay(name, 2)}]")
        lines.append("        },")
lines.append("      },")

lines.append("    };")
new_tq = '\n'.join(lines)

# Write output for inspection
with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\new_tq_output.txt', 'w', encoding='utf-8') as f:
    f.write(new_tq)

print(f"\nGenerated TEST_QUESTIONS: {len(all_grade8)} grade 8 + {len(all_grade9)} grade 9 lessons")
print("Output written to new_tq_output.txt")
