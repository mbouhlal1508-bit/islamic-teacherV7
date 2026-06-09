import sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

changes = [
    ('سورة مريم (1-11) - تلاوة وتجويد', 'سورة مريم (1-11) - المد - تلاوة وتجويد'),
    ('سورة مريم (12-26) - تلاوة وتجويد', 'سورة مريم (12-26) - المد - تلاوة وتجويد'),
    ('سورة مريم (27-39) - تلاوة وتجويد', 'سورة مريم (27-39) - المد - تلاوة وتجويد'),
    ('سورة مريم (40-50) - تلاوة وتجويد', 'سورة مريم (40-50) - المد - تلاوة وتجويد'),
]

for old, new in changes:
    c = html.count(old)
    if c > 0:
        html = html.replace(old, new)
        print(f'OK: {old} -> {new} ({c}x)')
    else:
        print(f'NOT FOUND: {old}')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f'\nDone. File size: {len(html)} bytes')
