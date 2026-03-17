import json
import os
import re

DATA_JS_PATH = r'C:\Users\FURKAN\.gemini\antigravity\playground\solitary-cosmic\data.js'
RECALL_PATH = r'C:\Users\FURKAN\Downloads\Chrome\Yeni klasör\sinir_sistemi_AKTIF_RECALL.txt'
CLOZE_PATH = r'C:\Users\FURKAN\Downloads\Chrome\Yeni klasör\sinir_sistemi_CLOZE.txt'

def parse_recall(path):
    questions = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or ';' not in line:
                continue
            parts = line.split(';')
            if len(parts) < 3:
                continue
            
            q_a = parts[0]
            answer_context = parts[1]
            title = parts[2]
            
            # Answer and context separation (using --- as defined in the source)
            ans_parts = answer_context.split('---')
            answer = ans_parts[0].strip()
            context = ans_parts[1].strip() if len(ans_parts) > 1 else ""
            
            questions.append({
                "type": "recall",
                "question": q_a.strip(),
                "answer": answer,
                "context": context,
                "title": title.strip()
            })
    return questions

def parse_cloze(path):
    questions = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or ';' not in line:
                continue
            parts = line.split(';')
            if len(parts) < 2:
                continue
            
            question_block = parts[0]
            title = parts[1]
            
            # Context separation for cloze (using <br>---<br>)
            q_parts = question_block.split('<br>---<br>')
            question = q_parts[0].strip()
            context = q_parts[1].strip() if len(q_parts) > 1 else ""
            
            questions.append({
                "type": "cloze",
                "question": question,
                "context": context,
                "title": title.strip()
            })
    return questions

def main():
    print("Reading data.js...")
    with open(DATA_JS_PATH, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract JSON part
    match = re.search(r'const flashcardData = (\{.*\});', content, re.DOTALL)
    if not match:
        print("Could not find flashcardData in data.js")
        return
    
    json_str = match.group(1)
    try:
        data = json.loads(json_str)
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        # If it fails, maybe it's too large or has trailing commas.
        # Let's try a simpler approach if needed, but 2MB should be fine.
        return

    print("Parsing new questions...")
    recall_questions = parse_recall(RECALL_PATH)
    cloze_questions = parse_cloze(CLOZE_PATH)
    all_new = recall_questions + cloze_questions
    
    unit_name = "Ünite 8 - SİNİR SİSTEMİ"
    
    if "Histoloji" not in data:
        data["Histoloji"] = {}
    
    data["Histoloji"][unit_name] = all_new
    print(f"Added {len(all_new)} questions to {unit_name}")

    print("Writing updated data.js...")
    updated_json = json.dumps(data, indent=2, ensure_ascii=False)
    new_content = f"const flashcardData = {updated_json};"
    
    with open(DATA_JS_PATH, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("Successfully updated data.js")

if __name__ == "__main__":
    main()
