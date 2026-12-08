import re

with open("uk_text.txt", encoding="utf-8") as f:
    uk_text = f.read()

template_pattern = r"^\{\{基礎情報[^\n]*\n(.*?)^\}\}$"
match = re.search(template_pattern, uk_text, re.MULTILINE | re.DOTALL)
template_body = match.group(1)

field_pattern = r"^\|([^=\n]+?)[ \t]*=[ \t]*(.*?)(?=\n\||\Z)"
fields = re.findall(field_pattern, template_body, re.MULTILINE | re.DOTALL)

def remove_emphasis(text):
    return re.sub(r"'{2,5}", "", text)

def remove_internal_link(text):
    return re.sub(r"\[\[(?:[^|\]]*\|)?([^|\]]*)\]\]", r"\1", text)

def clean(text):
    text = remove_emphasis(text)
    text = remove_internal_link(text)
    return text

info = {name.strip(): clean(value.strip()) for name, value in fields}

for name, value in info.items():
    print(f"{name}: {value}")