import os

from openai import OpenAI


api_key = os.environ.get("DEEPSEEK_API_KEY")
if not api_key:
    raise SystemExit("请先在当前 PowerShell 窗口设置 DEEPSEEK_API_KEY。")

client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com", timeout=30)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[{"role": "user", "content": "请只回复四个字：连接成功"}],
)

print(response.choices[0].message.content)
