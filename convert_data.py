import os
import re
import json

base_path = r'C:\Users\FURKAN\Desktop\DUS'
lessons = [d for d in os.listdir(base_path) if os.path.isdir(os.path.join(base_path, d))]

all_data = {}

for lesson in lessons:
    lesson_path = os.path.join(base_path, lesson)
    all_data[lesson] = {}
    
    for root, dirs, files in os.walk(lesson_path):
        if root == lesson_path: continue
        unit_name = os.path.basename(root)
        unit_cards = []
        
        for file in files:
            if file.endswith('.txt'):
                # SKIP content files
                if 'konu' in file.lower() or 'anlatim' in file.lower() or 'birlesik' in file.lower():
                    continue
                    
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        lines = f.readlines()
                        for line in lines:
                            if not line.strip() or ';' not in line: continue
                            
                            # Clean leading numbers if any
                            line = re.sub(r'^\d+:\s*', '', line)
                            parts = line.split(';')
                            is_cloze = '{{c' in line
                            
                            if is_cloze:
                                title = parts[-1].strip() if len(parts) >= 2 else ""
                                q_part = ";".join(parts[:-1]).strip() if len(parts) >= 2 else parts[0].strip()
                                context = ""
                                if '---' in q_part:
                                    q_parts = q_part.split('---')
                                    question = q_parts[0].strip()
                                    context = q_parts[1].strip()
                                    # handle <br> in text
                                    question = question.replace('<br>', '').strip()
                                    context = context.replace('<br>', '').strip()
                                else:
                                    question = q_part.replace('<br>', '').strip()
                                
                                unit_cards.append({
                                    "type": "cloze",
                                    "question": question,
                                    "answer": "",
                                    "context": context,
                                    "title": title
                                })
                            elif len(parts) >= 2:
                                question = parts[0].strip()
                                answer = parts[1].strip()
                                context = ""
                                title = ""
                                
                                if '---' in answer:
                                    ans_parts = answer.split('---')
                                    answer = ans_parts[0].strip()
                                    context = ans_parts[1].strip()
                                    if len(parts) >= 3:
                                        title = "\n".join([p.strip() for p in parts[2:]])
                                else:
                                    if len(parts) >= 3:
                                        title = "\n".join([p.strip() for p in parts[2:]])
                                
                                unit_cards.append({
                                    "type": "recall",
                                    "question": question,
                                    "answer": answer,
                                    "context": context,
                                    "title": title
                                })
                except Exception as e:
                    print(f"Error processing {file_path}: {e}")
        
        if unit_cards:
            all_data[lesson][unit_name] = unit_cards

# Remove empty lessons
all_data = {k: v for k, v in all_data.items() if v}

with open('data.js', 'w', encoding='utf-8') as f:
    f.write("const flashcardData = ")
    f.write(json.dumps(all_data, ensure_ascii=False, indent=2))
    f.write(";")

print(f"Data conversion complete. Lessons: {list(all_data.keys())}")
