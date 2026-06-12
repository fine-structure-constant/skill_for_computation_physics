# Manual And Report Pattern

Use this reference when writing `note.md` or a short user manual.

Write in Chinese unless the surrounding project is clearly English-only.

## Required Sections

```markdown
## 问题描述

用 2-4 句话说明物理/数值问题、输入参数、需要计算的量。

## 答题思路

说明模型、核心公式、算法步骤、边界/初始条件、随机种子或收敛准则。

## 代码结构

列出入口脚本和包内模块。说明每个文件负责什么，方便用户调试。

## 运行方法

给出可直接复制运行的命令。

## 输出文件

说明 CSV/NPY/JSON、PNG、日志分别保存在哪里，文件名参数含义是什么。

## 结果描述与讨论

总结图和数据呈现的物理或数值现象。指出误差来源、收敛性、采样不足或参数敏感性。

## 调试建议

说明如何改小规模快速运行，如何换 seed/步长/网格/学习率，如何定位不收敛或结果异常。
```

## Style

- Keep formulas concise and readable.
- Mention exact module names and entry scripts.
- Do not pretend expensive sweeps were run if only debug verification was run.
- Report limitations honestly, for example finite-size effect, sampling noise, truncation error, stability restriction, or local minimum.
