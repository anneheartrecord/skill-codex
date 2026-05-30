[English](./README_EN.md)

# de-ai-flavor

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Language](https://img.shields.io/badge/language-Markdown-lightgrey.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-orange.svg)

一个 Claude Code skill，用来去除文章 / 推文 / Markdown 的 AI 味，按你自己的文风重写。

## 这个 skill 解决什么问题

AI 写出来的东西通常有这些特征：

- 段落工整、对仗、三段并列
- 大量过渡词：然而、因此、综上、不仅
- 每段都收一个金句
- 通篇在抽象层飘，没有具体细节
- 1234 编号列表 + markdown 表格做总结

这些特征加在一起，读者一眼就知道是机器写的。这个 skill 把上面 6 类问题逐条扫出来，然后按 5 条强制动作重写。

## 工作流程

```
原稿 ──► Step 0 加载文风文件
       │
       ▼
       Step 1 诊断 6 类 AI 味问题
       │
       ▼
       Step 2 应用 A-E 五条强制动作
       │
       ▼
       Step 3 检查抽象-具体切换
       │
       ▼
       Step 4 输出 before/after 对比
       │
       ▼
       Step 5 等用户确认后覆盖
```

## 5 条强制动作

- **A. 从具体场景开头**：日期、数字、感受、动作。不要从抽象主题切入。
- **B. 打破对称结构**：超过 2 个并列就拆掉一个，让结构"残一点"。
- **C. 每段插入"我"的破绽**：犹豫、自嘲、矛盾、修正。通篇干净 = 通篇假。
- **D. 结尾不收金句**：让最后一句安静地落下。
- **E. 删掉过渡词**：然而、因此、不仅、更重要的是、综上、说到底。

## 抽象-具体切换原则

AI 味的最深层原因是**抽象级别太一致**。真人写作会在抽象和具体之间反复切。

每段写完都问一句：这段是抽象的还是具体的？连续两段抽象，就要砸一个细节进去。

## 安装

1. 把这个仓库 clone 到 Claude Code 的 skills 目录：

```bash
git clone https://github.com/anneheartrecord/de-ai-flavor.git ~/.claude/skills/de-ai-flavor
```

2. 创建你自己的**文风文件**（见 `examples/style-profile-example.md`），放在：

```
~/.claude/projects/<your-project-slug>/memory/writing_style.md
```

3. 修改 `SKILL.md` 里 Step 0 的路径，指向你自己的文风文件。

## 使用

在 Claude Code 里直接说：

- "用 de-ai-flavor 处理这篇"
- "去 AI 味"
- "打磨一下，再像我一点"

Claude 会按上面的 5 步流程跑，先给你 before/after 对比，等你确认后才覆盖原文件。

## 文风文件长什么样

不要直接复制别人的文风文件。文风是你自己的，必须从你已发的 3-5 篇代表作里归纳。

`examples/style-profile-example.md` 给了一个完整模板，可以直接照着结构填。

## 为什么不直接用 prompt 一次性重写

试过的话会发现，单 prompt 重写出来的稿子仍然有 AI 味，只是换了一种 AI 味。

这个 skill 强制走"先诊断、再分步改、再切换检查、再 diff、再确认"五步，目的是让 AI 自己看见自己写的 AI 八股，并按可执行的动作改写，而不是凭"感觉"重写。

## License

MIT
