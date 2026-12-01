filename = "popular-names.txt"
N = 10

with open(filename, "r", encoding="utf-8") as file:
    lines = file.readlines()

lines_per_file = (len(lines) + N - 1) // N

for i in range(N):
    start = i * lines_per_file
    end = start + lines_per_file

    part = lines[start:end]

    output_filename = f"output_15_python_{i:02d}.txt"

    with open(output_filename, "w", encoding="utf-8") as output_file:
        output_file.writelines(part)

print("ファイルの分割が完了しました。")

# UNIXコマンド:split -l 278 -d --additional-suffix=.txt popular-names.txt output_15_unix_