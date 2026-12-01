filename = "popular-names.txt"

frequency = {}

with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        line = line.rstrip("\n")
        first_column = line.split("\t")[0]

        if first_column in frequency:
            frequency[first_column] += 1
        else:
            frequency[first_column] = 1

sorted_frequency = sorted(
    frequency.items(),
    key=lambda x: x[1],
    reverse=True
)

print("出現頻度  文字列")
for name, count in sorted_frequency:
    print(count, name)

# UNIXコマンド:cut -f 1 popular-names.txt | sort | uniq -c | sort -rn