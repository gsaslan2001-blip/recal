import zipfile
import xml.etree.ElementTree as ET
import os
import glob
import re

def get_docx_text(path):
    try:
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
    except:
        return ""

def clean_text(t):
    # Remove excessive symbols and cleanup
    t = re.sub(r'^\d+[\.\)]\s*', '', t.strip())
    t = re.sub(r'^[a-zA-Z][\.\)]\s*', '', t)
    return t.strip()

source_dir = r'C:\Users\FURKAN\Downloads\Chrome\aktif recal'
dest_base = r'C:\Users\FURKAN\Desktop\DUS\Histoloji'
docx_files = glob.glob(os.path.join(source_dir, '**', '*.docx'), recursive=True)

unit_mapping = {
    'hücre': 'Ünite 1 - Hücre', 'boyama': 'Ünite 1 - Hücre', 'organel': 'Ünite 1 - Hücre', 'iskelet': 'Ünite 1 - Hücre', 'ölüm': 'Ünite 1 - Hücre', 'yüzey': 'Ünite 1 - Hücre',
    'epitel': 'Ünite 2 - Dokular', 'bağ': 'Ünite 2 - Dokular', 'kemik': 'Ünite 2 - Dokular', 'kıkırdak': 'Ünite 2 - Dokular',
    'kas': 'Ünite 3 - Kas ve Sinir', 'sinir': 'Ünite 3 - Kas ve Sinir',
    'embriyoloji': 'Ünite 4 - Genel Embriyoloji', 'faringeal': 'Ünite 4 - Genel Embriyoloji', 'plasenta': 'Ünite 4 - Genel Embriyoloji',
    'sindirim': 'Ünite 5 - Sindirim',
    'solunum': 'Ünite 6 - Solunum',
    'deri': 'Ünite 7 - Deri',
    'merkezi sinir': 'Ünite 8 - Merkezi Sinir Sistemi',
    'endokrin': 'Ünite 9 - Endokrin',
    'immün': 'Ünite 10 - İmmün Organlar',
    'dolaşım': 'Ünite 11 - Dolaşım'
}

all_cards = {}

for f in docx_files:
    text = get_docx_text(f)
    if not text: continue
    
    file_lower = (os.path.basename(f) + " " + text[:500]).lower()
    unit_name = "Ünite 1 - Hücre" 
    for tag, folder in unit_mapping.items():
        if tag in file_lower:
            unit_name = folder
            break
            
    if unit_name not in all_cards: all_cards[unit_name] = []
    
    parts = re.split(r'(\?)', text)
    for i in range(0, len(parts)-1, 2):
        q_raw = parts[i].split('\n')[-1].strip()
        if len(q_raw) < 10 or re.search(r'[A-E]\)', q_raw): continue
        
        q = clean_text(q_raw + "?")
        rest = parts[i+2] if i+2 < len(parts) else ""
        if not rest: continue
        
        ans_parts = [p.strip() for p in rest.split('\n') if p.strip()]
        if not ans_parts: continue
        
        ans_raw = ans_parts[0]
        ans = clean_text(ans_raw.split('.')[0] + ".") if '.' in ans_raw else ans_raw
        
        detail = ""
        if '.' in ans_raw:
            detail = clean_text(".".join(ans_raw.split('.')[1:]))
            
        card = f"{q};{ans} --- {detail};{unit_name}"
        all_cards[unit_name].append(card)

# Save
for unit, cards in all_cards.items():
    dest_folder = os.path.join(dest_base, unit)
    os.makedirs(dest_folder, exist_ok=True)
    clean_cards = [c for c in cards if c.count(';') >= 1 and len(c.split(';')[0]) > 10]
    if clean_cards:
        with open(os.path.join(dest_folder, 'Aktif_Recall_Sorulari.txt'), 'w', encoding='utf-8') as out:
            out.write("\n".join(clean_cards))
        print(f"Saved {len(clean_cards)} cards to {unit}")
