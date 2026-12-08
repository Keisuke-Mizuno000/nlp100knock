import re

with open("uk_text.txt", encoding="utf-8") as f:
    uk_text = f.read()

pattern = r"\[\[Category:(.+?)(?:\|.*)?\]\]"
categories = re.findall(pattern, uk_text)

for name in categories:
    print(name)

"""
.	任意の1文字(改行を除く)
+	直前のものが1回以上続く
*	直前のものが0回以上続く
?	直前のものが0回か1回(または、後述の「最短一致」)
|	「または」を表す記号
( )	グループ化
"""