import zipfile
import xml.etree.ElementTree as ET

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

path = r"C:\Users\FURKAN\Downloads\Chrome\aktif recal\2.Epitel Bağ Kemik Kıkırdak Kas ve Sinir Doku\DOKULAR.docx"
text = get_docx_text(path)

with open(r"C:\Users\FURKAN\Desktop\DUS\Histoloji\Ünite 2 - Dokular\raw_dokular.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("Raw text extracted.")
