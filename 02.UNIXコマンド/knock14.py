filename = "popular-names.txt"
N = 10

with open(filename, "r", encoding="utf-8") as file:
    for i in range(N):
        line = file.readline()

        if line == "":
            break

        line = line.rstrip("\n")
        first_column = line.split("\t")[0]

        print(first_column)

# UNIXコマンド:head -n 10 popular-names.txt | cut -f 1