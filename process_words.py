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

source_dir = r'C:\Users\FURKAN\Downloads\Chrome\aktif recal'
dest_base = r'C:\Users\FURKAN\Desktop\DUS\Histoloji'
docx_files = glob.glob(os.path.join(source_dir, '**', '*.docx'), recursive=True)

# Mapping tags to units
unit_mapping = {
    'hücre': 'Ünite 1 - Hücre',
    'epitel': 'Ünite 2 - Dokular',
    'bağ': 'Ünite 2 - Dokular',
    'kemik': 'Ünite 2 - Dokular',
    'kıkırdak': 'Ünite 2 - Dokular',
    'kas': 'Ünite 3 - Kas ve Sinir',
    'sinir': 'Ünite 3 - Kas ve Sinir',
    'embriyoloji': 'Ünite 4 - Genel Embriyoloji',
    'sindirim': 'Ünite 5 - Sindirim',
    'solunum': 'Ünite 6 - Solunum',
    'deri': 'Ünite 7 - Deri',
    'merkezi sinir': 'Ünite 8 - Merkezi Sinir Sistemi',
    'endokrin': 'Ünite 9 - Endokrin',
    'immün': 'Ünite 10 - İmmün Organlar',
    'dolaşım': 'Ünite 11 - Dolaşım'
}

for f in docx_files:
    text = get_docx_text(f)
    if not text: continue
    
    # Try to determine unit from text or file path
    unit_name = "Ünite 1 - Hücre" # Default
    combined_text = (text + " " + f).lower()
    for tag, folder in unit_mapping.items():
        if tag in combined_text:
            unit_name = folder
            break
            
    dest_folder = os.path.join(dest_base, unit_name)
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder, exist_ok=True)
        
    # Parsing logic: Split by "?"
    # A question usually ends with "?" and the answer follows.
    # We look for Question? Answer (one or two sentences) [Tag]
    
    parts = re.split(r'(\?)', text)
    # parts will be [Q1, "?", Rest1, Q2, "?", Rest2, ...]
    
    found_cards = []
    for i in range(0, len(parts)-1, 2):
        q = parts[i].split('\n')[-1].strip() + "?" # Take last line as question
        if len(q) < 10: continue # Skip short/invalid
        
        rest = parts[i+1+1] if i+2 < len(parts) else parts[i+1] # Get text after "?"
        # The answer is usually the first sentence or until the next tag
        # Let's just take until the next newline or a reasonable length
        ans_parts = rest.split('.')
        ans = ans_parts[0].strip() + "." if len(ans_parts) > 0 else ""
        detail = ans_parts[1].strip() + "." if len(ans_parts) > 1 else ""
        
        # Format: Front;Back;Title (or our format Question;Answer --- Detail;Title)
        card = f"{q};{ans} --- {detail};{unit_name}"
        found_cards.append(card)
    
    if found_cards:
        output_path = os.path.join(dest_folder, f"{os.path.basename(f)}.txt")
        with open(output_path, 'w', encoding='utf-8') as out:
            out.write("\n".join(found_cards))
        print(f"Saved {len(found_cards)} cards to {unit_name}")

