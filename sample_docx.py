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
docx_files = glob.glob(os.path.join(source_dir, '**', '*.docx'), recursive=True)

print(f"Found {len(docx_files)} files.")

import sys
# Set encoding for printing
sys.stdout.reconfigure(encoding='utf-8')

for f in docx_files:
    print(f"\n--- FILE: {os.path.basename(f)} ---")
    text = get_docx_text(f)
    # Print lines that look like questions or titles
    lines = text.split('\n')
    for line in lines[:20]: # Show first 20 lines
        if line.strip():
            print(f"  {line.strip()[:200]}")
