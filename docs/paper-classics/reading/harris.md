---
hide:
  - navigation
---

# Harris：词的“分布”不只是频率

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Distributional Structure*

Zellig S. Harris · 1954 · WORD · [原文 PDF](https://zelligharris.org/Distributional.Structure.pdf) · [出版记录](https://doi.org/10.1080/00437956.1954.11659520) · [论文索引](../../paper-library.md)

[直接比较：眼科医生和律师能互换吗？](#alternatives){ .paper-jump }

<span class="paper-scope">原文定位与中文精讲 · 非逐段译稿。点击各节页码查看原文图表和公式，页内图解及例题由课程编写。</span>

</div>

## §1：一个词出现了几次，和它出现在哪里 { #environment }

[原文定位 · 原刊第 146 页 · §1 · PDF 第 1 页](https://zelligharris.org/Distributional.Structure.pdf#page=1)

把十条“护士来了”和十条“老师讲课”分开统计，两个人物称呼都是十次。若只抄频次，二者就没有区别。Harris 在开篇追问的却是：每次出现时，哪些成分处在它的什么位置？

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 保留位置，再挖出一个空位</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">护士给病人换药</span><span>把“护士”拿走，留下「___ 给病人换药」。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">病人感谢护士</span><span>再拿走“护士”，得到「病人感谢 ___」。</span></div></div>
<figcaption>两个环境都有“病人”，但空位所处位置和其他共同出现的成分不同。“附近出现过病人”会抹平这种区别。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先规定单位是词，环境暂取同一句的其余成分。一次出现给出一种具体环境；把观察到的环境汇在一起，得到某个词在这批材料中的分布记录。论文讨论的单位不限于词，后面还处理语素、语音等层次。

</div>

## §1.1：为什么不能只为每个词抄一份清单？ { #classes }

[原文定位 · 原刊第 147 页 · 分类与简化 · PDF 第 2 页](https://zelligharris.org/Distributional.Structure.pdf#page=2)

如果“我看见了___”能填许多人名和物名，每个名字都抄一遍就很重复。可以先写一条能覆盖许多个体的类规则，再补写特定词的特殊搭配。论文关心的是怎样用较少、相互联系的陈述保留这些限制。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把下面三行看成三种调查问题。请受试者在空位填一个自然的词，事先不提示词义关系；再把填写结果与真实文本中的使用情况对照。这正好把 §1 的描述问题接到 [§3.6 的取材问题](https://zelligharris.org/Distributional.Structure.pdf#page=16)。

</div>

## §2：同一个空位能填进去，就等于意思相同吗？ { #alternatives }

[原文定位 · 原刊第 157 页 · 眼科医生与律师 · PDF 第 12 页](https://zelligharris.org/Distributional.Structure.pdf#page=12)

Harris 比较的是两种英语职业称谓和另一种职业之间的环境差别。原文中的 *oculist* 与 *eye-doctor* 可指同类专业人员，*lawyer* 则有些环境重合，有些不同。若只问某位律师有没有可能恰好做过某事，就偏离了文中的检验。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 假设采集到以下回答，每行可有多人作答</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">① 我预约了 ___</span><span>眼科医生、眼科大夫、律师</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">② 这位 ___ 查看了眼底</span><span>眼科医生、眼科大夫</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">③ 我要委托 ___ 出庭</span><span>律师</span></div></div>
<figcaption>课程自拟小样本。未列出的回答只是本轮未观察到，不能据此宣布某句不合语法。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

暂把每个环境只记一次，眼科医生的环境集合是 $A=\{1,2\}$，律师的是 $B=\{1,3\}$。用交集大小除以并集大小：

$$
J(A,B)=\frac{|A\cap B|}{|A\cup B|}=\frac13
$$

眼科医生与眼科大夫在这三行上为 1。这个 Jaccard 指标是课程加入的练习，不是 Harris 在文中提出的公式。原文反倒提醒我们：常见环境尚能近似，罕见环境很难穷尽，环境差别也不必等权。

</div>

## §3.3–3.4：相邻与可替换是两种关系 { #substitution }

[原文定位 · 原刊第 159 页 · 序列依赖与平行替换 · PDF 第 14 页](https://zelligharris.org/Distributional.Structure.pdf#page=14)

“给病人换药”里，“病人”和“换药”沿着话语先后出现。要比较“病人”和“患者”，却可以在同一个空位轮换。前一问考察单位怎样组合，后一问考察谁能够占据相同位置。频繁相伴的两个词未必能互换；很少同句出现的两个词却可能在不同句子里填同一种空位。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

再看 [§4.1，原刊第 162 页](https://zelligharris.org/Distributional.Structure.pdf#page=17)。把“孩子打碎了窗户”改成“窗户被孩子打碎了”，两个名词交换了线性位置，施事和受事却没有交换。只把名词对调而不作相应语法变化，得到的关系不是同一个。分布分析可以比较整组结构变化，而不必停在词袋统计上。

</div>

<details><summary>自测：“气温___了”能填“升高”和“降低”。两词是一对同义词吗？</summary><p>不是。它们在这个框架中都是合适的变化谓词，但方向恰好相反。再收集更多环境可以检验分布的相似程度，不能把这一次可替换直接解释成同义。</p></details>

## 出处与范围 { #credits }

Zellig S. Harris（1954），*Distributional Structure*，WORD 10(2–3)，146–162 页。[原刊记录](https://doi.org/10.1080/00437956.1954.11659520) · [Harris 文献档案原刊扫描件](https://zelligharris.org/Distributional.Structure.pdf)。中文例句、集合与图解为课程自拟，不把后来的词向量或相似度算法归给作者。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
