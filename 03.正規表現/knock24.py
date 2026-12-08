import re

with open("uk_text.txt", encoding="utf-8") as f:
    uk_text = f.read()

pattern = r"\[\[(?:File|ファイル):([^|\]]+)"

files = re.findall(pattern, uk_text)

for name in files:
    print(name)