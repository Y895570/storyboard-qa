# AI 漫剧分镜质检助手

在制作 AI 漫剧时，角色卡里的默认服装和某一场的临时换装容易混淆。这个 Python 命令行工具接收场次和分镜文本，检索对应角色卡和剧本片段，再调用 DeepSeek API 检查服装设定，输出结论、依据和修改建议。

当前示例使用虚构角色「小林」，角色名写在脚本中，检查范围是分镜文本里的服装一致性。

## 工作流程

输入场次和分镜 → 按角色与场次筛选 JSON 资料 → 组装提示词 → 调用 DeepSeek → 显示质检结果。

## 在 Windows 上运行

在项目文件夹中打开 PowerShell，安装依赖：

```powershell
python -m pip install openai
```

准备 DeepSeek API Key 和可用的 API 余额。在同一个 PowerShell 窗口运行下方命令，等提示出现后粘贴 API Key 并按 Enter。密钥只用于当前会话，请勿写入源代码或提交到 GitHub。

```powershell
$env:DEEPSEEK_API_KEY = ([System.Net.NetworkCredential]::new("", (Read-Host "请粘贴 DeepSeek API Key" -AsSecureString))).Password
python .\retrieval_practice.py
```

按提示输入场次和分镜描述。输入场次 `5`、分镜 `小林穿着红色外套走出门。`，示例结果如下：

```text
结论：不符合
依据：第 5 场剧本设定小林穿黑色雨衣。
修改建议：将分镜改为「小林穿着黑色雨衣走出门」。
```

## 已验证的样例

| 场次 | 分镜 | 实测结果 |
| --- | --- | --- |
| 5 | 小林穿着红色外套走出门。 | 不符合，引用第 5 场的黑色雨衣设定。 |
| 8 | 小林换完衣服，穿着黑色雨衣走出门。 | 符合，引用第 8 场的换装设定。 |
| 9 | 小林换完衣服，穿着黑色雨衣走出门。 | 资料不足，建议补充第 9 场剧本或服装说明。 |

以上三条通过 DeepSeek API 实际运行，再人工核对结论和依据。完整过程见 [测试记录](test_cases.md)。

## 项目文件

- [retrieval_practice.py](retrieval_practice.py) 读取输入、检索资料并调用模型。
- [storyboard_data.json](storyboard_data.json) 保存角色卡和剧本片段。角色卡的场次为 `null`，剧本片段使用具体场次。
- [test_deepseek_connection.py](test_deepseek_connection.py) 单独测试 DeepSeek API 是否可用。
- [check_storyboard.py](check_storyboard.py) 项目最早的规则检查练习。
