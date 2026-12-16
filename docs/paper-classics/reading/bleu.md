---
hide:
  - navigation
search:
  boost: 0.4
---

# BLEU：只译对两个词，也能拿满分吗？

<span class="classic-study-marker" hidden></span>

**把一整句只译成 of the，两个词都能命中参考译文。这种高精确率，应该相信吗？**

<div class="paper-intro" markdown="block">

Kishore Papineni, Salim Roukos, Todd Ward & Wei-Jing Zhu (2002). *ACL 2002*, 311–318. [*BLEU: a Method for Automatic Evaluation of Machine Translation*](https://aclanthology.org/P02-1040/).

[阅读英文原文 PDF](https://aclanthology.org/P02-1040.pdf) · 节选对读：修正精确率、长度惩罚、实验与人工评价。原论文的图 1–7、表 1–2 和核心公式均在对应段下，完整正文见 PDF。

</div>

## 1　反复写同一个词：为什么命中七次只能算两次？

<div class="cl-parallel-pair" id="bleu-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">原文节选 · §2.1 · PDF 第 2 页</a></p>

To compute this, one first counts the maximum number of times a word occurs in any single reference translation.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

计算这个量时，先检查各份参考译文，找出一个词在任意一份参考译文中出现次数的最大值。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把例 2 的候选译文写在纸上：*the the the the the the the*。忽略大小写，第一份参考中 *the* 出现两次，第二份只出现一次。

| 候选词 | 参考 1 | 参考 2 | 允许匹配 | 候选中实际出现 |
| --- | ---: | ---: | ---: | ---: |
| the | 2 | 1 | 2 | 7 |

为什么上限不是 3？两份参考是**同一句话的两种译法**，不是要接起来的两段文字。取最多的那一份，再对候选计数截断。记 $g$ 为连续的 $n$ 个词，$C$ 为候选、$R_j$ 为第 $j$ 份参考：

$$
m(g)=\min\left(\mathrm{count}_C(g),\max_j\mathrm{count}_{R_j}(g)\right).
$$

所以分子计 2，分母仍计 7，一元修正精确率是 $2/7$。继续检查相邻两个词：七个词形成六个 *the the*，参考里一次也没有，二元精确率是 $0/6$。分母没有截短，否则重复的词反而不用付代价。

</div>

## 2　多句译文：先逐句匹配，再汇总计数

<div class="cl-parallel-pair" id="bleu-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">原文节选 · §2.1.1 · PDF 第 3 页</a></p>

We first compute the $n$-gram matches sentence by sentence. Next, we add the clipped $n$-gram counts for all the candidate sentences and divide by the number of candidate $n$-grams in the test corpus to compute a modified precision score, $p_n$, for the entire test corpus.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们先逐句计算 $n$ 元片段的匹配情况。再把所有候选句经过截断的 $n$ 元片段计数相加，除以测试语料中候选 $n$ 元片段的总数，算出整份测试语料的修正精确率 $p_n$。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

自设两句已经分好词的译文：

| 句号 | 候选 | 参考 | 一元匹配 | 二元匹配 |
| --- | --- | --- | ---: | ---: |
| 甲 | 请 入场 | 请 依次 入场 | 2/2 | 0/1 |
| 乙 | 明天 上午 九点 准时 到 教室 | 明天 上午 八点 准时 到 会场 | 4/6 | 2/5 |

乙的相邻词中只有“明天 上午”和“准时 到”连着命中。合起来 $p_1=(2+4)/(2+6)=0.75$，$p_2=(0+2)/(1+5)=1/3$。如果直接平均两个一元精确率，会得到约 0.833；那等于让两词短句和六词长句各占一半。也不能跨句把“入场 明天”拼成一个二元片段。

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=3">论文原件 · 图 1 · PDF 第 3 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 1原件" markdown="block">

![人译与机译从一元到四元的修正精确率对照](../../assets/images/paper-originals/bleu/fig1.webp)

</div>

<figcaption>先看同一组柱子的高度差，再沿横轴看较长片段有多难匹配。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=4">论文原件 · 图 2 · PDF 第 4 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 2原件" markdown="block">

![两个人工译本和三个机器系统在不同长度片段上的表现](../../assets/images/paper-originals/bleu/fig2.webp)

</div>

<figcaption>H1、H2 是人译，S1–S3 是机器系统。注意右边的四元精确率整体比一元小得多。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

如果把四组高度直接相加，数值较大的一元项容易支配结果。作者改为对各阶精确率取对数后加权平均。一个直观差别是：从 0.4 降至 0.2 和从 0.04 降至 0.02，绝对差相差十倍，但两次都是减半，给对数带来的变化相同。

</div>

## 3　截断挡得住重复，挡不住少译

<div class="cl-parallel-pair" id="bleu-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">原文节选 · §2.2 · 例 3 · PDF 第 4 页</a></p>

Because this candidate is so short compared to the proper length, one expects to find inflated precisions: the modified unigram precision is 2/2, and the modified bigram precision is 1/1.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

与本应有的长度相比，这个候选译文实在太短，精确率自然会虚高：修正后的一元精确率为 2/2，二元精确率为 1/1。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

这正是开头那句 *of the*。两个词和一个词对都能找到，漏掉的其余内容没有进入精确率的分母。这里两个满分只指一元和二元，不能据此说标准四阶 BLEU 已经满分。

</div>

<div class="cl-parallel-pair" id="bleu-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">原文节选 · §2.3 · PDF 第 5 页</a></p>

We take the geometric mean of the test corpus’ modified precision scores and then multiply the result by an exponential brevity penalty factor.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们对测试语料各阶修正精确率取几何平均，再把结果乘以一个指数形式的短译惩罚因子。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=5">论文原件 · 长度惩罚与 BLEU 公式 · PDF 第 5 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="长度惩罚与 BLEU 公式原件" markdown="block">

![原文给出的 BP 分段函数、BLEU 乘积形式和对数形式](../../assets/images/paper-originals/bleu/eq.webp)

</div>

<figcaption>c 是候选总长度；每句挑长度最接近候选句的参考，再把这些参考长度相加，得到 r。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

当 $c>0$ 且各阶精确率都为正，可以把原式写成：

$$
\mathrm{BP}=\exp\left(\min(0,1-r/c)\right),\qquad
\mathrm{BLEU}=\mathrm{BP}\exp\left(\sum_{n=1}^N w_n\log p_n\right).
$$

**把上面两句接着算完。** 原文基线用四阶等权；这里先做二阶等权，便于手算。候选共 $2+6=8$ 词，参考共 $3+6=9$ 词，所以 $\mathrm{BP}=e^{-1/8}\approx0.8825$。几何平均为 $\sqrt{0.75\times(1/3)}=0.5$，二阶 BLEU 约为 **0.4412**，换成百分制记作 44.12。长度惩罚在汇总后算一次，不是给每个短句各打一次折。

如果改回四阶，这个自设例子的三元匹配数已经是 0。未平滑的几何平均因此为 0；实现时要在取对数前处理零值。如果某一阶连候选片段都没有，分母也会是 0，不能把这种情况和“有片段但无匹配”混成一个算式。

</div>

## 4　表 1 和表 2：同一个系统为什么有两个分数？

<div class="cl-parallel-pair" id="bleu-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">原文节选 · §3 · PDF 第 6 页</a></p>

Note that the numbers in Table 1 are the BLEU metric on an aggregate of 500 sentences, but the means in Table 2 are averages of the BLEU metric on aggregates of 25 sentences.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

注意，表 1 的数值是把 500 句合起来算出的 BLEU；表 2 的均值则是每 25 句合起来算一个 BLEU，再把这些分数平均。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=6">论文原件 · 表 1 · PDF 第 6 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 1原件" markdown="block">

![500 句汇总，系统 S2 为 0.0829，S3 为 0.0930](../../assets/images/paper-originals/bleu/table1.webp)

</div>

<figcaption>在两份参考的条件下，S3 比 S2 高 0.0101。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=6">论文原件 · 表 2 · PDF 第 6 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 2原件" markdown="block">

![分成二十块后 S2 均值 0.081，S3 均值 0.090，配对 t 为 3.4](../../assets/images/paper-originals/bleu/table2.webp)

</div>

<figcaption>读 t 行要与左侧相邻系统配对。例如 3.4 比较的是 S3 与 S2。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先汇总再做除法、取对数和长度惩罚，与先算二十个分数再平均，结果一般不相等。分块还有一个用途：把同一批句子交给两个系统，逐块计算分差，检查优势是否稳定。这里的 20 个观察单位是语料块，不是评委，更不是 500 次独立的整套测试。

</div>

## 5　评委实际读了多少句？

<div class="cl-parallel-pair" id="bleu-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">原文节选 · §4 · PDF 第 6 页</a></p>

We paired each source sentence with each of its 5 translations, for a total of 250 pairs of Chinese source and English translations.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

每个源句都分别与它的五个译本配对，共得到 250 对中文源句和英文译文。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

反过来一除：250 ÷ 5 = **50 个源句**，只抽取了前面 500 句的一部分。英语单语组和中英双语组各 10 人。单语组仅凭英文的可读性和流畅性判断。比较两组的结果时，先看两个人类译本 H2 与 H1。

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=7">论文原件 · 图 3 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 3原件" markdown="block">

![单语组 H2 减 H1 平均分差 0.535，区间为 0.400 至 0.670](../../assets/images/paper-originals/bleu/fig3.webp)

</div>

<figcaption>单语组的最后一组区间完全在零以上。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=7">论文原件 · 图 4 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 4原件" markdown="block">

![双语组 H2 减 H1 平均分差 0.038，区间为负 0.069 至 0.145](../../assets/images/paper-originals/bleu/fig4.webp)

</div>

<figcaption>双语组的区间跨过零。这不证明两个译本完全等好，只是这次比较不足以清楚地区分它们。</figcaption>
</figure>

<div class="cl-parallel-pair" id="bleu-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=7">原文节选 · §5 · PDF 第 7 页</a></p>

Figure 5 shows a linear regression of the monolingual group scores as a function of the BLEU score over two reference translations for the 5 systems.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 5 给出五个系统的线性回归：用基于两份参考译文算出的 BLEU 分数，解释单语组的评分。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=7">论文原件 · 图 5 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 5原件" markdown="block">

![单语组系统分数与 BLEU 的回归，相关系数为 0.99](../../assets/images/paper-originals/bleu/fig5.webp)

</div>

<figcaption>红菱形是实际组评分，蓝点是拟合值。一个系统一个点，并非一句话一个点。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=7">论文原件 · 图 6 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 6原件" markdown="block">

![双语组系统分数与 BLEU 的回归，相关系数为 0.96](../../assets/images/paper-originals/bleu/fig6.webp)

</div>

<figcaption>对照图 5，双语组对两个人译系统的评分更接近。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=8">论文原件 · 图 7 · PDF 第 8 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 7原件" markdown="block">

![三种评分分别按各自范围归一化后，以 S1 为 0、H2 为 1 比较](../../assets/images/paper-originals/bleu/fig7.webp)

</div>

<figcaption>看 H1 的高度：同样的五个系统，即便总排序相近，对差距的判断也不一样。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

论文报告的 0.99 和 0.96 是五个系统汇总分的相关系数。它们不能告诉你一句话译对了百分之多少。回看“明天上午九点”那句，哪怕把地点改对了、字面重合再升高，迟到一小时的风险仍然存在。研究时间、人物、否定这类关键信息时，应把这些错误单独标出来，再和 BLEU 一起报告。

</div>

<details><summary>自测：给同一份候选增加一份长度完全相同、措辞不同的参考，BLEU 一定提高吗？</summary><p>不一定。各片段的匹配上限不会降低；若新参考与原参考同长，长度惩罚不变。但若它没提供新的有效匹配，分数仍可原地不动。比较不同系统时要固定参考集合、分词、大小写、阶数和平滑规则。</p></details>

**来源与许可**　Kishore Papineni, Salim Roukos, Todd Ward & Wei-Jing Zhu (2002). *ACL 2002*, 311–318. [*BLEU: a Method for Automatic Evaluation of Machine Translation*](https://aclanthology.org/P02-1040/). [论文原件](https://aclanthology.org/P02-1040.pdf) © 2002 Association for Computational Linguistics。依 [ACL 许可说明](https://aclanthology.org/faq/copyright/)，本页所选英文、原图表、公式及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业性使用、相同方式共享，不适用仓库的 MIT 许可。英文按原版校正扫描识别及断行，图表裁自原页，中文为课程译注，并非作者或 ACL 的官方译本。

[返回 20 篇经典论文](../index.md)
