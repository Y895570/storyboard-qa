character = {"name": "小林", "costume": "蓝色外套"}

shots = [
    {"number": 1, "name": "小林", "costume": "蓝色外套"},
    {"number": 2, "name": "小林", "costume": "红色外套"},
]

for shot in shots:
    if shot["name"] == character["name"] and shot["costume"] != character["costume"]:
        print(
            f"镜头 {shot['number']}：{shot['name']}服装可能不一致。"
            f"角色卡是{character['costume']}，分镜写的是{shot['costume']}。"
        )
