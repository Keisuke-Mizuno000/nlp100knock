import re

with open("uk_text.txt", encoding="utf-8") as f:
    uk_text = f.read()

lines = uk_text.split("\n")

category_lines = []
for line in lines:
    if re.search(r"\[\[Category:", line):
        category_lines.append(line)

for line in category_lines:
    print(line)

"""
# for文の所を1行にまとめるやつ（リスト内包表記）に変更

import re

uk_text = open("uk_text.txt").read()
lines = uk_text.split("\n")

category_lines = [line for line in lines if re.search(r"\[\[Category:", line)]

for line in category_lines:
    print(line)
"""
"""
正規表現とは文字列のパターンを記号などで簡潔に表し、検索や置換、書式チェックなどを効率よく行うための記法
[ 、] には特別な意味がある、\ を付けることで文字として扱える（エスケープ）
pythonの \ には特別な意味があるため、文字として扱うために r を付ける
"""