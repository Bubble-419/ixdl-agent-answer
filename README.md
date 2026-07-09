# ixdl-agent-answer

基于《交互设计语言 (IxDL)》的结构化问答技能。自动对读者提问进行意图分类，按预设框架输出回答，严格基于书本内容。

## 依赖

本技能**需要配合 ixdl-interaction-design 知识库**才能工作。知识库包含：

```
ixdl-interaction-design/
├── chapters/
│   ├── ch01-prologue.md
│   ├── ch02-basic-mechanisms.md
│   ├── ch03-combination-extension.md
│   ├── ch04-control-forms.md
│   ├── ch05-meaning-multimodal.md
│   ├── ch06-perspective.md
│   ├── ch07-framework.md
│   └── ch08-practice.md
├── glossary.md
├── patterns.md
├── cheatsheet.md
└── SKILL.md
```

以及原始书籍 .docx 文件：

- `1 序篇：基础概念.docx`
- `2 第一二篇：交互机制.docx`
- `3第三四篇：控件形态.docx`
- `4 视角.docx`
- `6 框架.docx`
- `7 实践.docx`

## 版权说明

**知识库文件（chapters/、原始 .docx）因包含《交互设计语言》书籍内容，受版权保护，不上传至此仓库。** 请自行从合法渠道获取书籍后，使用配套工具生成知识库。

## 安装

1. 确保已安装 Claude Code
2. 准备好 ixdl-interaction-design 知识库（置于项目 `.codex-skills/` 目录下）
3. 安装本技能：

```bash
# 从 .skill 文件安装
claude plugin install ixdl-agent-answer.skill

# 或手动安装：将 SKILL.md 放到项目或用户的 skills 目录
mkdir -p .codex-skills/ixdl-agent-answer
cp SKILL.md .codex-skills/ixdl-agent-answer/
```

## 目录结构（安装后）

```
.codex-skills/
├── ixdl-interaction-design/   ← 知识库（需自行准备，不上传）
│   ├── chapters/
│   ├── glossary.md
│   ├── patterns.md
│   ├── cheatsheet.md
│   └── SKILL.md
└── ixdl-agent-answer/         ← 本技能
    └── SKILL.md
```

## 使用

安装后自动触发。直接向 Claude 提出 IxDL 相关的交互设计问题即可，例如：

- "什么是缓冲式越界切换？"
- "捏合缩放和双击缩放各有什么优劣？"
- "帮我分析一下小红书双击点赞这个交互"
- "我们 App 里用户经常误触删除按钮，怎么优化？"

也可手动调用：`/ixdl-agent-answer`

## 能力

- 16 种意图自动分类
- 每种意图对应结构化输出框架
- 严格基于书本内容，边界外明确告知
- 支持中英文查询

## 许可

MIT
