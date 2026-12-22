import json
import os
from pathlib import Path

from openai import OpenAI

data_path = Path(__file__).with_name("storyboard_data.json")
with data_path.open(encoding="utf-8") as data_file:
    documents = json.load(data_file)

scene_number = int(input("请输入场次，比如 5："))
shot = {"role": "小林", "scene": scene_number}

references = []

for doc in documents:
    same_role = doc["role"] == shot["role"]
    relevant_scene = doc["scene"] is None or doc["scene"] == shot["scene"]

    if same_role and relevant_scene:
        references.append(doc["text"])

shot_text = input("请输入分镜描述：")
reference_text = "\n".join(references)

prompt = f"""请根据参考资料，检查分镜里的服装是否符合当前场次的设定。

当前场次：第 {scene_number} 场

分镜：{shot_text}

参考资料:{reference_text}
请按以下三行回答，每行以对应的标签开头：
结论：从「符合」「不符合」「资料不足」中选一个。
依据：写出支持结论的资料及其内容。如果资料不足，说明缺少什么。
修改建议：不符合时给出具体改法，符合时写「无需修改」，资料不足时说明需要补充哪份资料。"""

client = OpenAI(
    api_key=os.environ["DEEPSEEK_API_KEY"],
    base_url="https://api.deepseek.com",
    timeout=30,
)

response = client.chat.completions.create(
    model="deepseek-flash",
    messages=[{"role": "user", "content": prompt}],
)

print("\nAI 质检结果：")
print(response.choices[0].message.content)
