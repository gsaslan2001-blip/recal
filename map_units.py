import zipfile
import xml.etree.ElementTree as ET
import os
import glob
import re
import sys

# Force UTF-8 for printing
sys.stdout.reconfigure(encoding='utf-8')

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
docx_files = glob.glob(os.path.join(source_dir, '**', '*.docx'), recursive=True)

unit_mapping = {
    'Hücre': ['hücre', 'boyama', 'organel', 'iskelet', 'ölüm', 'yüzey'],
    'Dokular': ['epitel', 'bağ', 'kemik', 'kıkırdak', 'dokular'],
    'Kas ve Sinir': ['kas', 'sinir doku'],
    'Genel Embriyoloji': ['embriyoloji', 'faringeal', 'plasenta'],
    'Sindirim': ['sindirim'],
    'Solunum': ['solunum'],
    'Deri': ['deri'],
    'Merkezi Sinir Sistemi': ['merkezi sinir', 'sinir sistemi'],
    'Endokrin': ['endokrin'],
    'İmmün Organlar': ['immün'],
    'Dolaşım': ['dolaşım']
}

for f in docx_files:
    filename = os.path.basename(f).lower()
    text_sample = get_docx_text(f)[:1000].lower()
    content = filename + " " + text_sample
    
    target_unit = "Bilinmeyen"
    for unit, keywords in unit_mapping.items():
        if any(k in content for k in keywords):
            target_unit = unit
            break
            
    print(f"FILE: {os.path.basename(f)} | UNIT: {target_unit}")
