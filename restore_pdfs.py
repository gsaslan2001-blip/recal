import os
import PyPDF2 # Assuming PyPDF2 is installed or I can use a similar method

def extract_pdf_text(pdf_path, txt_path):
    try:
        from pypdf import PdfReader
    except ImportError:
        try:
            from PyPDF2 import PdfReader
        except ImportError:
            return "No PDF library"
            
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write(text)
        return True
    except Exception as e:
        return str(e)

base_path = r'C:\Users\FURKAN\Desktop\DUS\Histoloji'
for root, dirs, files in os.walk(base_path):
    for f in files:
        if f.lower().endswith('.pdf') and 'konu' not in f.lower() and 'ek not' not in f.lower():
            pdf_path = os.path.join(root, f)
            txt_path = os.path.join(root, 'Konu_Anlatimi.txt')
            print(f"Extracting {f}...")
            extract_pdf_text(pdf_path, txt_path)

# Also handle the main Konu PDF if needed, but user wants them in units.
