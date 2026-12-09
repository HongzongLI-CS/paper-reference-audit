# paper-reference-audit

**用 Ego 为论文逐条查证参考文献，用原引用键把修正带回 LaTeX。**

一条引文的 DOI 能打开，作者名单、版本和页码仍可能有误。把论文 PDF、LaTeX 工程或参考文献清单交给 Codex，`paper-reference-audit` 会按原稿顺序逐条检索，在每条记录旁列出原文、差异和可点击的核验来源。需要修稿时，再说一句「输出需要替换的 bib」即可。

## 看一条核验结果

假设稿件把 Underwood 的 *Interference and Forgetting* 引为 `Psychological Review, 64(1): 49`。这篇文章确实存在，作者、年份和卷期均吻合，问题在于只写了起始页。[出版记录](https://doi.org/10.1037/h0044616)

| 核验字段 | 原稿 | 核验结果 |
| --- | --- | --- |
| 页码 | `49` | `49–60` |
| BibTeX | `pages = {49}` | `pages = {49--60}` |

如果项目中这条文献的键是 `underwood1957interference`，生成的替换条目会保留这个键。换回 `.bib` 后，正文里的 `\cite{underwood1957interference}` 可以继续使用。

## 它会怎样处理难查的条目？

- **同一篇文章有几个版本。** 根据原稿引用的是预印本、会议版还是期刊版，核对该版本的作者顺序、年份和出版信息。会议举办年与论文集出版年可以分别列明。
- **两个来源给出不同卷页。** 并列展示数值和来源，再查论文首页、正式论文集或所引版次。仍无法裁定的字段会标为「待确认」。
- **只有 PDF，找不到引用键。** 技能会查找配套的 `.bib`、`.bbl` 或作者公开的 LaTeX 源码。无法确认的键会明确标为建议键。
- **要把更正用回论文。** 可以只导出确需更改的完整条目。附带的验证脚本可以逐字核对原引用键，调用 BibTeX 试编译，并显示实际排出的作者、页码与引文标签。[BibTeX 工作流程](references/replacement-bib.md)

## 安装

将仓库克隆为 Codex 个人技能目录下的 `paper-reference-audit` 文件夹。

**Windows PowerShell**

```powershell
git clone https://github.com/HongzongLI-CS/paper-reference-audit.git "$env:USERPROFILE/.codex/skills/paper-reference-audit"
```

**macOS / Linux**

```sh
git clone https://github.com/HongzongLI-CS/paper-reference-audit.git ~/.codex/skills/paper-reference-audit
```

自定义了 `CODEX_HOME` 时，将克隆目标换成该目录下的 `skills/paper-reference-audit`。在线逐条检索需要 Ego Lite 和 `ego-browser` 技能，在终端运行 `ego-browser skill` 可以查看本机的操作指南。使用附带的编译验证脚本时，还需 Python 3 和可在终端调用的 `bibtex`。[Ego Lite](https://lite.ego.app/)

## 在 Codex 中使用

将论文或工程附到聊天中，按需要选择一句即可。

> 用 $paper-reference-audit 逐条检查这篇论文的参考文献。每条给出核验来源，并列出需要我修改的地方。

> 根据刚才的核验报告，只输出需要替换的 .bib。保留工程里的原引用键，用论文的 .bst 试编译。

> 请重点复核报告里卷期和页码冲突的三条文献，说明各来源对应的版本。

长清单可以整理为可检索的本地 HTML 报告。核验过的记录可在后续修稿中复用。[技能说明](SKILL.md) · [BibTeX 验证脚本](scripts/validate_replacements.py)
