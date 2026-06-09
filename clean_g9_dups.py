import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'r', encoding='utf-8') as f:
    html = f.read()

g9 = 'التاسع'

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

def skip_balanced(html, start, open_brace='{', close_brace='}'):
    """Skip over balanced braces from start, return position after closing brace."""
    count = 1
    pos = start
    while pos < len(html) and count > 0:
        if html[pos] == open_brace:
            count += 1
        elif html[pos] == close_brace:
            count -= 1
        pos += 1
    return pos

for data_name in ["TEST_QUESTIONS", "WS_DATA"]:
    print(f"\n=== Cleaning {data_name}['{g9}'] ===")
    
    # Find the grade 9 section
    dstart = html.find(data_name + " = {")
    g9_key = "'" + g9 + "': {"
    g9_start = html.find(g9_key, dstart)
    if g9_start < 0:
        print(f"  Grade 9 key not found, skipping")
        continue
    
    # Scan entries at depth 1 within the grade 9 object
    content_start = g9_start + len(g9_key)
    # Skip whitespace
    pos = content_start
    while pos < len(html) and html[pos] in ' \n\r\t':
        pos += 1
    
    # Now scan entries until we exit the grade 9 object (brace_depth goes to 0)
    # Actually we need to track overall brace depth starting from the grade 9 opening brace
    # The grade 9 object opening brace is at the position after ': {'
    # Let's track depth relative to that
    
    brace_depth = 1  # We're inside the grade 9 object
    scan_pos = pos
    entries = []  # List of (key, start_pos, end_pos)
    
    while scan_pos < len(html) and brace_depth > 0:
        c = html[scan_pos]
        if c == "'":
            # Found a key at depth 1
            end_quote = html.index("'", scan_pos + 1)
            k = html[scan_pos+1:end_quote]
            # Find value start
            colon = html.index(":", end_quote)
            val_start = html.index("{", colon)
            
            # Find the end of this value
            val_end = skip_balanced(html, val_start + 1)
            
            # Include trailing comma and newlines
            entry_end = val_end
            while entry_end < len(html) and html[entry_end] in ',\n\r ':
                entry_end += 1
            
            entries.append((k, scan_pos, entry_end))
            
            if k == g9:
                # This is a nested key named like the grade? Actually ignore
                pass
            
            scan_pos = entry_end
        elif c == '}':
            brace_depth -= 1
            scan_pos += 1
        else:
            scan_pos += 1
    
    # Find entries to remove
    to_remove = [(start_pos, end_pos, key) for (key, start_pos, end_pos) in entries if key != g9 and key not in authorized]
    print(f"  Total entries: {len(entries)}, To remove: {len(to_remove)}")
    for start_pos, end_pos, key in to_remove:
        print(f"    '{key[:60]}'")
    
    # Remove in reverse order
    to_remove.sort(key=lambda x: x[0], reverse=True)
    for start_pos, end_pos, key in to_remove:
        html = html[:start_pos] + html[end_pos:]
    
    print(f"  Removed {len(to_remove)} entries")

with open(r'C:\Users\JAAFAR\AppData\Local\Temp\opencode\islamic-teacherV6.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("\nDone! File saved.")
