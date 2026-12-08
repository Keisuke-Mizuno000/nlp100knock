import re

with open("uk_text.txt", encoding="utf-8") as f:
    uk_text = f.read()

pattern = r"^(={2,})\s*(.+?)\s*\1 *$"

for m in re.finditer(pattern, uk_text, re.MULTILINE):
    level = len(m.group(1)) - 1
    name = m.group(2)
    print(f"{'  ' * (level - 1)}{name} (レベル{level})")

"""
^ 行の先頭（re.MULTILINEで各行の先頭）
$ 行の末尾（re.MULTILINEで各行の末尾）
\s*	名前の後ろのスペースを読み飛ばす
\1 1つ目の()と同じ並び
"""