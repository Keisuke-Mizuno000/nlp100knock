!pip install janome

!wget -q https://nlp100.github.io/2025/_downloads/ca47e7baf341469cd7b585f97496c020/jawiki-country.json.gz

import re
import html
import gzip
import json
import math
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
    text = re.sub(r"^[*#:;]+\s*", "", text, flags=re.MULTILINE)
    text = text.replace("&nbsp;", " ")
    while True:
        new = re.sub(r"\{\{(?:[^{}|]*\|)*([^{}|]*)\}\}", r"\1", text)
        if new == text:
            break
        text = new

    return text.strip()

tokenizer = Tokenizer()
N = 0
document_frequency = Counter()
japan_noun_count = Counter()
japan_total_words = 0

with gzip.open('jawiki-country.json.gz', 'rt', encoding='utf-8') as f:
    for line in f:
        article = json.loads(line)
        N += 1

        text = clean(article['text'])
        article_nouns = set()

        for token in tokenizer.tokenize(text):
            pos = token.part_of_speech.split(',')[0]
            if pos != '記号':
                if article['title'] == '日本':
                    japan_total_words += 1
            if pos == '名詞':
                article_nouns.add(token.surface)
                if article['title'] == '日本':
                    japan_noun_count[token.surface] += 1
        document_frequency.update(article_nouns)
tfidf_scores = []

for word, count in japan_noun_count.items():
    tf = count / japan_total_words
    idf = math.log(N / document_frequency[word])
    tfidf = tf * idf

    tfidf_scores.append((word, tf, idf, tfidf))
tfidf_scores.sort(key=lambda x: x[3], reverse=True)

print('単語\tTF\tIDF\tTF-IDF')
for word, tf, idf, tfidf in tfidf_scores[:20]:
    print(f'{word}\t{tf:.6f}\t{idf:.6f}\t{tfidf:.6f}')