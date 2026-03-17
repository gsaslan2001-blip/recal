import re
with open(r"C:\Users\FURKAN\Desktop\DUS\Histoloji\Ünite 2 - Dokular\raw_dokular.txt", "r", encoding="utf-8") as f:
    text = f.read()

idx = text.find("Bir organın")
if idx != -1:
    print(text[idx:idx+1000])
else:
    print("Not found")
