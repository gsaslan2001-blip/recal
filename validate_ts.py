import sys

try:
    with open(r'c:\Users\FURKAN\.gemini\antigravity\playground\solitary-cosmic\data\endodonti.ts', 'r', encoding='utf-8') as f:
        content = f.read()
    print("File read successfully. Length:", len(content))
    
    # Check for unclosed strings or basic syntax errors
    # This is a very crude check
    quotes = content.count('"')
    if quotes % 2 != 0:
        print("Error: Odd number of double quotes!")
    
    brackets_open = content.count('[')
    brackets_close = content.count(']')
    if brackets_open != brackets_close:
        print(f"Error: Bracket mismatch! [:{brackets_open}, ]:{brackets_close}")
        
    braces_open = content.count('{')
    braces_close = content.count('}')
    if braces_open != braces_close:
        print(f"Error: Brace mismatch! {{:{braces_open}, }}:{braces_close}")

    # Check for non-ascii characters that might cause issues if not handled right
    # although utf-8 should be fine.
    
except Exception as e:
    print("Error reading file:", e)
