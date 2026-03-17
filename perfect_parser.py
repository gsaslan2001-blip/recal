import re
import os

input_path = r"C:\Users\FURKAN\Desktop\DUS\Histoloji\Ünite 2 - Dokular\raw_dokular.txt"
with open(input_path, "r", encoding="utf-8") as f:
    text = f.read()

# Normalize spacing around " ? ;" " ?;"
text = re.sub(r'\s*\?\s*;', '?;', text)

parts = text.split("?;")
cards = []

q = parts[0].strip() + "?"

for i in range(1, len(parts)):
    chunk = parts[i].strip()
    if not chunk:
        break
        
    next_q = ""
    ans_title = ""
    
    if i < len(parts) - 1:
        if '\n' in chunk:
            lines = chunk.split('\n')
            next_q = lines[-1].strip() + "?"
            ans_title = "\n".join(lines[:-1]).strip()
        else:
            if ';' in chunk:
                last_semi = chunk.rindex(';')
                before_semi = chunk[:last_semi]
                after_semi = chunk[last_semi+1:]
                
                match = re.search(r'(Histoloji - [A-Za-zçöşığüÇÖŞİĞÜ \-]+)\s([A-ZÇÖŞİĞÜ][\s\S]+)', after_semi)
                if match:
                    title = match.group(1).strip()
                    next_q = match.group(2).strip() + "?"
                    ans_title = before_semi + ";" + title
                else:
                    match = re.search(r'(.*?)\s+([A-ZÇÖŞİĞÜ][a-zçöşığü][\s\S]+)', after_semi)
                    if match:
                        ans_title = before_semi + ";" + match.group(1).strip()
                        next_q = match.group(2).strip() + "?"
                    else:
                        ans_title = chunk
                        next_q = "MISSING?"
            else:
                ans_title = chunk
                next_q = "MISSING?"
    else:
        ans_title = chunk
        
    a_parts = [p.strip() for p in ans_title.split(';')]
    ans = ""
    detail = ""
    title = ""
    
    if len(a_parts) == 1:
        ans = a_parts[0]
    elif len(a_parts) == 2:
        p1, p2 = a_parts[0], a_parts[1]
        
        is_title = False
        if "Dokusu" in p2 or "HİSTOLOJİSİ" in p2 or "Hematopoez" in p2 or p2.startswith("Histoloji - "):
            is_title = True
            
        if is_title:
            title = p2
            if '---' in p1:
                ans, detail = p1.split('---', 1)
            else:
                # To prevent splitting acronyms or numbers like "1.", let's be careful.
                # If there is a period followed by space, split.
                if '. ' in p1:
                    ans, detail = p1.split('. ', 1)
                    ans += '.'
                elif '.' in p1 and len(p1.split('.',1)[1]) > 5:
                    ans, detail = p1.split('.', 1)
                    ans += '.'
                else:
                    ans = p1
        else:
            ans = p1
            detail = p2
    elif len(a_parts) >= 3:
        ans = a_parts[0]
        detail = a_parts[1]
        title = a_parts[2]
        
    ans = ans.strip()
    detail = detail.strip().strip('.')
    title = title.strip()
    
    if not title:
        title = "Histoloji - Dokular (Genel)"
    else:
        if not title.startswith("Histoloji"):
            title = "Histoloji - Dokular - " + title
            
    if detail:
        if '---' in detail:
            # avoid double ---
            detail = detail.replace('---', '').strip()
        back = f"{ans} --- {detail}"
    else:
        back = ans
        
    # Final cleanup on Q to prevent leading numbers if they existed
    q = re.sub(r'^\d+[\.\):]\s*', '', q)
    cards.append(f"{q};{back};{title}")
    q = next_q

output_path = r"C:\Users\FURKAN\Desktop\DUS\Histoloji\Ünite 2 - Dokular\Aktif_Recall_Sorulari.txt"
with open(output_path, "w", encoding="utf-8") as f:
    f.write("\n".join(cards))

print(f"Successfully processed {len(cards)} pure cards perfectly.")
