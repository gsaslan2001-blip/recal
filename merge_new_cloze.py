import os
import shutil

base_dir = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"


kas_sinir_dir = r"C:\Users\FURKAN\Downloads\Chrome\kas sinir"
ge_dir = r"C:\Users\FURKAN\Downloads\Chrome\GE"

def process_file(file_path, parser_func):
    if not os.path.exists(file_path): return
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    for line in lines:
        line = line.strip()
        if not line: continue
        
        target_folder = parser_func(line)
        if target_folder:
            dest_dir = os.path.join(base_dir, target_folder)
            os.makedirs(dest_dir, exist_ok=True)
            
            output_name = "cloze.txt" if "cloze" in file_path.lower() else "Aktif_Recall_Sorulari.txt"
            with open(os.path.join(dest_dir, output_name), "a", encoding="utf-8") as out_f:
                out_f.write(line + "\n")

def kas_sinir_parser(line):
    line_lower = line.lower()
    if "kas" in line_lower or "miyozin" in line_lower or "aktin" in line_lower or "sarkomer" in line_lower:
        return "Ünite 3.a - Kas Dokusu"
    elif "sinir" in line_lower or "nöron" in line_lower or "akson" in line_lower or "gliya" in line_lower or "miyel" in line_lower:
        return "Ünite 3.b - Sinir Dokusu"
    else:
        # fallback based on semi-colons Title
        parts = line.split(";")
        if len(parts) >= 2:
            title = parts[-1].lower()
            if "kas" in title: return "Ünite 3.a - Kas Dokusu"
            if "sinir" in title: return "Ünite 3.b - Sinir Dokusu"
        return "Ünite 3.b - Sinir Dokusu" # default fallback 

def ge_parser(line):
    return "Ünite 4 - Genel Embriyoloji"

kas_recall = os.path.join(kas_sinir_dir, "kas_sinir_aktif_recall.txt")
kas_cloze = os.path.join(kas_sinir_dir, "kas_sinir_cloze.txt")
process_file(kas_recall, kas_sinir_parser)
process_file(kas_cloze, kas_sinir_parser)

ge_recall = os.path.join(ge_dir, "aktif_recall_kartlar.txt")
ge_cloze = os.path.join(ge_dir, "cloze_kartlar.txt")
process_file(ge_recall, ge_parser)
process_file(ge_cloze, ge_parser)

print("Finished importing Kas, Sinir and GE files.")
