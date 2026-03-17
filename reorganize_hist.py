import os
import shutil

base_path = r'C:\Users\FURKAN\Desktop\DUS\Histoloji'
hucre_path = os.path.join(base_path, 'Ünite 1 - Hücre')

# Mapping for files currently in Hücre to move
to_move = {
    'Deri Histolojisi.docx.txt': 'Ünite 7 - Deri',
    'Faringeal Arklar.docx.txt': 'Ünite 4 - Genel Embriyoloji',
    'Kas Doku.docx.txt': 'Ünite 3 - Kas ve Sinir',
    'Organogenez ve Plasenta.docx.txt': 'Ünite 4 - Genel Embriyoloji',
    'Sindirim Sistemi.docx.txt': 'Ünite 5 - Sindirim',
    'Sinir Doku.docx.txt': 'Ünite 3 - Kas ve Sinir',
    'Solunum.docx.txt': 'Ünite 6 - Solunum',
    'endokrin.docx.txt': 'Ünite 9 - Endokrin',
    'DOKULAR.docx.txt': 'Ünite 2 - Dokular'
}

# 1. Move files
for filename, target_unit in to_move.items():
    src = os.path.join(hucre_path, filename)
    dest_dir = os.path.join(base_path, target_unit)
    if os.path.exists(src):
        os.makedirs(dest_dir, exist_ok=True)
        dest = os.path.join(dest_dir, filename)
        shutil.move(src, dest)
        print(f"Moved {filename} to {target_unit}")

# 2. Merge Hücre files
print("\nMerging Hücre files...")
txt_files_hucre = [f for f in os.listdir(hucre_path) if f.endswith('.txt')]
hucre_content = []
for f in sorted(txt_files_hucre):
    path = os.path.join(hucre_path, f)
    with open(path, 'r', encoding='utf-8') as file:
        hucre_content.append(file.read())
    os.remove(path)

with open(os.path.join(hucre_path, 'Hücre_Birlesik.txt'), 'w', encoding='utf-8') as file:
    file.write("\n".join(hucre_content))
print(f"Merged {len(txt_files_hucre)} files in Ünite 1 - Hücre")

# 3. Merge Embriyoloji files
emb_path = os.path.join(base_path, 'Ünite 4 - Genel Embriyoloji')
print("\nMerging Embriyoloji files...")
txt_files_emb = [f for f in os.listdir(emb_path) if f.endswith('.txt')]
emb_content = []
for f in sorted(txt_files_emb):
    path = os.path.join(emb_path, f)
    with open(path, 'r', encoding='utf-8') as file:
        emb_content.append(file.read())
    os.remove(path)

with open(os.path.join(emb_path, 'Genel_Embriyoloji_Birlesik.txt'), 'w', encoding='utf-8') as file:
    file.write("\n".join(emb_content))
print(f"Merged {len(txt_files_emb)} files in Ünite 4 - Genel Embriyoloji")

# 4. Clean up Histoloji root (remove orphaned .txt files if any)
for f in os.listdir(base_path):
    if f.endswith('.txt') and os.path.isfile(os.path.join(base_path, f)):
        # Optionally move them to a general unit or delete if redundant
        # For now, let's keep them unless specified
        pass
