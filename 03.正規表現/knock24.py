import re

uk_text = open("uk_text.txt").read()
pattern = r"\[\[(?:File|ファイル):([^|\]]+)"

files = re.findall(pattern, uk_text)

for name in files:
    print(name)