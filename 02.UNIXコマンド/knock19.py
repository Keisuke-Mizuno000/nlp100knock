filename = "popular-names.txt"

with open(filename, "r", encoding="utf-8") as file:
    lines = file.readlines()

sorted_lines = sorted(
    lines,
    key=lambda line: float(line.split("\t")[2]),
    reverse=True
)

for line in sorted_lines:
    print(line, end="")

# UNIXコマンド:sort -t $'\t' -k 3,3nr popular-names.txt