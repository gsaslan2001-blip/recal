import os
import shutil
import zipfile
import xml.etree.ElementTree as ET
import re

base_dir = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"

# ==========================================
# 1. DOKULAR SPLIT
# ==========================================
dokular_file = os.path.join(base_dir, "Ünite 2 - Dokular", "Aktif_Recall_Sorulari.txt")
if os.path.exists(dokular_file):
    with open(dokular_file, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    categories = {
        "Epitel Dokusu": [], "Bağ Dokusu": [], "Yağ Dokusu": [],
        "Kıkırdak Dokusu": [], "Kemik Dokusu": [], "Kan Dokusu": []
    }

    current_category = "Epitel Dokusu"
    for line in lines:
        if not line.strip(): continue
        parts = line.split(";")
        title = parts[-1].lower() if len(parts) >= 3 else ""
        q = parts[0].lower()
        
        cat = None
        if "epitel" in title: cat = "Epitel Dokusu"
        elif "bağ" in title: cat = "Bağ Dokusu"
        elif "yağ" in title: cat = "Yağ Dokusu"
        elif "kıkırdak" in title: cat = "Kıkırdak Dokusu"
        elif "kemik" in title: cat = "Kemik Dokusu"
        elif "kan" in title or "hematopoez" in title: cat = "Kan Dokusu"
        
        if not cat:
            if "epitel" in q: cat = "Epitel Dokusu"
            elif "bağ" in q: cat = "Bağ Dokusu"
            elif "yağ" in q: cat = "Yağ Dokusu"
            elif "kıkırdak" in q: cat = "Kıkırdak Dokusu"
            elif "kemik" in q: cat = "Kemik Dokusu"
            elif "kan" in q or "hematopoez" in q: cat = "Kan Dokusu"
            
            if not cat: cat = current_category
        
        current_category = cat
        categories[cat].append(line)

    old_dir = os.path.join(base_dir, "Ünite 2 - Dokular")
    if os.path.exists(old_dir):
        shutil.rmtree(old_dir)

    mapping = {
        "Epitel Dokusu": "Ünite 2.a - Epitel Dokusu",
        "Bağ Dokusu": "Ünite 2.b - Bağ Dokusu",
        "Yağ Dokusu": "Ünite 2.c - Yağ Dokusu",
        "Kıkırdak Dokusu": "Ünite 2.d - Kıkırdak Dokusu",
        "Kemik Dokusu": "Ünite 2.e - Kemik Dokusu",
        "Kan Dokusu": "Ünite 2.f - Kan Dokusu"
    }

    for cat, cards in categories.items():
        if not cards: continue
        folder = os.path.join(base_dir, mapping[cat])
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "Aktif_Recall_Sorulari.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(cards))
        print(f"[{mapping[cat]}] : {len(cards)} cards")

# ==========================================
# 2. KAS VE SİNİR DOKU PARSE
# ==========================================
def get_docx_text(path):
    with zipfile.ZipFile(path) as z:
        xml_content = z.read('word/document.xml')
    tree = ET.fromstring(xml_content)
    namespace = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    paragraphs = []
    for p in tree.findall('.//w:p', namespace):
        texts = [node.text for node in p.findall('.//w:t', namespace) if node.text]
        if texts:
            paragraphs.append("".join(texts))
    return "\n".join(paragraphs)

def parse_text(text, default_title):
    # This matches the perfect_parser logic
    text = re.sub(r'\s*\?\s*;', '?;', text)
    parts = text.split("?;")
    cards = []
    if not parts or len(parts) < 2:
        # fallback simple parser if '?;' is missing in Kas ve Sinir
        for line in text.split('\n'):
            if not line.strip() or ';' not in line: continue
            q_parts = line.split(';')
            q = re.sub(r'^\d+[\.\):]\s*', '', q_parts[0].strip())
            rest = ";".join(q_parts[1:])
            back = rest
            if '---' in rest:
                pass # keep as is
            title = default_title
            out = f"{q};{back};{title}"
            # cleanup
            out = out.replace(';;', ';')
            cards.append(out)
        return cards

    q = parts[0].strip() + "?"
    for i in range(1, len(parts)):
        chunk = parts[i].strip()
        if not chunk: break
        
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
            is_title = ("Dokusu" in p2 or "HİSTOLOJİSİ" in p2 or p2.startswith("Histoloji - "))
            if is_title:
                title = p2
                if '---' in p1: ans, detail = p1.split('---', 1)
                elif '. ' in p1: ans, detail = p1.split('. ', 1); ans += '.'
                else: ans = p1
            else:
                ans = p1; detail = p2
        elif len(a_parts) >= 3:
            ans = a_parts[0]; detail = a_parts[1]; title = "\n".join(a_parts[2:])
            
        ans = ans.strip()
        detail = detail.strip().strip('.')
        title = title.strip()
        
        if not title: title = default_title
        elif not title.startswith("Histoloji"): title = default_title + " - " + title
            
        if detail:
            detail = detail.replace('---', '').strip()
            back = f"{ans} --- {detail}"
        else:
            back = ans
            
        q = re.sub(r'^\d+[\.\):]\s*', '', q)
        cards.append(f"{q};{back};{title}")
        q = next_q
    return cards

old_kas_sinir = os.path.join(base_dir, "Ünite 3 - Kas ve Sinir")

kas_path = r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\2.Epitel Bağ Kemik Kıkırdak Kas ve Sinir Doku\Kas Doku.docx"
kas_text = get_docx_text(kas_path) if os.path.exists(kas_path) else ""
kas_cards = parse_text(kas_text, "Histoloji - Kas Dokusu")

if kas_cards:
    kas_folder = os.path.join(base_dir, "Ünite 3.a - Kas Dokusu")
    os.makedirs(kas_folder, exist_ok=True)
    with open(os.path.join(kas_folder, "Aktif_Recall_Sorulari.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(kas_cards))
    print(f"[Ünite 3.a - Kas Dokusu] : {len(kas_cards)} cards")

sinir_path = r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\2.Epitel Bağ Kemik Kıkırdak Kas ve Sinir Doku\Sinir Doku.docx"
sinir_text = get_docx_text(sinir_path) if os.path.exists(sinir_path) else ""
sinir_cards = parse_text(sinir_text, "Histoloji - Sinir Dokusu")

if sinir_cards:
    sinir_folder = os.path.join(base_dir, "Ünite 3.b - Sinir Dokusu")
    os.makedirs(sinir_folder, exist_ok=True)
    with open(os.path.join(sinir_folder, "Aktif_Recall_Sorulari.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(sinir_cards))
    print(f"[Ünite 3.b - Sinir Dokusu] : {len(sinir_cards)} cards")

if os.path.exists(old_kas_sinir) and (kas_cards or sinir_cards):
    shutil.rmtree(old_kas_sinir)
