!pip install -U ginza ja_ginza

import spacy
from spacy import displacy
from IPython.display import display, HTML

text = """メロスは激怒した。"""
nlp = spacy.load("ja_ginza")
doc = nlp(text)

html = displacy.render(doc, style="dep", jupyter=False)
display(HTML(html))