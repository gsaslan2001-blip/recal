import zipfile
import xml.etree.ElementTree as ET
import os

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

text = get_docx_text(r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\2.Epitel Bağ Kemik Kıkırdak Kas ve Sinir Doku\DOKULAR.docx")

cards = []
for line in text.split('\n'):
    line = line.strip()
    if not line: continue
    
    parts = line.split(';')
    if len(parts) >= 2:
        front = parts[0].strip()
        back = parts[1].strip()
        detail = parts[2].strip() if len(parts) > 2 else ""
        
        # Check if the user used double semicolon like ;; anywhere.
        if ';;' in line:
            parts = line.split(';;')
            front_back = parts[0].split(';')
            if len(front_back) > 0: front = front_back[0].strip()
            if len(front_back) > 1: back = front_back[1].strip()
            detail = parts[1].strip() if len(parts) > 1 else ""

        if not front or len(front) < 5: continue
        
        cards.append(f"{front};{back};{detail}")

path = r"C:\Users\FURKAN\Desktop\DUS\Histoloji\Ünite 2 - Dokular\Aktif_Recall_Sorulari.txt"
os.makedirs(os.path.dirname(path), exist_ok=True)
with open(path, "w", encoding="utf-8") as f:
    f.write("\n".join(cards))
print(f"Written {len(cards)} cards for Dokular.")
