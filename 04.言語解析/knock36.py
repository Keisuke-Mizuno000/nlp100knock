!pip install janome

!wget -q https://nlp100.github.io/2025/_downloads/ca47e7baf341469cd7b585f97496c020/jawiki-country.json.gz

import re
import html
import gzip
import json
from collections import Counter
from janome.tokenizer import Tokenizer

def clean(text):
    text = re.sub(r"<ref[^>]*?/>", "", text)
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.DOTALL)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r'\{\|.*?\|\}', '', text, flags=re.DOTALL)
    text = re.sub(r"^\[\[(?:File|ファイル|Image|画像):.*$", "", text, flags=re.MULTILINE | re.IGNORECASE)
    text = re.sub(r"\[\[(?:Category|カテゴリ):[^\]]*\]\]", "", text, flags=re.IGNORECASE)
    text = re.sub(r"'{2,5}", "", text)
    text = re.sub(r"\[\[(?:[^|\]]*\|)*([^|\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", text)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"<br\s*/?>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"^=+\s*(.*?)\s*=+\s*$", r"\1", text, flags=re.MULTILINE)
    text = re.sub(r"^[*#]+\s*", "", text, flags=re.MULTILINE)
    text = text.replace("&nbsp;", " ")
    while True:
        new = re.sub(r"\{\{(?:[^{}|]*\|)*([^{}|]*)\}\}", r"\1", text)
        if new == text:
            break
        text = new

    return text.strip()

tokenizer = Tokenizer()
word_count = Counter()

with gzip.open('jawiki-country.json.gz', 'rt', encoding='utf-8') as f:
    for line in f:
        article = json.loads(line)
        text = clean(article['text'])
        for token in tokenizer.tokenize(text):
            if token.part_of_speech.split(',')[0] != '記号':
                word_count[token.surface] += 1

for word, count in word_count.most_common(20):
    print(word, count, sep='\t')