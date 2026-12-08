import re

with open("uk_text.txt", encoding="utf-8") as f:
    uk_text = f.read()

template_pattern = r"^\{\{基礎情報[^\n]*\n(.*?)^\}\}$"
match = re.search(template_pattern, uk_text, re.MULTILINE | re.DOTALL)
template_body = match.group(1)

field_pattern = r"^\|([^=\n]+?)[ \t]*=[ \t]*(.*?)(?=\n\||\Z)"
fields = re.findall(field_pattern, template_body, re.MULTILINE | re.DOTALL)

def clean(text):
    text = re.sub(r"<ref[^>]*?/>", "", text)
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.DOTALL)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"\[\[(?:File|ファイル|Image|画像):[^\]]*\]\]", "", text)
    text = re.sub(r"'{2,5}", "", text)
    text = re.sub(r"\[\[(?:[^|\]]*\|)*([^|\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", text)
    text = re.sub(r"\{\{(?:[^{}|]*\|)*([^{}|]*)\}\}", r"\1", text)
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"^[*#]+\s*", "", text, flags=re.MULTILINE)
    text = text.replace("&nbsp;", " ")

    return text.strip()

info = {name.strip(): clean(value) for name, value in fields}

for name, value in info.items():
    print(f"{name}: {value}")