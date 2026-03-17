import re
import os

source_file = r'C:\Users\FURKAN\Desktop\Yeni Metin Belgesi (16).txt'
dest_file = r'C:\Users\FURKAN\Desktop\DUS\Histoloji\Ünite 1 - Hücre\Aktif_Recall_Sorulari.txt'

with open(source_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Split samples/lines
lines = content.strip().split('\n')
formatted_cards = []

for line in lines:
    line = line.strip()
    if not line: continue
    
    # Handle cases where the line might not have semicolons yet or has weird ones
    parts = line.split(';')
    
    if len(parts) < 2:
        # Broken line? Skip or attempt to fix
        continue
        
    front = parts[0].strip()
    # Strip leading numbers like "1: "
    front = re.sub(r'^\d+[:\.]\s*', '', front)
    
    # Critical: No ; inside Front
    front = front.replace(';', ',')
    
    back_raw = parts[1].strip()
    # Critical: No ; inside Back
    back_raw = back_raw.replace(';', ',')
    
    # Split Back into Answer and Detail (using . as a guess if not already split)
    if ' --- ' in back_raw:
        ans_part, detail_part = back_raw.split(' --- ', 1)
    elif '.' in back_raw:
        dot_idx = back_raw.find('.')
        ans_part = back_raw[:dot_idx+1].strip()
        detail_part = back_raw[dot_idx+1:].strip()
    else:
        ans_part = back_raw
        detail_part = ""
        
    back = f"{ans_part} --- {detail_part}" if detail_part else ans_part
    
    # Title: Histoloji - Hücre - [Alt Başlık]
    sub_topic = parts[2].strip() if len(parts) > 2 else "Genel"
    sub_topic = sub_topic.replace(';', ',')
    title = f"Histoloji - Hücre - {sub_topic}"
    
    # Final structure: Front;Back;Başlık
    card = f"{front};{back};{title}"
    formatted_cards.append(card)

# Ensure the directory exists
os.makedirs(os.path.dirname(dest_file), exist_ok=True)

with open(dest_file, 'w', encoding='utf-8') as f:
    f.write("\n".join(formatted_cards))

print(f"Successfully converted {len(formatted_cards)} cards to v7 format.")
