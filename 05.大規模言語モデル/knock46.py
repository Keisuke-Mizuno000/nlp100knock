%pip install -q -U google-genai

import os
from google import genai
from google.colab import userdata

api_key = userdata.get('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

prompt = """
以下の条件を満たす面白い川柳を10個作成してください。
【お題】
「お正月」
【作成条件】
1. 5・7・5の17音を基本とした川柳にすること。
2. 日常生活で起こる出来事や、人間の行動・心理を題材にすること。
3. 読んだ人が思わず笑ってしまうような、ユーモアや意外性を含めること。
4. 予想外の展開、勘違い、皮肉、共感できる失敗などを積極的に取り入れること。
5. 10個それぞれ異なる切り口や発想にすること。同じような内容や表現を繰り返さないこと。
【出力形式】
・01～10の番号を付けること。
・川柳のみを出力し、解説や前置きは不要。
・5・7・5のリズムを意識し、声に出して読んでも自然な表現にすること。
以上の条件に従って、川柳を10個作成してください。
"""

response = client.models.generate_content(
    model=MODEL,
    contents=prompt
)

print(response.text)