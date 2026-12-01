filename = "popular-names.txt"
N = 10

with open(filename, "r", encoding="utf-8") as file:
    for i in range(N):
        line = file.readline()

        if line == "":
            break

        line = line.replace("\t", " ")

        print(line, end="")

# UNIXコマンド(1):sed -n '1,10s/\t/ /gp' popular-names.txt
# UNIXコマンド(2):head -n 10 popular-names.txt | tr '\t' ' '