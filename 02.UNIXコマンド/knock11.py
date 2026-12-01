filename = "popular-names.txt"
N = 10

with open(filename, "r", encoding="utf-8") as file:
    for i in range(N):
        line = file.readline()

        if line == "":
            break

        print(line, end="")

# UNIXコマンド:head -n 10 popular-names.txt