%pip install -q -U google-genai

import os
from google import genai
from google.colab import userdata

api_key = userdata.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

with open("output46.txt", "r", encoding="utf-8") as f:
    senryu = f.read()

prompt = f"""
あなたは川柳の面白さを評価する評価者です。

以下の10個の川柳について、
それぞれの面白さを1点から10点で評価してください。

評価は以下の形式で出力してください。
川柳1：
評価：○点
理由：評価した理由

川柳2：
評価：○点
理由：評価した理由

（以下、10個目まで同様）

注意事項：
・1点が最も低く、10点が最も高い評価です。
・それぞれ独立して評価してください。
・「評価」と「理由」を必ず記載してください。
・「理由」は1文程度で冗長にならないようにしてください。

評価対象の川柳：
{senryu}
"""

response = client.models.generate_content(
    model=MODEL,
    contents=prompt
)

print(response.text)