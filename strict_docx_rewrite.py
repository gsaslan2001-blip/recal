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

def strict_create_cards(raw_text, title_prefix):
    cards = []
    
    # Text often has:
    # SORU X: Question text... ?
    # A) ... B) ...
    # Doğru Cevap: C (Answer Text)
    # Dosya Analizi: Detail text...
    
    # Split the document by "SORU" to get blocks
    blocks = re.split(r'(?i)(?=SORU\s*\d+:?)', raw_text)
    
    for block in blocks:
        block = block.strip()
        if not block: continue
        
        # 1. FIND QUESTION
        # Usually from "SORU X:" up to the first "?"
        q_match = re.search(r'(?i)SORU\s*\d+:?\s*(.*?)\?', block, re.DOTALL)
        if not q_match:
            # Maybe it doesn't have a question mark? Try up to A)
            q_match = re.search(r'(?i)SORU\s*\d+:?\s*(.*?)(?=\s*A\))', block, re.DOTALL)
            
        if not q_match: continue
        
        q = q_match.group(1).strip() + "?"
        # Clean question of newlines and semicolons
        q = re.sub(r'\s+', ' ', q).replace(';', ',')
        
        # 2. FIND ANSWER AND DETAIL
        ans = ""
        detail = ""
        
        # Look for "Doğru Cevap:"
        ans_match = re.search(r'(?i)Doğru Cevap:\s*([A-E]\s*\(?.*?\)?)(?=\s*Dosya Analizi:|\s*Açıklama:|$)', block, re.DOTALL)
        
        if ans_match:
            ans_raw = ans_match.group(1).strip()
            # Clean ans_raw, e.g., "C (Örgümsü / Woven kemik)" -> "Örgümsü / Woven kemik"
            ans_clean = re.sub(r'^[A-E]\s*\(\s*', '', ans_raw)
            ans_clean = re.sub(r'\)\s*$', '', ans_clean)
            if ans_clean == ans_raw: # No parens
                ans_clean = re.sub(r'^[A-E]\s*', '', ans_raw)
                
            ans = re.sub(r'\s+', ' ', ans_clean).replace(';', ',').strip()
            
            # Look for Detail
            det_match = re.search(r'(?i)(?:Dosya Analizi:|Açıklama:)\s*(.*?)$', block, re.DOTALL)
            if det_match:
                det_raw = det_match.group(1).strip()
                detail = re.sub(r'\s+', ' ', det_raw).replace(';', ',')
        else:
            # No "Doğru Cevap", just fallback text? Try to find first sentence after question mark, ignoring options
            remainder = block[q_match.end():].strip()
            # Try to strip multiple choice block
            remainder = re.sub(r'(?i)[A-E]\)[\s\S]*?(?=(?:Doğru|Cevap|Dosya)|$)', '', remainder).strip()
            
            if not remainder: continue
            
            if '.' in remainder:
                ans = remainder.split('.')[0] + '.'
                detail = remainder[len(ans):].strip()
            else:
                ans = remainder
                
            ans = re.sub(r'\s+', ' ', ans).replace(';', ',').strip()
            detail = re.sub(r'\s+', ' ', detail).replace(';', ',').strip()
            
        if not ans: continue
        
        back = f"{ans} --- {detail}" if detail else ans
        cards.append(f"{q};{back};{title_prefix}")
        
    # If the text doesn't use the "SORU X:" format, logic falls back here
    if not cards:
        # Simplistic split by "?"
        parts = re.split(r'\?', raw_text)
        for i in range(len(parts)-1):
            q_raw = parts[i].split('\n')[-1].strip()
            if len(q_raw) < 10: continue
            q = re.sub(r'^\d+[\.\)]\s*', '', q_raw).replace(';', ',') + '?'
            
            ans_block = parts[i+1].split('\n')
            ans_candidates = [l.strip() for l in ans_block if l.strip() and not re.match(r'^[A-E]\)', l.strip())]
            if ans_candidates:
                ans = ans_candidates[0].replace(';', ',')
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
    cards = strict_create_cards(text, title)
    
    if unit not in grouped_cards: grouped_cards[unit] = []
    grouped_cards[unit].extend(cards)

for unit, cards in grouped_cards.items():
    dest_folder = os.path.join(dest_base, unit)
    os.makedirs(dest_folder, exist_ok=True)
    with open(os.path.join(dest_folder, "Aktif_Recall_Sorulari.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(cards))
    print(f"Finished strict rewrite for {unit}: {len(cards)} cards.")
