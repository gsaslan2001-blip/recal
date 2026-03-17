import re
import os
import zipfile
import xml.etree.ElementTree as ET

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

def clean(t):
    t = re.sub(r'^(SORU\s*\d+|S\d+|[0-9]+[\.\)])\s*', '', t.strip(), flags=re.IGNORECASE)
    t = re.sub(r'^[a-zA-Z][\.\)]\s*', '', t)
    t = re.sub(r'\[.*?\]', '', t)
    return t.strip().replace(';', ',')

def create_v7_cards(raw_text, title_prefix):
    cards = []
    sections = re.split(r'(SORU\s*\d+:|SORU\s*\d+\s+)', raw_text, flags=re.IGNORECASE)
    
    for i in range(1, len(sections), 2):
        block = sections[i] + (sections[i+1] if i+1 < len(sections) else "")
        q_match = re.search(r'(?:SORU\s*\d+:?\s*)(.*?)(?=\s*(?:A\)|Doğru Cevap:|\?))', block, re.DOTALL | re.IGNORECASE)
        ans_match = re.search(r'(?:Doğru Cevap:\s*)(.*?)(?=\s*(?:Dosya Analizi:|SORU|$))', block, re.DOTALL | re.IGNORECASE)
        detail_match = re.search(r'(?:Dosya Analizi:\s*)(.*?)(?=\s*(?:SORU|$))', block, re.DOTALL | re.IGNORECASE)
        
        if q_match and ans_match:
            q = clean(q_match.group(1))
            ans_raw = ans_match.group(1)
            ans = clean(re.sub(r'^[A-E]\s*\(?', '', ans_raw).replace(')', '').strip())
            detail = clean(detail_match.group(1)) if detail_match else ""
            back = f"{ans} --- {detail}" if detail else ans
            cards.append(f"{q};{back};{title_prefix}")
            
    if len(cards) < 5:
        blocks = re.split(r'(\?)', raw_text)
        for i in range(0, len(blocks)-1, 2):
            q_line = blocks[i].split('\n')[-1].strip()
            if len(q_line) < 15: continue
            q = clean(q_line + "?")
            rest = blocks[i+2] if i+2 < len(blocks) else ""
            if not rest: continue
            ans_candidates = [l.strip() for l in rest.split('\n') if l.strip()]
            if not ans_candidates: continue
            ans_line = ans_candidates[0]
            if "Doğru Cevap" in ans_line:
                ans_line = ans_line.split(":")[-1]
            ans = clean(re.sub(r'^[A-E][\.\)]\s*', '', ans_line))
            if not ans or len(ans) < 2: continue
            cards.append(f"{q};{ans};{title_prefix}")
    return cards

source_map = {
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\2.Epitel Bağ Kemik Kıkırdak Kas ve Sinir Doku\DOKULAR.docx": "Ünite 2 - Dokular",
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\2.Epitel Bağ Kemik Kıkırdak Kas ve Sinir Doku\Kas Doku.docx": "Ünite 3 - Kas ve Sinir",
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\2.Epitel Bağ Kemik Kıkırdak Kas ve Sinir Doku\Sinir Doku.docx": "Ünite 3 - Kas ve Sinir",
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\Genel Embriyoloji\Faringeal Arklar.docx": "Ünite 4 - Genel Embriyoloji",
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\Genel Embriyoloji\Organogenez ve Plasenta.docx": "Ünite 4 - Genel Embriyoloji",
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\Sindirim\Sindirim Sistemi.docx": "Ünite 5 - Sindirim",
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\solunum\Solunum.docx": "Ünite 6 - Solunum",
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\endokrin\endokrin.docx": "Ünite 9 - Endokrin",
    r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\DERİ\Deri Histolojisi.docx": "Ünite 7 - Deri"
}

dest_base = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"
grouped_cards = {}

for src, unit in source_map.items():
    if not os.path.exists(src): continue
    text = get_docx_text(src)
    if not text: continue
    title = f"Histoloji - {unit.split(' - ')[1]} - {os.path.basename(src).replace('.docx', '')}"
    cards = create_v7_cards(text, title)
    if unit not in grouped_cards: grouped_cards[unit] = []
    grouped_cards[unit].extend(cards)

for unit, cards in grouped_cards.items():
    dest_folder = os.path.join(dest_base, unit)
    os.makedirs(dest_folder, exist_ok=True)
    with open(os.path.join(dest_folder, "Aktif_Recall_Sorulari.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(cards))
    print(f"Finished {unit}: {len(cards)} cards.")
