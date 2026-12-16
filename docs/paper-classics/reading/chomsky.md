---
hide:
  - navigation
---

# Chomsky：同一句话，三种模型分别能解释什么？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Three Models for the Description of Language*

Noam Chomsky · 1956 · IRE Transactions on Information Theory · [原文 PDF](https://chomsky.info/wp-content/uploads/195609-.pdf) · [出版记录](https://doi.org/10.1109/TIT.1956.1056813) · [论文索引](../../paper-library.md)

[跟着例（12）推一次成对计数](#counts){ .paper-jump }

<span class="paper-scope">原文定位与中文精讲 · 非逐段译稿。点击各节页码查看原文图表和公式，页内图解及例题由课程编写。</span>

</div>

## §1：把“能生成”和“很常见”分开 { #models }

[原文定位 · 摘要和 §1 · PDF 第 1 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=1)

假设面前有三位分析者。第一位每向前读一个符号，就在有限个状态中切换；第二位允许把句子分成能继续展开的成分；第三位还能说明一种结构怎样与另一种结构相联系。论文比较它们时，关心的不仅是能否写出某个句子，还关心能否用同一套有限规则排除不该生成的串、解释不同读法。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

翻到 [§2.4 的（14）和（15）](https://chomsky.info/wp-content/uploads/195609-.pdf#page=4)。设想两句此前都没有在你的材料中出现，你仍可能判断一句的句法比另一句自然。语料中出现零次，不足以判决一个串不合语法。这不等于概率估计对预测或词性标注毫无用处。

</div>

## §2：远隔得很长，和需要数到任意大，是两件事 { #counts }

[原文定位 · 例（12）与（13） · PDF 第 3 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=3)

第一个形式语言只接受若干个 a 后接同样多的 b。限定至少一对。合法的有 ab、aabb、aaabbb；aab、aabbb 和 aba 都不合法。核心难点是读到 b 时到底欠几笔，而不是两个符号离得远。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 同一个尾巴 bb，三个不同起点</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">前缀 a</span><span>a + bb → abb，b 多了一个。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">前缀 aa</span><span>aa + bb → aabb，恰好配完。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">前缀 aaa</span><span>aaa + bb → aaabb，还差一个 b。</span></div></div>
<figcaption>课程证明示意：前缀不同，所需的精确后缀也不同。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把原文例（12）第一项写成 $L=\{a^n b^n:n\ge 1\}$。下面用一个更便于手推的确定有限自动机论证，而非照抄原文的依赖集论证。

若机器只有 $k$ 个状态，让它分别读完一到 $k+1$ 个 a。因为前缀数多于状态数，必有两个不同长度 $i<j$ 落在同一个状态。此时给它们同样的 $b^i$，机器以后的经历完全一样，却应当接受 $a^i b^i$ 并拒绝 $a^j b^i$。矛盾。

若任务只是检查中间夹任意多个 x 的串是否以 a 开始、以 b 结束，有限状态就够了。不要把“有限状态”误记成“只能管住相邻几个词”。

</div>

## §3：递归改写把计数藏在哪里？ { #rules }

[原文定位 · 式（29）与相邻论证 · PDF 第 7 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=7)

用 S 表示尚未展开的部分，说好它要么直接变成 ab，要么在两边各添一个符号，把同样的问题留在中间。下面是对这条思路的课程重写。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

规则：$S\rightarrow ab$ 或 $S\rightarrow aSb$。

$$
S\Rightarrow aSb\Rightarrow aaSbb\Rightarrow aaabbb
$$

每多用一次第二条规则，就同时留下一个 a 和一个待配的 b。无论递归多少层，最终两边数量总相等。反过来，想生成 $n$ 对，只需用 $n-1$ 次递归规则、一次终止规则。这同时说明了不会多生成，也不会漏掉目标串。

</div>

## §5：同样的表面成分，谁做了动作？ { #ambiguity }

[原文定位 · 例（49）–（51）；另见 PDF 第 12 页 · PDF 第 11 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=11)

读例（49）时，先不急着翻译。看动名词后面的 *hunters*：猎人是开枪的人，还是被射击的对象？相邻两个例子把这两个角色分别凸显出来。Chomsky 要比较的，是同样一种表层轮廓能否自然对应到不同的生成来源。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 把英语的歧义拆成两句汉语</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">猎人是施事</span><span>猎人开了枪。动作由猎人发出。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">猎人是受事</span><span>有人向猎人开枪。猎人是动作指向的对象。</span></div></div>
<figcaption>课程释义。两条箭头所追踪的是语义角色，不是两个不同的词序。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

论文在这里把转换作为描述这些系统关联的工具。上文的成对计数是关于特定形式语言的论证；这里则要比较英语材料的分析是否简洁、有解释力。前者并不能单独证明每一种英语歧义只有转换分析才能处理。

</div>

<details><summary>自测：如果只要求识别最多三对的 ab、aabb、aaabbb，还能用有限状态机吗？</summary><p>能。可以为三个前缀分别保留状态，再按尚需的 b 数量倒数。此前的反证依赖 n 没有统一上界；限制到三对后，不再需要无限多种记忆。</p></details>

## 出处与范围 { #credits }

Noam Chomsky（1956），*Three Models for the Description of Language*，IRE Transactions on Information Theory 2(3)，113–124 页。[正式记录](https://doi.org/10.1109/TIT.1956.1056813) · [作者网站扫描本](https://chomsky.info/wp-content/uploads/195609-.pdf)。按 PDF 页码与原文例号定位；示意图、确定有限自动机反证及改写记号为课程重构。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
