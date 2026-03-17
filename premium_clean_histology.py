import os
import re

dest_base = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"

def premium_clean(line):
    if not line.strip(): return None
    parts = line.split(';')
    if len(parts) < 2: return None
    
    front = parts[0].strip()
    # Remove leading numbering like "SORU 1:" or "1."
    front = re.sub(r'^(SORU\s*\d+:?|S\d+|[0-9]+[\.\)])\s*', '', front, flags=re.IGNORECASE)
    front = front.replace(';', ',').strip()
    
    back_raw = parts[1].strip()
    # Remove leading junk like ", " or ". "
    back_raw = re.sub(r'^[\s\.,\-]+', '', back_raw)
    back_raw = back_raw.replace(';', ',')
    
    # Ensure --- is correctly placed
    if ' --- ' not in back_raw and ('.' in back_raw or ',' in back_raw):
        # If there's a dot, split by first dot to create detail
        dot_idx = back_raw.find('.')
        if dot_idx != -1 and dot_idx < len(back_raw) - 1:
            ans = back_raw[:dot_idx+1].strip()
            detail = back_raw[dot_idx+1:].strip()
            back_raw = f"{ans} --- {detail}"

    title = parts[2].strip() if len(parts) > 2 else "Histoloji - Genel"
    title = title.replace(';', ',')
    
    if len(front) < 10 or len(back_raw) < 2: return None
    
    return f"{front};{back_raw};{title}"

units = ["Ünite 2 - Dokular", "Ünite 3 - Kas ve Sinir", "Ünite 4 - Genel Embriyoloji", "Ünite 5 - Sindirim", "Ünite 6 - Solunum", "Ünite 7 - Deri", "Ünite 9 - Endokrin"]

for unit in units:
    path = os.path.join(dest_base, unit, "Aktif_Recall_Sorulari.txt")
    if not os.path.exists(path): continue
    
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    cleaned_lines = []
    for l in lines:
        c = premium_clean(l)
        if c: cleaned_lines.append(c)
        
    with open(path, 'w', encoding='utf-8') as f:
        f.write("\n".join(cleaned_lines))
    print(f"Cleaned {unit}: {len(cleaned_lines)} cards.")
