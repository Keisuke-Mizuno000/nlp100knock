!pip install janome

from janome.tokenizer import Tokenizer

text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""
tokenizer = Tokenizer()

for token in tokenizer.tokenize(text):
  if token.part_of_speech.split(',')[0] == '動詞':
    print(token.surface, token.base_form, sep = "\t")