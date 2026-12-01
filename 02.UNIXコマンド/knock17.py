filename = "popular-names.txt"
unique_values = set()

with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        line = line.rstrip("\n")
        first_column = line.split("\t")[0]
        unique_values.add(first_column)

print("1列目の異なる文字列:")
for value in sorted(unique_values):
    print(value)

print("文字列の種類数:", len(unique_values))

# UNIXコマンド:cut -f 1 popular-names.txt | sort | uniq