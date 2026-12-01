filename = "popular-names.txt"

with open(filename, "r", encoding="utf-8") as file:
    lines = file.readlines()

line_count = len(lines)

print("ファイルの行数:", line_count)

# UNIXコマンド:wc -l popular-names.txt