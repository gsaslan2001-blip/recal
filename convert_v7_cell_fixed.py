import re
import os

source_file = r'C:\Users\FURKAN\Desktop\Yeni Metin Belgesi (16).txt'
dest_file = r'C:\Users\FURKAN\Desktop\DUS\Histoloji\Ünite 1 - Hücre\Aktif_Recall_Sorulari.txt'

with open(source_file, 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.strip().split('\n')
formatted_cards = []

for line in lines:
    line = line.strip()
    if not line: continue
    
    # Try splitting by semicolon first, then by tab
    if ';' in line:
        parts = line.split(';')
    elif '\t' in line:
        parts = line.split('\t')
    else:
        # Header or broken line
        continue
    
    if len(parts) < 2:
        continue
        
    front = parts[0].strip()
    # Strip leading numbers like "1: " or "1. "
    front = re.sub(r'^\d+[:\.]\s*', '', front)
    
    # Critical: No ; inside Front for Anki
    front = front.replace(';', ',')
    
    if not front: continue

    back_raw = parts[1].strip()
    back_raw = back_raw.replace(';', ',')
    
    # Handle detail if present
    # Case 1: Already has ---
    if ' --- ' in back_raw:
        ans_part, detail_part = back_raw.split(' --- ', 1)
    # Case 2: Third part of tab/semi split is the detail
    elif len(parts) >= 3 and parts[2].strip() and '.' not in parts[2]: # Might be title, check if it looks like a title
        ans_part = back_raw
        detail_part = parts[2].strip()
    # Case 3: Split by first period in back_raw
    elif '.' in back_raw:
        dot_idx = back_raw.find('.')
        ans_part = back_raw[:dot_idx+1].strip()
        detail_part = back_raw[dot_idx+1:].strip()
    else:
        ans_part = back_raw
        detail_part = ""
        
    back = f"{ans_part} --- {detail_part}" if detail_part else ans_part
    
    # Title: Histoloji - Hücre - [Alt Başlık]
    # We try to find the title in the last part
    last_part = parts[-1].strip()
    if '::' in last_part: # Handle the 'temel::histoloji::teknik' format
        last_part = last_part.split('::')[-1].capitalize()
    
    # Clean up the title part
    if last_part.lower() in ['hücre yüzeyi ve bağlantıları', 'hücre bağlantıları ve endositoz', 'hücre iskeleti', 'boyama', 'teknik', 'çekirdek', 'organel', 'hücre döngüsü', 'apoptoz-nekroz']:
        sub_topic = last_part
    else:
        sub_topic = "Genel"
        
    sub_topic = sub_topic.replace(';', ',')
    title = f"Histoloji - Hücre - {sub_topic}"
    
    card = f"{front};{back};{title}"
    formatted_cards.append(card)

os.makedirs(os.path.dirname(dest_file), exist_ok=True)

with open(dest_file, 'w', encoding='utf-8') as f:
    f.write("\n".join(formatted_cards))

print(f"Successfully converted {len(formatted_cards)} cards to v7 format.")
