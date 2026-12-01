import random
filename = "popular-names.txt"

with open(filename, "r", encoding="utf-8") as file:
    lines = file.readlines()

random.shuffle(lines)

for line in lines:
    print(line, end="")

# UNIXコマンド:shuf popular-names.txt