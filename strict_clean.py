import os
import re

dest_base = r"C:\Users\FURKAN\Desktop\DUS\Histoloji"

def strict_format_clean(line, unit_name):
    line = line.strip()
    if not line: return None
    
    parts = line.split(';')
    if len(parts) < 2: return None
    
    front = parts[0].strip()
    back_raw = parts[1].strip()
    title = parts[2].strip() if len(parts) > 2 else f"Histoloji - {unit_name}"

    # CLEAN FRONT (Question)
    # Remove numbering like "1:", "1.", "SORU 1:"
    front = re.sub(r'^(SORU\s*\d+:?|S\d+:?|[0-9]+[\.\)])\s*', '', front, flags=re.IGNORECASE)
    # Replace internal semicolons
    front = front.replace(';', ',').strip()
    
    if len(front) < 10: return None

    # CLEAN BACK (Answer --- Detail)
    # Remove leading junk
    back_raw = re.sub(r'^[\s\.,\-]+', '', back_raw)
    back_raw = back_raw.replace(';', ',').strip()
    
    # Many lines have "A) ... B) ... Doğru Cevap: C (Cevap Metni) Dosya Analizi: ..."
    # We must extract the true answer and detail without altering the user's core text.
    
    ans = ""
    detail = ""
    
    if "Doğru Cevap:" in back_raw:
        # Extract everything after "Doğru Cevap:"
        parts_after_ans = re.split(r'Doğru Cevap:', back_raw, flags=re.IGNORECASE)
        answer_block = parts_after_ans[-1].strip()
        
        # Split into Answer and Detail if "Dosya Analizi:" or "Açıklama:" exists
        if "Dosya Analizi:" in answer_block:
            ans_det = re.split(r'Dosya Analizi:', answer_block, flags=re.IGNORECASE)
            ans = ans_det[0].strip()
            detail = ans_det[1].strip()
        elif "Açıklama:" in answer_block:
            ans_det = re.split(r'Açıklama:', answer_block, flags=re.IGNORECASE)
            ans = ans_det[0].strip()
            detail = ans_det[1].strip()
        else:
            ans = answer_block
            
    else:
        # It's already in a somewhat clean format, but might have "---" or "."
        if ' --- ' in back_raw:
            ans, detail = back_raw.split(' --- ', 1)
        else:
            # Check if it has multiple choice options fused in it
            if re.search(r'\bA\)', back_raw) and re.search(r'\bB\)', back_raw):
                # If we can't find the correct answer easily, we just take the first part before the options
                # This usually means the extraction completely failed for this line.
                # Let's try to find an answer. If not, skip to avoid "aptalca" questions.
                pass
            
            dot_idx = back_raw.find('.')
            if dot_idx != -1 and dot_idx < len(back_raw) - 1:
                ans = back_raw[:dot_idx+1].strip()
                detail = back_raw[dot_idx+1:].strip()
            else:
                ans = back_raw

    # Clean the answer (remove (C), C) etc.)
    ans = re.sub(r'^[A-E]\s*[\)\.]\s*', '', ans)
    ans = re.sub(r'^[A-E]\s*\(\s*(.*?)\s*\)', r'\1', ans) # "C (Woven kemik)" -> "Woven kemik"
    ans = ans.strip('() \t\n\r')

    if not ans: 
        # Fallback if parsing failed but it's not a multiple choice mess
        if not re.search(r'\b[A-E]\)', back_raw):
             ans = back_raw
        else:
            return None

    detail = detail.strip()
    back = f"{ans} --- {detail}" if detail else ans
    
    return f"{front};{back};{title}"

# We need to re-process the ORIGINAL docx texts because Aktif_Recall_Sorulari might already be corrupted beyond simple regex repair.
# Let's rewrite the logic to do it perfectly directly from DOCX texts for Unit 2 and others.
