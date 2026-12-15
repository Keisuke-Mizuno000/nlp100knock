!pip install janome
!wget -q https://nlp100.github.io/2025/_downloads/ca47e7baf341469cd7b585f97496c020/jawiki-country.json.gz

import re
import gzip
import json
import matplotlib.pyplot as plt
from collections import Counter
from janome.tokenizer import Tokenizer

def clean(text):
    text = re.sub(r"<ref[^>]*/>", "", text)
    text = re.sub(r"<ref[^>]*>.*?</ref>", "", text, flags=re.DOTALL)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"\{\|.*?\|\}", "", text, flags=re.DOTALL)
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
    text = re.sub(r"^[*#:;]+\s*", "", text, flags=re.MULTILINE)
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

# 出現頻度の高い順に並べる
sorted_words = word_count.most_common()

# 順位と出現頻度を取得する
ranks = range(1, len(sorted_words) + 1)
frequencies = [count for word, count in sorted_words]
sorted_words = word_count.most_common()
ranks = range(1, len(sorted_words) + 1)
frequencies = [count for word, count in sorted_words]

plt.figure(figsize=(10, 6))
plt.scatter(ranks, frequencies, s=10, zorder=2)

plt.xscale('log')
plt.yscale('log')

plt.xlabel('Rank')
plt.ylabel('Frequency')
plt.title("Zipf's Law")
plt.grid(True, which='both', zorder=0)

plt.show()