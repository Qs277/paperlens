![PaperLens，黑白双主题的论文复核桌面应用](docs/social-preview.png)

# PaperLens

**让每个人都能自己查论文。** 把论文链接、DOI 或文件放进 Windows 应用，查看表格中的数值关系、例外位置和可比对的图像。还能对比多篇正文，核对引用条目和统计结果。点开一条线索，回到原始材料，判断它能否被正常解释。

[第一次使用](docs/快速上手.txt) · [随包演示 PDF](docs/demo.pdf) · [方法卡](skills/paper-data-audit/references/video-cases.md) · [Codex Skill](skills/paper-data-audit/SKILL.md) · [运行库说明](package/README.md)

## 先试 30 秒

拿到 `PaperLens-Windows-x64.zip` 后完整解压，双击 `PaperLens.exe`。便携版自带 Python 及依赖，使用 Windows 10/11 x64 和 .NET Framework 4.8。源码 ZIP 需按下方步骤构建。

1. 第一次打开点 **试跑示例**。离线运行，无需 API Key。
2. 点 **B9 多了 0.01**。12 行模拟数据里，第 9 行的 2.54 减去 2 应得 0.54，实填 0.55。再点第二项，看两张相同的合成纹理。
3. 点 **换一篇论文试试**。可以拖入随包的 `示例/demo.pdf`，检查从 PDF 提取的表格列和图片区域。
4. 按 F1 随时重看引导。点复核记录能继续查看过往批次。右上角导出 Markdown 或文本报告。

![数值差异，图中数据均为模拟](docs/demo-detail0.png)

<details><summary>查看新手引导、图像对照与浅色界面</summary>

![新手引导](docs/tutorial.png)

![图像对照](docs/demo-detail1.png)

![浅色模式](docs/light.png)

</details>

## 从图表到整篇论文

方法库的 **原片方法** 收录了 58 张带时间点的卡片，来自 46 条公开投稿与访谈。我们用 **GPT-6.3** 对耿同学的公开视频和访谈逐字分析，再把里面的查证动作整理成卡片。点击卡片可回到具体片段。切到 **综合清单**，可以按研究类型检查注册、伦理、选择性报告、代码、署名和同行评议等 16 个方向。[完整清单](skills/paper-data-audit/references/checklist.md) · [逐项记录与反证](skills/paper-data-audit/references/integrity.md)

随包内置 **paper-data-audit 3.0**。把 `skills/paper-data-audit/examples/` 里的两份模拟稿一起拖进应用。打开「全部线索」，查看哪里重合、哪个 DOI 被列了两次，以及两条 t 检验中哪一条无法用显示精度解释。点「论文」能查各篇实际读了多少材料。

![两份模拟稿的复核结果](docs/text-result.png)

## 用自己的材料

|你手上有|如何开始|需要留意|
|---|---|---|
|关键词或题名|输入英文关键词，选期刊与篇数，按 Enter|查标题和摘要。选择全部期刊可查数据库内的其他期刊|
|想看某本期刊|点查 Nature 或查 Science|主刊按期刊信息和 ISSN 核对。检索上限 100 篇|
|一批论文链接|粘贴 DOI、Nature 文章页、Science DOI 链接、PMCID 或 PubMed 文章链接|Shift + Enter 换行，一次最多 50 个标识|
|表格和图片|拖入文件或文件夹|按所在目录分组，只读根目录及一级子目录。XLSX、XLSM、UTF-8 CSV/TSV、PNG、JPEG、TIFF、WebP|
|论文文字稿|导入 UTF-8 TXT、Markdown 或文字层 PDF，一批最多 50 份|单篇和批内长段原文比对、参考表重复 DOI、常见 t 检验和 p 值一致性。没有外部查重库|
|PDF|选取或拖入，表图每份各自复核|前 60 页的规则数字文本与内嵌位图区域。没有 OCR，复杂表格、矢量图、扫描文字和附件可能未覆盖|

检索通过 [Europe PMC](https://europepmc.org/RestfulWebService) 和 [PMC 开放归档](https://pmc.ncbi.nlm.nih.gov/tools/cloud/) 完成。期刊快捷入口筛选收录的有补充材料的开放论文。指定标识可能只取得题录。出版版本和获开放许可的作者稿会区分标注，归档材料仍需与期刊当前页面核对。没有订阅授权，也无法保证每篇的附件都能读取。

在线检索最多 100 篇。桌面会在本机从本次取得的前 50 份开放 XML 提取文字，核对参考表能识别的 DOI。XML 行号对应派生文本，条目序号按 XML 顺序，可能与期刊页码和原编号不同。每批文字最多 200 万字符。明确需要联网查题录或更新记录时可使用 [Crossref 命令行工具](skills/paper-data-audit/references/citations.md)。研究设计、伦理、署名和评审需要原文、外部记录及人工核对。

## 让模型参与复核

选择左下角 **模型设置**。本地引擎始终先做匹配和计算。模型只对优先项给出解释、缺失信息和可核实的问题，不能修改客观检测数据。

- **DeepSeek / OpenAI**　选服务，填本人的 API Key，点保存并测试。预设 [deepseek-flash](https://api-docs.deepseek.com/quick_start/pricing/) 和 [gpt-5.4-mini](https://developers.openai.com/api/docs/models/gpt-5.4-mini)，可改为账号可用的模型。API 访问和聊天产品的订阅分开。
- **Codex CLI**　需要本机另装并登录。可指定 codex.exe。也可以把 [Skill 文件夹](skills/paper-data-audit) 放在项目的 `.agents/skills/` 中直接调用 `$paper-data-audit`。
- **兼容接口**　选择 Chat Completions 或 Responses，填带版本前缀的 API 根地址、模型 ID 和 Key。支持回环 HTTP 与远程 HTTPS。服务需能返回指定的 JSON 结构。
- Key 默认不保存。选择记住后使用 Windows 当前账户的 DPAPI 保护。不要把私人配置、报告和目录副本交给其他人，请分享未修改的发布包。
- 测试会发送一条合成数据。正文重合、引文与统计检查只使用本机规则。真实任务最多提交 5 条优先表图候选的节选、坐标和部分图注。图像需另选，最多给前两组图像候选配图。内容可能涉及隐私，外部服务可能收费。无优先表图项或试跑内置示例时不调用模型。

## 如何解释结果

`论文` 页签说明实际覆盖范围。桌面和简报最多展示 250 条线索，表图结果见 `audit.json`、本地详报和 `queue.csv`，正文、引文与统计结果见 `integrity.md`、`integrity.json`。本次有正文输入时才生成后两份文件。详报及其预览应放在同一目录。报告可能带有本机材料信息。

同一图像可以来自共享对照，固定差值可能来自校正，引用相同材料可能已经注明来源。请同时核对图注、方法、版本与更正公告。匹配条数和优先顺序不代表造假概率。程序不会替研究人员、编辑或机构裁决。

## 从源码构建

Windows x64 下使用 Python 3.11+ 和 PowerShell 7（pwsh）在仓库根目录运行。构建运行库需要联网，也可以[使用离线缓存](package/README.md)。

```powershell
python -B package/build_runtime.py
pwsh -NoProfile -File .\build.ps1
.\runtime\python.exe -B -X utf8 engine\bridge_test.py
.\runtime\python.exe -B -X utf8 skills\paper-data-audit\scripts\check_integrity.py
python -B package/portable.py --out ..\PaperLens-Windows-x64.zip
```

内置独立实现的 `paper-data-audit`。方法库的原片研读、程序规则和编辑判断分开标注，视频作者和期刊方未参与本项目，也未为其背书。见[第三方组件清单](package/THIRD_PARTY.md)。仓库未指定项目代码的开源许可证。
