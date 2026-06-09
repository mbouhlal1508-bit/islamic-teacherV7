import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    content = f.read()

start = content.find('const TEST_QUESTIONS = {')
end = content.find('function _an(n)', start)
block = content[start:end]

# Find lessons by looking for patterns like:  '...': {\n        mcq: [
lesson_keys = []
mcq_blocks = []

# Split by lesson entries - look for the pattern
# 'LESSON NAME': {\n        mcq: [
pattern = r"'([^']+?)':\s*\{[^}]*?mcq:\s*\["
matches = list(re.finditer(pattern, block, re.DOTALL))

lessons_found = []
for m in matches:
    name = m.group(1)
    pos = m.end()
    # Find the matching closing bracket for mcq array
    depth = 1
    mcq_start = pos
    while depth > 0 and pos < len(block):
        if block[pos] == '[':
            depth += 1
        elif block[pos] == ']':
            depth -= 1
        pos += 1
    mcq_content = block[mcq_start:pos-1]
    
    # Extract q and options
    qs = re.findall(r"\{ q: '([^']*)', options: \[([^\]]+)\], answer: \d+ \}", mcq_content)
    
    lessons_found.append((name, qs))

# Also find by looking for any 'الحصة pattern and extracting the section
# Let me try a simpler approach: directly find each lesson block

# Find each lesson by scanning for the key
idx = block.find('const TEST_QUESTIONS = {')
pos = idx + len('const TEST_QUESTIONS = {')
lessons_found2 = []

while True:
    # Find next 'الحصة or 'سورة or any key
    key_match = re.search(r"\n\s+'([^']+?)':\s*\{", block[pos:])
    if not key_match:
        break
    
    lesson_name = key_match.group(1)
    section_start = pos + key_match.end()
    
    # Find mcq: [ 
    mcq_match = re.search(r'mcq:\s*\[', block[section_start:])
    if not mcq_match:
        break
    
    mcq_start = section_start + mcq_match.end()
    
    # Find closing ] of mcq array
    depth = 1
    p = mcq_start
    while depth > 0 and p < len(block):
        if block[p] == '[':
            depth += 1
        elif block[p] == ']':
            depth -= 1
        p += 1
    
    mcq_text = block[mcq_start:p-1]
    
    # Parse individual mcq entries: { q: '...', options: [...], answer: N }
    qs = re.findall(r"\{ q: '([^']*)', options: \[([^\]]+)\], answer: \d+ \}", mcq_text)
    
    lessons_found2.append((lesson_name, qs))
    pos = p  # continue after mcq

print(f"Found {len(lessons_found2)} lessons")

# Generate WS_DATA
objectives_map = [
    'يختبر الطالب فهمه للمفردات القرآنية وأحكام التجويد في سورة لقمان',
    'يقيس الطالب استيعابه لوصايا لقمان الحكيمة وأحكام التجويد',
    'يقيم الطالب فهمه للنعم الظاهرة والباطنة وأحكام الإظهار الشفوي',
    'يختبر الطالب فهمه لسعة علم الله وأمثلة الإدغام والإخفاء الشفوي',
    'يقيس الطالب معرفته بمفاتح الغيب والآيات الكونية في سورة لقمان',
    'يختبر الطالب فهمه لقصة استماع الجن للقرآن واستجابتهم',
    'يقيس الطالب استيعابه لانقسام الجن وأثر الاستقامة',
    'يختبر الطالب فهمه لعلم الغيب وحفظ الله للوحي',
    'يقيس الطالب فهمه لوجوب الأدب مع النبي في القول والفعل',
    'يختبر الطالب فهمه لآداب مناداة النبي',
    'يقيس الطالب معرفته بحديث صلاة الجماعة وروايته',
    'يختبر الطالب فهمه لأهمية صلاة الجماعة وفوائدها',
    'يقيس الطالب معرفته بحديث صلة الرحم وروايته',
    'يختبر الطالب فهمه لمفهوم صلة الرحم وتصنيف الأقارب',
    'يقيس الطالب استيعابه لفوائد صلة الرحم وعواقب قطعها',
    'يختبر الطالب فهمه لمفهوم التوحيد وأهميته',
    'يقيس الطالب معرفته بأقسام التوحيد الثلاثة',
    'يختبر الطالب فهمه للأدلة على توحيد الله تعالى',
    'يقيس الطالب معرفته بمفهوم الغسل وموجباته',
    'يختبر الطالب فهمه لأركان الغسل وصفته',
    'يقيس الطالب معرفته بأسباب غزوة الأحزاب وحفر الخندق',
    'يختبر الطالب فهمه لتحديات غزوة الأحزاب ونصر الله',
    'يقيس الطالب فهمه لمفهوم التواضع والتكبر وفضائل التواضع',
    'يختبر الطالب فهمه لأنواع التواضع ونماذجه من السيرة'
]

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\ws_data_output.txt', 'w', encoding='utf-8') as out:
    out.write('''    const WS_DATA = {\n''')
    
    for i, (name, qs) in enumerate(lessons_found2):
        obj = objectives_map[i] if i < len(objectives_map) else 'يختبر الطالب فهمه لمفردات الدرس'
        
        out.write(f"      '{name}': {{\n")
        out.write(f"        objective: '{obj}',\n")
        out.write(f"        questions: [\n")
        
        for qi, (q_text, opts_str) in enumerate(qs[:5]):
            opts = re.findall(r"'([^']*?)'", opts_str)
            opts_joined = ', '.join([f"'{o}'" for o in opts])
            comma = ',' if qi < 4 else ''
            out.write(f"          {{ type: 'mcq', text: '{q_text}', options: [{opts_joined}] }}{comma}\n")
        
        out.write(f"        ]\n")
        comma = ',' if i < len(lessons_found2) - 1 else ''
        out.write(f"      }}{comma}\n")
    
    out.write('''    };\n''')

print("Done! Output written to ws_data_output.txt")
