!pip install -U ginza ja_ginza

# 1つ目

import spacy

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

nlp = spacy.load("ja_ginza")
doc = nlp(text)

for sent in doc.sents:
    for token in sent:
        if token.is_space:
            continue
        if token.head == token:
            continue
        print(token.text, token.head.text, sep="\t")

# 2つ目（文節）

import ginza

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

nlp = spacy.load("ja_ginza")
doc = nlp(text)

for sent in doc.sents:
    for bunsetu in ginza.bunsetu_spans(sent):
        head_token = bunsetu.root
        if head_token.head == head_token:
            continue
        target = ginza.bunsetu_span(head_token.head)
        print(bunsetu.text.strip(), target.text.strip(), sep="\t")