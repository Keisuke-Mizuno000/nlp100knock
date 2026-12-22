%pip install -q -U google-genai

import os
from google import genai

def get_api_key():
    api_key = os.getenv("GEMINI_API_KEY")
    # 環境変数が設定されてないときはcolabのシークレットから取得する
    if not api_key:
        try:
            from google.colab import userdata
            api_key = userdata.get("GEMINI_API_KEY")
        except Exception as e:
            raise RuntimeError(
                "APIキーを取得できません。"
                "ColabのシークレットにGEMINI_API_KEYを設定してください。"
            ) from e
    return api_key

client = genai.Client(api_key=get_api_key())

prompt = """
9世紀に活躍した人物に関係するできごとについて述べた
次のア～ウを年代の古い順に正しく並べてください。

ア　藤原時平は，策謀を用いて菅原道真を政界から追放した。
イ　嵯峨天皇は，藤原冬嗣らを蔵人頭に任命した。
ウ　藤原良房は，承和の変後，藤原氏の中での北家の優位を確立した。
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print("【回答】")
print(response.text)