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
tokens = list(tokenizer.tokenize(text))

for i in range(len(tokens) - 2):
    if (tokens[i].part_of_speech.split(',')[0] == '名詞'
        and tokens[i+1].surface == 'の'
        and tokens[i+2].part_of_speech.split(',')[0] == '名詞'):

        print(tokens[i].surface + tokens[i+1].surface + tokens[i+2].surface)