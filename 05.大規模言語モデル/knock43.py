%pip install -q -U google-genai

import csv
import re
import time
from google import genai
from google.colab import userdata

api_key = userdata.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

prompt = []
answers = []
result = []

with open("formal_logic.csv", newline="", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    for row in reader:
        options = [row[1], row[2], row[3], row[4]]
        correct_index = ord(row[5].strip().upper()) - ord("A")
        correct_option = options[correct_index]

        other_options = [
            option for i, option in enumerate(options)
            if i != correct_index
        ]

        new_options = other_options + [correct_option]

        question = (
            row[0]
            + "\nA: " + row[1]
            + "\nB: " + row[2]
            + "\nC: " + row[3]
            + "\nD: " + row[4]
            + "\n解答はA、B、C、Dの記号だけで答えてください。"
        )
        prompt.append(question)
        answers.append("D")

for i, question in enumerate(prompt):
    print(f"問題 {i + 1}/{len(prompt)} を処理中")
    response = client.models.generate_content(
        model=MODEL,
        contents=question
    )

    answer_text = response.text.strip().upper()
    match = re.search(r"\b([ABCD])\b", answer_text)

    if match:
        result.append(match.group(1))
    else:
        result.append("判定不能")

    with open("formal_logic_results_43.csv", "w",
              newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["問題番号", "Geminiの回答", "正解"])
        for j in range(len(result)):
            writer.writerow([j + 1, result[j], answers[j]])

    time.sleep(6)

count = 0 # 正解数
for pred, ans in zip(result, answers):
    if pred == ans:
        count += 1

accuracy = count / len(answers)

print("\n========== 結果 ==========")
print(f"問題数: {len(answers)}")
print(f"正答数: {count}")
print(f"正答率: {accuracy:.2%}")
print("========================")