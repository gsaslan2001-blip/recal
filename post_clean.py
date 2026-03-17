import os
import re

dest_base = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"

units = ["Ünite 2 - Dokular", "Ünite 3 - Kas ve Sinir", "Ünite 4 - Genel Embriyoloji", "Ünite 5 - Sindirim", "Ünite 6 - Solunum", "Ünite 7 - Deri", "Ünite 9 - Endokrin"]

for unit in units:
    path = os.path.join(dest_base, unit, "Aktif_Recall_Sorulari.txt")
    if not os.path.exists(path): continue
    
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    cleaned_lines = []
    for l in lines:
        if not l.strip(): continue
        parts = l.strip().split(';')
        if len(parts) < 2: continue
        
        front = parts[0].strip()
        back = parts[1].strip()
        title = parts[2].strip() if len(parts)>2 else ""
        
        # fix the ')' at the end of the answer
        if ') Derece Analizi:' in back:
            back = back.replace(') Derece Analizi:', ' --- Derece Analizi:')
        
        # general closing parens at the end of ans before ---
        if ' --- ' in back:
            a, d = back.split(' --- ', 1)
            if a.endswith(')'):
                a = a[:-1].strip()
                back = f"{a} --- {d}"
        else:
            if back.endswith(')'):
                back = back[:-1].strip()
                
        cleaned_lines.append(f"{front};{back};{title}")

    with open(path, 'w', encoding='utf-8') as f:
        f.write("\n".join(cleaned_lines))
        
    print(f"Post-cleaned {unit}: {len(cleaned_lines)} cards")
