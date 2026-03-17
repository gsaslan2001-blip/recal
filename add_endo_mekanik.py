import json
import os
import re

DATA_JS_PATH = r'C:\Users\FURKAN\.gemini\antigravity\playground\solitary-cosmic\data.js'
INPUT_PATH = r'C:\Users\FURKAN\.gemini\antigravity\playground\solitary-cosmic\endo_mekanik.txt'

def parse_input(path):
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
        return

    print("Parsing new questions...")
    new_questions = parse_input(INPUT_PATH)
    
    unit_name = "Ünite 3 - MEKANİK PREPARASYON"
    
    if "Endodonti" not in data:
        data["Endodonti"] = {}
    
    data["Endodonti"][unit_name] = new_questions
    print(f"Added {len(new_questions)} questions to {unit_name}")

    print("Writing updated data.js...")
    updated_json = json.dumps(data, indent=2, ensure_ascii=False)
    new_content = f"const flashcardData = {updated_json};"
    
    with open(DATA_JS_PATH, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("Successfully updated data.js")

if __name__ == "__main__":
    main()
