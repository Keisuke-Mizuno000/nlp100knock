filename = "popular-names.txt"
N = 10

with open(filename, "r", encoding="utf-8") as file:
    lines = file.readlines()

last_lines = lines[-N:]

for line in last_lines:
    print(line, end="")

# UNIXコマンド:tail -n 10 popular-names.txt