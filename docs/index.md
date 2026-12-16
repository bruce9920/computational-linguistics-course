---
title: 从一句汉语开始学计算语言学
description: 免费中文计算语言学自学课，六个模块、24 讲，从汉语歧义和词频手算到神经网络、论文精读和独立研究。
template: course-home.html
hide:
  - toc
---

<section class="cl-syntax-band md-typeset" aria-labelledby="_1" data-cl-home-syntax markdown="block">
<div class="cl-syntax-layout" markdown="block">

<div class="cl-syntax-copy" markdown="block">

<div class="cl-syntax-eyebrow">中文开放课程 · 24 讲 · 6 个模块</div>

# 从一句汉语开始，<br><span>学计算语言学</span> {#_1}

从语言的结构出发，用数据、模型和实验检验你的解释。
{ .cl-syntax-intro }

<div class="cl-syntax-actions" markdown="block">

[开始第 1 讲](01-introduction.md){ .md-button .md-button--primary }
[切换语境，试一试](01-introduction.md#try-ambiguity){ .cl-syntax-try }

</div>

<span class="cl-syntax-meta">第 1 讲约 35–40 分钟 · 不用注册或安装软件</span>

</div>

<div class="cl-syntax-art" role="img" aria-label="“机器读懂语言”的句法结构：句子分为名词短语“机器”和动词短语“读懂语言”；后者又分为动词“读懂”和名词短语“语言”。">
<svg class="cl-syntax-tree" viewBox="0 0 530 365" aria-hidden="true">
<defs><pattern id="cl-syntax-grid" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" fill="none" stroke="#b3cdbc" stroke-opacity=".18" stroke-width=".7"/></pattern></defs>
<rect x="0" y="0" width="530" height="365" fill="url(#cl-syntax-grid)" opacity=".53"/>
<path class="register" d="M8 36h17m-17 2v-9m497 7h17m0-7v9M8 326h17m-17-4v8m497-4h17m0-4v8M0 244h530M0 331h530"/>
<text x="9" y="24" class="index">FIG. 01</text>
<text x="521" y="353" class="index" text-anchor="end">PHRASE STRUCTURE</text>
<g class="register-fill"><text x="522" y="24" class="index" text-anchor="end">1956 / ARCHIVE</text></g>
<path class="branch main high" pathLength="1" d="M107 125V110Q107 103 115 103H270Q279 103 279 95V77"/>
<path class="branch main high" pathLength="1" d="M366 125V110Q366 103 358 103H286Q279 103 279 95V77"/>
<path class="branch mid" pathLength="1" d="M277 228V202Q277 195 285 195H358Q366 195 366 187V159"/>
<path class="branch mid" pathLength="1" d="M454 228V202Q454 195 446 195H374Q366 195 366 187V159"/>
<path class="branch low" pathLength="1" d="M107 277V159"/>
<path class="branch low" pathLength="1" d="M277 277V256"/>
<path class="branch low" pathLength="1" d="M454 277V256"/>
<g class="top"><rect class="root" x="227" y="43" width="104" height="34" rx="4"/><text class="caption root-type" x="279" y="66" text-anchor="middle">S · 句子</text></g>
<g class="groups">
<rect class="node" x="43" y="125" width="128" height="34" rx="4"/><text class="caption" x="107" y="148" text-anchor="middle">NP · 名词短语</text>
<rect class="node" x="302" y="125" width="128" height="34" rx="4"/><text class="caption" x="366" y="148" text-anchor="middle">VP · 动词短语</text>
</g>
<g class="term-label">
<rect class="node" x="230" y="228" width="94" height="28" rx="4"/><text class="caption" x="277" y="248" text-anchor="middle">V · 动词</text>
<rect class="node" x="390" y="228" width="128" height="28" rx="4"/><text class="caption" x="454" y="248" text-anchor="middle">NP · 名词短语</text>
</g>
<g text-anchor="middle"><rect class="wordplate" x="50" y="277" width="114" height="51" rx="3"/><rect class="wordplate" x="220" y="277" width="114" height="51" rx="3"/><rect class="wordplate" x="397" y="277" width="114" height="51" rx="3"/>
<text class="glyph" x="107" y="313">机器</text><text class="glyph" x="277" y="313">读懂</text><text class="glyph" x="454" y="313">语言</text></g>
</svg>
</div>

<div class="cl-syntax-caption" markdown="block">

[读经典：乔姆斯基，1956](paper-classics/reading/chomsky.md){ .cl-syntax-reference }
<button type="button" class="cl-syntax-replay" data-cl-syntax-replay hidden>重播句法树</button>

</div>

</div>
</section>

<!-- cl-course-home-body -->

## 学习路径

选一个目前想做的任务。系统学习按[课程大纲](course-outline.md)，下面是试学入口。

<div class="grid cards cl-home-paths" markdown="block">

-   **第一次学：从歧义到预测**

    ---

    第 1 讲 · 从两种切分开始，不需要先学 Python。

    [从第 1 讲开始](01-introduction.md)

-   **会一点 Python：比较三个分类器**

    ---

    校园通知分类 · 改一个特征，找出一条误报和一条漏报。

    [开始通知分类项目](classification-project.md)

-   **想做小研究：检查一句话的证据**

    ---

    证据核查 · 先自己判断，再和程序对照，说明证据在哪。

    [做证据核查实验](evidence-checker.md)

</div>

[看完整试学路线与先修建议](learning-guide.md#routes)

## 六大课程模块

24 讲核心讲义按 24 周编排。以上路线可以选读，遇到先修知识缺口再按[学习指南](learning-guide.md)回补。项目和拓展实验另列，不计入讲数。

| 模块 | 讲次 | 从哪个问题入手？ |
|---|---:|---|
| [语言与形式化](modules/module-01.md) | 1–4 | 怎样把一句话变成可计算的对象？ |
| [统计计算语言学](modules/module-02.md) | 5–9 | 遇到训练时没见过的词对，怎样给概率？ |
| [语言学分析](modules/module-03.md) | 10–13 | 同一个词在不同语境中指什么？ |
| [机器学习与神经网络](modules/module-04.md) | 14–18 | 反义词为什么也能有相似的词向量？ |
| [大语言模型](modules/module-05.md) | 19–21 | 生成概率高的回答，证据也充分吗？ |
| [论文阅读与独立研究](modules/module-06.md) | 22–24 | 少数样本会不会改变研究结论？ |

## 课程导航

[经典论文精读 · 从原文复算一条证据](paper-library.md) · [实验与代码实践](notebooks.md) · [练习与参考答案](exercises.md) · [综合项目](projects.md) · [学习指南](learning-guide.md)

## 项目说明

这是一个持续维护的个人学习项目。遇到算例对不上、代码跑不通，或有更好的汉语例子，欢迎[提交反馈](https://github.com/bruce9920/computational-linguistics-course/issues/new)。请附页面链接和你看到的结果。

[GitHub 仓库](https://github.com/bruce9920/computational-linguistics-course) · [项目说明与参考资料](about.md)
