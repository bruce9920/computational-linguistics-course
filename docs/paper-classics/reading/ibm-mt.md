---
hide:
  - navigation
search:
  boost: 0.22
---

# IBM 翻译模型：没有词对词标注，词典从哪里来？

<span class="classic-study-marker" hidden></span>

**只知道两句话互为译文，能不能学到其中哪些词互相对应？**

<div class="paper-intro" markdown="block">

Peter F. Brown, Stephen A. Della Pietra, Vincent J. Della Pietra & Robert L. Mercer (1993). *Computational Linguistics*, 19(2), 263–311. [*The Mathematics of Statistical Machine Translation: Parameter Estimation*](https://aclanthology.org/J93-2003/).

[阅读英文原文 PDF](https://aclanthology.org/J93-2003.pdf) · 章节对读：第 4 节式（4）及其上下文、**第 4.1 节 Model 1 全节**（原刊 270–273 页，式 5–18）。翻译方向、对齐、后续模型和训练结果为节选，共选录 4 幅图、1 个表，非全篇译本。双栏共用的公式列在译文下方，粗体小写字母表示整串。

</div>

## 1　要把法语译成英语，为什么先算反方向？

<div class="cl-parallel-pair" id="ibm-mt-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=2">原文节选 · §2 · PDF 第 2 页</a></p>

Given a French string $f$, the job of our translation system is to find the string $e$ that the native speaker had in mind when he produced $f$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

给定一个法语串 $f$，翻译系统的任务是找出说话者说出 $f$ 时心中所想的那个英语串 $e$。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先把作者的设想当作一个猜谜游戏。你只听到法语，想反推说话者心中的英语。设两个候选的流畅程度不同，与眼前法语的对应程度也不同。该信哪一个？

$$
P(e\mid f)=\frac{P(e)P(f\mid e)}{P(f)}.
$$

这是原文式（1）。$P(e)$ 问英语本身有多常见，$P(f\mid e)$ 问假如英语是这句，出现眼前法语的概率有多大。对同一个 $f$，分母不随候选改变，比较分子即可。下面是教学假数：

| 英语候选 | $P(e)$ | $P(f\mid e)$ | 乘积 |
| --- | ---: | ---: | ---: |
| 甲 | 0.1 | 0.8 | 0.08 |
| 乙 | 0.4 | 0.3 | 0.12 |

只按第二个因子选甲，合起来却选乙。本文花最多笔墨估计的是第二个因子。记住这个方向，下面的图才不会看反。

</div>

## 2　句子配成对了，词却没有

<div class="cl-parallel-pair" id="ibm-mt-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=4">原文节选 · §3 · PDF 第 4 页</a></p>

In Figure 1 each French word is connected to exactly one English word, but more general alignments are possible and may be appropriate for some translations.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 1 中，每个法语词都恰好连到一个英语词。不过，对齐还可以有更一般的形式，有些译文用这些形式来表示或许更恰当。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=5">论文原件 · 图 1 · PDF 第 5 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 1原件" markdown="block">

![英语 implemented 同时连到法语 mis、en、application](../../assets/images/paper-originals/ibm-mt/fig1.webp)

</div>

<figcaption>从下往上读，每个法语词只有一条线；从上往下读，一个英语词可以有多条线，也可以没有。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=5">论文原件 · 图 3 · PDF 第 5 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 3原件" markdown="block">

![英语四个词与法语两个词以词组为单位相连](../../assets/images/paper-originals/ibm-mt/fig3.webp)

</div>

<figcaption>把没有钱译成贫困潦倒时，整组对应自然，硬把每个词拆开配对反而困难。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

图 1 的 *implemented* 对应三个词，而 *And* 没有法语对应词。这不妨碍我们给第 $j$ 个法语词记一个整数 $a_j$，表示它连到英语第几个词。图 3 的交汇线却提醒我们：一个整数不够描述所有真实翻译关系。

两句话是语料库给的，线是模型猜的。用 $a$ 记整套连线。要算这句法语出现的概率，不能只认最像的那张图，得把所有能生成它的连线方案都算进去：

$$
P(f\mid e)=\sum_a P(f,a\mid e).
$$

“求和”用于算整句概率；“选最高的一项”用于画出一张最可能的对齐图。两种任务不能混用。

</div>

## 3　模型 1：把一次出现拆成几份证据

### 先看式（4）：哪些信息后来被舍弃了？

<div class="cl-parallel-pair" id="ibm-mt-pair-text-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4 · PDF 第 8 页</a></p>

The sum here, like all subsequent sums over $\mathbf{a}$, is over the elements of $\mathcal{A}(\mathbf{e},\mathbf{f})$. We restrict ourselves in this section to alignments like the one shown in Figure 1 where each French word has exactly one connection. In this kind of alignment, each cept is either a single English word or it is empty. Therefore, we can assign cepts to positions in the English string, reserving position zero for the empty cept.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这里的求和，同下文所有对 $\mathbf{a}$ 的求和一样，遍历的是 $\mathcal{A}(\mathbf{e},\mathbf{f})$ 中的元素。本节只考虑图 1 那样的对齐：每个法语词都恰有一条连线。在这类对齐中，每个对应单位（cept）要么是单个英语词，要么为空。因此可以把对应单位分配给英语串中的各个位置，保留位置 0 给空的对应单位。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4 · PDF 第 8 页</a></p>

If the English string, $\mathbf{e}=e_1^l\equiv e_1 e_2\ldots e_l$, has $l$ words, and the French string, $\mathbf{f}=f_1^m\equiv f_1 f_2\ldots f_m$, has $m$ words, then the alignment, $\mathbf{a}$, can be represented by a series, $a_1^m=a_1a_2\ldots a_m$, of $m$ values, each between 0 and $l$ such that if the word in position $j$ of the French string is connected to the word in position $i$ of the English string, then $a_j=i$, and if it is not connected to any English word, then $a_j=0$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

若英语串 $\mathbf{e}=e_1^l\equiv e_1 e_2\ldots e_l$ 有 $l$ 个词，法语串 $\mathbf{f}=f_1^m\equiv f_1 f_2\ldots f_m$ 有 $m$ 个词，那么对齐 $\mathbf{a}$ 可以用含有 $m$ 个值的序列 $a_1^m=a_1a_2\ldots a_m$ 表示。每个值介于 0 与 $l$ 之间：法语第 $j$ 个词若连到英语第 $i$ 个词，就记 $a_j=i$；若不连到任何英语词，就记 $a_j=0$。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4 · PDF 第 8 页</a></p>

Without loss of generality, we can write

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

不失一般性，可以写成：

</div>

</div>

**原文式（4）**

$$
\Pr(\mathbf{f},\mathbf{a}\mid\mathbf{e})=\Pr(m\mid\mathbf{e})\prod_{j=1}^{m}\Pr(a_j\mid a_1^{j-1},f_1^{j-1},m,\mathbf{e})\Pr(f_j\mid a_1^j,f_1^{j-1},m,\mathbf{e}).
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4 · PDF 第 8 页</a></p>

This is only one of many ways in which $\Pr(\mathbf{f},\mathbf{a}\mid\mathbf{e})$ can be written as the product of a series of conditional probabilities. It is important to realize that Equation (4) is not an approximation. Regardless of the form of $\Pr(\mathbf{f},\mathbf{a}\mid\mathbf{e})$, it can always be analyzed into a product of terms in this way.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

将 $\Pr(\mathbf{f},\mathbf{a}\mid\mathbf{e})$ 写成一系列条件概率之积有许多种方法，这只是其中之一。要紧的是认识到，式（4）并非近似。不管 $\Pr(\mathbf{f},\mathbf{a}\mid\mathbf{e})$ 有什么样的形式，都可以这样分解为若干项的乘积。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4 · PDF 第 8 页</a></p>

We are simply asserting in this equation that when we generate a French string together with an alignment from an English string, we can first choose the length of the French string given our knowledge of the English string. Then we can choose where to connect the first position in the French string given our knowledge of the English string and the length of the French string. Then we can choose the identity of the first word in the French string given our knowledge of the English string, the length of the French string, and the position in the English string to which the first position in the French string is connected, and so on. As we step through the French string, at each point we make our next choice given our complete knowledge of the English string and of all our previous choices as to the details of the French string and its alignment.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这个等式只是在说，从英语串生成法语串及其对齐时，可以先根据已知的英语串选定法语串的长度。然后根据英语串和法语串的长度，选定法语第一个位置连向何处。再根据英语串、法语串长度和法语首位所连的英语位置，选定法语的第一个词，依此类推。沿着法语串向前走，每一步我们都知道完整的英语串，以及先前为法语串和它的对齐所作的全部选择；在此基础上再做下一次选择。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

对比两个竖线右边的上标：选第 $j$ 条线时，只知道前 $j-1$ 条；选第 $j$ 个法语词时，第 $j$ 条线已经画好。这里的 $a_1^j$ 是“一直到第 $j$ 位”的简写，不是乘方。到这里还没有假设各词独立。

</div>

### §4.1 Model 1｜从连线到词典

<div class="cl-parallel-pair" id="ibm-mt-pair-text-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4.1 · PDF 第 8 页</a></p>

The conditional probabilities on the right-hand side of Equation (4) cannot all be taken as independent parameters because there are too many of them. In Model 1, we assume that $\Pr(m\mid\mathbf{e})$ is independent of $\mathbf{e}$ and $m$; that $\Pr(a_j\mid a_1^{j-1},f_1^{j-1},m,\mathbf{e})$, depends only on $l$, the length of the English string, and therefore must be $(l+1)^{-1}$; and that $\Pr(f_j\mid a_1^j,f_1^{j-1},m,\mathbf{e})$ depends only on $f_j$ and $e_{a_j}$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

式（4）右边的条件概率数量太多，不能全部当作独立参数。模型 1 假设：$\Pr(m\mid\mathbf{e})$ 不随 $\mathbf{e}$ 和 $m$ 改变；$\Pr(a_j\mid a_1^{j-1},f_1^{j-1},m,\mathbf{e})$ 只取决于英语串的长度 $l$，所以必为 $(l+1)^{-1}$；$\Pr(f_j\mid a_1^j,f_1^{j-1},m,\mathbf{e})$ 则只取决于 $f_j$ 和 $e_{a_j}$。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4.1 · PDF 第 8 页</a></p>

The parameters, then, are $\epsilon\equiv\Pr(m\mid\mathbf{e})$, and $t(f_j\mid e_{a_j})\equiv\Pr(f_j\mid a_1^j,f_1^{j-1},m,\mathbf{e})$, which we call the translation probability of $f_j$ given $e_{a_j}$. We think of $\epsilon$ as some small, fixed number. The distribution of $M$, the length of the French string, is unnormalized but this is a minor technical issue of no significance to our computations. If we wish, we can think of $M$ as having some finite range. As long as this range encompasses everything that actually occurs in training data, no problems arise.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

参数于是有两类：$\epsilon\equiv\Pr(m\mid\mathbf{e})$，以及 $t(f_j\mid e_{a_j})\equiv\Pr(f_j\mid a_1^j,f_1^{j-1},m,\mathbf{e})$。后者称为给定 $e_{a_j}$ 时 $f_j$ 的翻译概率。我们把 $\epsilon$ 看成某个固定的小数。法语串长度 $M$ 的分布没有归一化，但这一技术细节不影响这里的计算。也可以把 $M$ 的取值限定在某个有限范围内；只要范围涵盖训练数据中实际出现的所有长度，就不会有问题。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4.1 · PDF 第 8 页</a></p>

We turn now to the problem of estimating the translation probabilities for Model 1. The joint likelihood of a French string and an alignment given an English string is

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

现在来估计模型 1 的翻译概率。给定英语串时，法语串与一种对齐方案的联合似然为：

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=8">论文原件 · 式（5） · PDF 第 8 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="式（5）原件" markdown="block">

![联合似然等于长度因子乘均匀对齐概率，再乘各词的翻译概率](../../assets/images/paper-originals/ibm-mt/eq5.webp)

</div>

<figcaption>式中的小写 l 是英语词数，m 是法语词数。多出来的 1 留给空词。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把原式分成三笔：

$$
P(f,a\mid e)=\epsilon\,\frac{1}{(l+1)^m}
\prod_{j=1}^m t(f_j\mid e_{a_j}).
$$

先处理长度（$\epsilon$），再给每种连法相同的先验权重，最后把每条线上查到的词典概率相乘。英语端还设了一个空词 $e_0$，接住那些不容易找到英语对应物的法语词。两个英语实词、两个法语词，就有 $3^2=9$ 种连法。

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-9" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文 · §4.1 · PDF 第 8 页</a></p>

The alignment is determined by specifying the values of $a_j$ for $j$ from 1 to $m$, each of which can take any value from 0 to $l$. Therefore,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

依次指定 $j$ 从 1 到 $m$ 时各个 $a_j$ 的值，对齐便确定了。每个 $a_j$ 都可以取 0 到 $l$ 的任一整数。因此，

</div>

</div>

**原文式（6）**

$$
\Pr(\mathbf{f}\mid\mathbf{e})=\frac{\epsilon}{(l+1)^m}\sum_{a_1=0}^l\cdots\sum_{a_m=0}^l\prod_{j=1}^m t(f_j\mid e_{a_j}).
$$

### 式（7）至（10）｜求导后为什么还要迭代？

<div class="cl-parallel-pair" id="ibm-mt-pair-text-10" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=9">原文 · §4.1 · PDF 第 9 页</a></p>

We wish to adjust the translation probabilities so as to maximize $\Pr(\mathbf{f}\mid\mathbf{e})$ subject to the constraints that for each $e$,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们希望调整翻译概率，使 $\Pr(\mathbf{f}\mid\mathbf{e})$ 最大，同时满足以下约束：对每个英语词 $e$，

</div>

</div>

**原文式（7）**

$$
\sum_f t(f\mid e)=1.
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-11" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=9">原文 · §4.1 · PDF 第 9 页</a></p>

Following standard practice for constrained maximization, we introduce Lagrange multipliers $\lambda_e$, and seek an unconstrained extremum of the auxiliary function

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

按照求解约束极大化问题的通常做法，我们引入拉格朗日乘子 $\lambda_e$，转而求下面这个辅助函数的无约束极值：

</div>

</div>

**原文式（8）**

$$
h(t,\lambda)\equiv\frac{\epsilon}{(l+1)^m}\sum_{a_1=0}^l\cdots\sum_{a_m=0}^l\prod_{j=1}^m t(f_j\mid e_{a_j})-\sum_e\lambda_e\left(\sum_f t(f\mid e)-1\right).
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-12" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=9">原文 · §4.1 · PDF 第 9 页</a></p>

An extremum occurs when all of the partial derivatives of $h$ with respect to the components of $t$ and $\lambda$ are zero. That the partial derivatives with respect to the components of $\lambda$ be zero is simply a restatement of the constraints on the translation probabilities. The partial derivative of $h$ with respect to $t(f\mid e)$ is

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

在极值处，$h$ 对 $t$ 和 $\lambda$ 的各分量的偏导数均为零。要求对 $\lambda$ 各分量的偏导数为零，恰好重述了翻译概率所受的约束。$h$ 对 $t(f\mid e)$ 的偏导数为：

</div>

</div>

**原文式（9）**

$$
\frac{\partial h}{\partial t(f\mid e)}=\frac{\epsilon}{(l+1)^m}\sum_{a_1=0}^l\cdots\sum_{a_m=0}^l\sum_{j=1}^m\delta(f,f_j)\delta(e,e_{a_j})t(f\mid e)^{-1}\prod_{k=1}^m t(f_k\mid e_{a_k})-\lambda_e,
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-13" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=9">原文 · §4.1 · PDF 第 9 页</a></p>

where $\delta$ is the Kronecker delta function, equal to one when both of its arguments are the same and equal to zero otherwise. This partial derivative will be zero provided that

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

其中 $\delta$ 为克罗内克 δ 函数，两个自变量相同时取 1，否则取 0。只要下式成立，这个偏导数就为零：

</div>

</div>

**原文式（10）**

$$
t(f\mid e)=\lambda_e^{-1}\frac{\epsilon}{(l+1)^m}\sum_{a_1=0}^l\cdots\sum_{a_m=0}^l\sum_{j=1}^m\delta(f,f_j)\delta(e,e_{a_j})\prod_{k=1}^m t(f_k\mid e_{a_k}).
$$

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先把式（9）里的长乘积想成 $u^2v$。若要对 $u$ 求导，有两处可以动手，各贡献 $uv$，合起来就是 $2uv$。作者写成 $2u^{-1}(u^2v)$：两个 δ 同时为 1 才算一次命中，命中几次就加几份，乘上倒数是为了去掉被求导的那一项。这种写法要求相应的 $u$ 非零。

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-14" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=9">原文 · §4.1 · PDF 第 9 页</a></p>

Superficially, Equation (10) looks like a solution to the extremum problem, but it is not because the translation probabilities appear on both sides of the equal sign. Nonetheless, it suggests an iterative procedure for finding a solution: given an initial guess for the translation probabilities, we can evaluate the right-hand side of Equation (10) and use the result as a new estimate for $t(f\mid e)$. (Here and elsewhere, the Lagrange multipliers simply serve as a reminder that we need to normalize the translation probabilities so that they satisfy Equation (7).) This process, when applied repeatedly, is called the EM algorithm. That it converges to a stationary point of $h$ in situations like this was first shown by Baum (1972) and later by others (Dempster, Laird, and Rubin 1977).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

乍看起来，式（10）似乎解出了极值问题，其实没有，因为等号两边都出现了翻译概率。不过它提示了一种迭代求解的办法：先猜一组翻译概率，算出式（10）的右端，用结果作为 $t(f\mid e)$ 的新估计。（此处和下文的拉格朗日乘子，只是提醒我们需要把翻译概率归一化，使其满足式（7）。）反复应用这个过程，就叫作 EM 算法。对于这类情形，Baum（1972）首先证明它会收敛到 $h$ 的一个驻点，此后其他人也给出了证明（Dempster、Laird 与 Rubin，1977）。

</div>

</div>

### 式（11）至（14）｜用后验概率给每张对齐图加权

<div class="cl-parallel-pair" id="ibm-mt-pair-text-15" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=9">原文 · §4.1 · PDF 第 9 页</a></p>

With the aid of Equation (5), we can reexpress Equation (10) as

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

借助式（5），可将式（10）改写为：

</div>

</div>

**原文式（11）**　下方括注：在此对齐中，$e$ 与 $f$ 相连的次数。

$$
t(f\mid e)=\lambda_e^{-1}\sum_{\mathbf{a}}\Pr(\mathbf{f},\mathbf{a}\mid\mathbf{e})\underbrace{\sum_{j=1}^m\delta(f,f_j)\delta(e,e_{a_j})}_{\text{number of times }e\text{ connects to }f\text{ in }\mathbf{a}}.
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-16" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=9">原文 · §4.1 · PDF 第 9 页</a></p>

We call the expected number of times that $e$ connects to $f$ in the translation $(\mathbf{f}\mid\mathbf{e})$ the *count* of $f$ given $e$ for $(\mathbf{f}\mid\mathbf{e})$ and denote it by $c(f\mid e;\mathbf{f},\mathbf{e})$. By definition,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

对于句对 $(\mathbf{f}\mid\mathbf{e})$，我们把 $e$ 与 $f$ 相连次数的期望称为这个句对中给定 $e$ 时 $f$ 的**计数**，记作 $c(f\mid e;\mathbf{f},\mathbf{e})$。根据定义，

</div>

</div>

**原文式（12）**

$$
c(f\mid e;\mathbf{f},\mathbf{e})\equiv\sum_{\mathbf{a}}\Pr(\mathbf{a}\mid\mathbf{e},\mathbf{f})\sum_{j=1}^m\delta(f,f_j)\delta(e,e_{a_j}),
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-17" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=10">原文 · §4.1 · PDF 第 10 页</a></p>

where $\Pr(\mathbf{a}\mid\mathbf{e},\mathbf{f})=\Pr(\mathbf{f},\mathbf{a}\mid\mathbf{e})/\Pr(\mathbf{f}\mid\mathbf{e})$. If we replace $\lambda_e$ by $\lambda_e\Pr(\mathbf{f}\mid\mathbf{e})$, then Equation (11) can be written very compactly as

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

其中 $\Pr(\mathbf{a}\mid\mathbf{e},\mathbf{f})=\Pr(\mathbf{f},\mathbf{a}\mid\mathbf{e})/\Pr(\mathbf{f}\mid\mathbf{e})$。若以 $\lambda_e\Pr(\mathbf{f}\mid\mathbf{e})$ 取代 $\lambda_e$，式（11）便可简写成：

</div>

</div>

**原文式（13）**

$$
t(f\mid e)=\lambda_e^{-1}c(f\mid e;\mathbf{f},\mathbf{e}).
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-18" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=10">原文 · §4.1 · PDF 第 10 页</a></p>

In practice, our training data consists of a set of translations, $(\mathbf{f}^{(1)}\mid\mathbf{e}^{(1)}),(\mathbf{f}^{(2)}\mid\mathbf{e}^{(2)}),\ldots,(\mathbf{f}^{(S)}\mid\mathbf{e}^{(S)})$, so this equation becomes

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

实际训练数据由一组句对 $(\mathbf{f}^{(1)}\mid\mathbf{e}^{(1)}),(\mathbf{f}^{(2)}\mid\mathbf{e}^{(2)}),\ldots,(\mathbf{f}^{(S)}\mid\mathbf{e}^{(S)})$ 构成，因此该式变为：

</div>

</div>

**原文式（14）**

$$
t(f\mid e)=\lambda_e^{-1}\sum_{s=1}^S c(f\mid e;\mathbf{f}^{(s)},\mathbf{e}^{(s)}).
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-19" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=10">原文 · §4.1 · PDF 第 10 页</a></p>

Here, $\lambda_e$ serves only as a reminder that the translation probabilities must be normalized.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这里的 $\lambda_e$ 只是提醒我们必须将翻译概率归一化。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

式（11）里的内层和是整数，式（12）的计数却可以是小数。假定三种对齐的后验分别为 0.5、0.3、0.2，某词对分别连了 0、1、2 次，期望就是 $0.5\times0+0.3\times1+0.2\times2=0.7$ 次。只取最可能的对齐会给它记 0 次，其他两种解释就此丢失。

</div>

### 式（15）至（17）｜不画出每张图，如何精确求和？

<div class="cl-parallel-pair" id="ibm-mt-pair-text-20" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=10">原文 · §4.1 · PDF 第 10 页</a></p>

Usually, it is not feasible to evaluate the expectation in Equation (12) exactly. Even when we exclude multi-word cepts, there are still $(l+1)^m$ alignments possible for $(\mathbf{f}\mid\mathbf{e})$. Model 1, however, is special because by recasting Equation (6), we arrive at an expression that can be evaluated efficiently.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

通常无法切实地精确计算式（12）的期望。即使排除包含多个词的对应单位，句对 $(\mathbf{f}\mid\mathbf{e})$ 仍有 $(l+1)^m$ 种可能的对齐。不过模型 1 有其特殊之处：改写式（6），就能得到一个可以高效计算的表达式。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-21" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=10">原文 · §4.1 · PDF 第 10 页</a></p>

The right-hand side of Equation (6) is a sum of terms each of which is a monomial in the translation probabilities. Each monomial contains $m$ translation probabilities, one for each of the words in $\mathbf{f}$. Different monomials correspond to different ways of connecting words in $\mathbf{f}$ to cepts in $\mathbf{e}$ with every way appearing exactly once. By direct evaluation, we see that

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

式（6）右边是若干项的和，每一项都是由翻译概率构成的单项式。每个单项式包含 $m$ 个翻译概率，$\mathbf{f}$ 的每个词各对应一个。不同的单项式对应于将 $\mathbf{f}$ 中的词连到 $\mathbf{e}$ 中对应单位的不同方式，每种方式恰出现一次。直接计算可知：

</div>

</div>

**原文式（15）**

$$
\sum_{a_1=0}^l\cdots\sum_{a_m=0}^l\prod_{j=1}^m t(f_j\mid e_{a_j})=\prod_{j=1}^m\sum_{i=0}^l t(f_j\mid e_i).
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-22" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=10">原文 · §4.1 · PDF 第 10 页</a></p>

An example may help to clarify this. Suppose that $m=3$ and $l=1$, and that we write $t_{ji}$ as a shorthand for $t(f_j\mid e_i)$. Then the left-hand side of Equation (15) is $t_{10}\,t_{20}\,t_{30}+t_{10}\,t_{20}\,t_{31}+\cdots+t_{11}\,t_{21}\,t_{30}+t_{11}\,t_{21}\,t_{31}$, and the right-hand side is $(t_{10}+t_{11})(t_{20}+t_{21})(t_{30}+t_{31})$. It is routine to verify that these are the same. Therefore, we can interchange the sums in Equation (6) with the product to obtain

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

举个例子或许更清楚。设 $m=3$、$l=1$，将 $t(f_j\mid e_i)$ 简写成 $t_{ji}$。式（15）左端为 $t_{10}\,t_{20}\,t_{30}+t_{10}\,t_{20}\,t_{31}+\cdots+t_{11}\,t_{21}\,t_{30}+t_{11}\,t_{21}\,t_{31}$，右端为 $(t_{10}+t_{11})(t_{20}+t_{21})(t_{30}+t_{31})$。很容易验证二者相等。于是，可把式（6）中的求和与乘积交换，得到：

</div>

</div>

**原文式（16）**

$$
\Pr(\mathbf{f}\mid\mathbf{e})=\frac{\epsilon}{(l+1)^m}\prod_{j=1}^m\sum_{i=0}^l t(f_j\mid e_i).
$$

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

在三个括号里依次取左、右、左，就得到 $t_{10}t_{21}t_{30}$，即连线 $(0,1,0)$。展开共有 $2^3=8$ 项，原文的省略号里就藏着这一项。反过来只算三个括号再相乘，八种方案全都算到了。若第二个词可连的位置由第一条线决定，就不能这样拆括号了。

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-23" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=10">原文 · §4.1 · PDF 第 10 页</a></p>

If we use this expression in place of Equation (6) when we write the auxiliary function in Equation (8), we find that

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

写出式（8）的辅助函数时，若以这个表达式取代式（6），可以得到：

</div>

</div>

**原文式（17）**　下方括注：法语串中 $f$ 的次数；上方括注：英语串中 $e$ 的次数。

$$
c(f\mid e;\mathbf{f},\mathbf{e})=\frac{t(f\mid e)}{t(f\mid e_0)+\cdots+t(f\mid e_l)}\underbrace{\sum_{j=1}^m\delta(f,f_j)}_{\text{count of } f\text{ in }\mathbf{f}}\overbrace{\sum_{i=0}^l\delta(e,e_i)}^{\text{count of } e\text{ in }\mathbf{e}}.
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-24" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=10">原文 · §4.1 · PDF 第 10 页</a></p>

Thus, the number of operations necessary to calculate a count is proportional to $l+m$ rather than to $(l+1)^m$ as Equation (12) might suggest.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

因此，计算一个计数所需的运算次数与 $l+m$ 成正比，而不是像式（12）给人的印象那样与 $(l+1)^m$ 成正比。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

原文特意说的是 **a count**，即一个指定词对的计数。若 *cat* 在英语串里出现两次，分母就要把两个位置分别列进去，最后一项也要乘 2。把这两个位置当作一个词型只算一次，会低估它们的合计贡献。

</div>

### 式（18）｜照论文的顺序跑一轮 EM

<div class="cl-parallel-pair" id="ibm-mt-pair-text-25" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文 · §4.1 · PDF 第 11 页</a></p>

Using Equations (14) and (17), we can estimate the parameters $t(f\mid e)$ as follows.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

利用式（14）和式（17），可以按下列步骤估计参数 $t(f\mid e)$。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-26" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文 · §4.1 · PDF 第 11 页</a></p>

**1.** Choose initial values for $t(f\mid e)$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**1.** 为 $t(f\mid e)$ 选取初值。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-27" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文 · §4.1 · PDF 第 11 页</a></p>

**2.** For each pair of sentences $(\mathbf{f}^{(s)},\mathbf{e}^{(s)})$, $1\leq s\leq S$, use Equation (17) to compute the counts $c(f\mid e;\mathbf{f}^{(s)},\mathbf{e}^{(s)})$. Notice that these counts will be different from zero only when $f$ is one of the words in $\mathbf{f}^{(s)}$ and $e$ is one of the words in $\mathbf{e}^{(s)}$. Notice, also, that $c(f\mid e;\mathbf{f}^{(s)},\mathbf{e}^{(s)})$ does not depend on the order of the words in the sentences, but only on the number of times that the words appear in their respective sentences.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**2.** 对每个句对 $(\mathbf{f}^{(s)},\mathbf{e}^{(s)})$，其中 $1\leq s\leq S$，用式（17）计算计数 $c(f\mid e;\mathbf{f}^{(s)},\mathbf{e}^{(s)})$。注意，仅当 $f$ 在 $\mathbf{f}^{(s)}$ 中、$e$ 在 $\mathbf{e}^{(s)}$ 中出现时，这些计数才可能非零。还要注意，计数与句中词序无关，只取决于这些词在各自句子中的出现次数。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-28" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文 · §4.1 · PDF 第 11 页</a></p>

**3.** For each $e$ that appears in at least one of the $\mathbf{e}^{(s)}$,

- Compute $\lambda_e$ according to the equation

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**3.** 对每个至少在一个 $\mathbf{e}^{(s)}$ 中出现过的 $e$，

- 按下式计算 $\lambda_e$：

</div>

</div>

**原文式（18）**

$$
\lambda_e=\sum_f\sum_{s=1}^S c(f\mid e;\mathbf{f}^{(s)},\mathbf{e}^{(s)}).
$$

<div class="cl-parallel-pair" id="ibm-mt-pair-text-29" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文 · §4.1 · PDF 第 11 页</a></p>

- For each $f$ that appears in at least one $\mathbf{f}^{(s)}$, use Equation (14) to obtain a new value for $t(f\mid e)$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

- 再对每个至少在一个 $\mathbf{f}^{(s)}$ 中出现过的 $f$，用式（14）求出 $t(f\mid e)$ 的新值。

</div>

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-30" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文 · §4.1 · PDF 第 11 页</a></p>

**4.** Repeat steps 2 and 3 until the values of $t(f\mid e)$ have converged to the desired degree.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**4.** 重复步骤 2 和 3，直到 $t(f\mid e)$ 的值收敛到所要求的程度。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>



</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-text-31" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文 · §4.1 · PDF 第 11 页</a></p>

The details of our initial guesses for $t(f\mid e)$ are unimportant because $\Pr(\mathbf{f}\mid\mathbf{e})$ has a unique local maximum for Model 1, as is shown in Appendix B. We start with all of the $t(f\mid e)$ equal, but any other choice that avoids zeros would lead to the same final solution.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们对 $t(f\mid e)$ 所作初始猜测的细节并不重要，因为如附录 B 所示，模型 1 的 $\Pr(\mathbf{f}\mid\mathbf{e})$ 有唯一的局部极大值。我们的起点是令所有 $t(f\mid e)$ 相等，但其他任何避开零值的选择都会导向同一个最终解。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

**读到“唯一”，回头检验这个词。** 上段照录了作者的判断。用上面的单句对，仍假定其余概率都分给 *le*，令三行生成 *chat* 的概率依次为 $0.2,0.5,0.8$，或全为 $0.5$。两套词典的列和都是 $1.5,1.5$。式（16）给出的似然完全相同，而且在两列总和固定为 3 时，乘积已达最大。**似然达到相同的最优值，不保证每个词条的参数都唯一。** 这也解释了为什么需要看多个搭配不同的句对。

</div>

## 4　模型 2–5：连到哪里、产生几个词、怎么排列

<div class="cl-parallel-pair" id="ibm-mt-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文节选 · §4.2 · PDF 第 11 页</a></p>

In Model 1, we take no cognizance of where words appear in either string. The first word in the French string is just as likely to be connected to a word at the end of the English string as to one at the beginning.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

模型 1 不考虑词在两个串中出现的位置。法语串的头一个词，连向英语串末尾的词与连向开头的词，先验机会相同。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

模型 2 把 $1/(l+1)$ 换成 $a(i\mid j,m,l)$：已知两个句长、法语位置 $j$，英语位置 $i$ 有多可能？此时两次出现的同一个词不一定平分证据。

模型 3 调转了画线顺序。先让每个英语词决定要生出几个法语词，称为**繁衍数**（fertility），再选词、排位置。看图 4：两边的 *cheap* 都生成两个词，排列前的顺序却不同。

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=14">论文原件 · 图 4 · PDF 第 14 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 4原件" markdown="block">

![cheap 派生 bon 和 marché，两个中间顺序得到同一对齐](../../assets/images/paper-originals/ibm-mt/fig4.webp)

</div>

<figcaption>只看最上层和最下层，你分不出走的是哪条生成路径。因此给对齐算概率时，还要合并得到它的不同中间过程。</figcaption>
</figure>

<div class="cl-parallel-pair" id="ibm-mt-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=17">原文节选 · §4.5 · PDF 第 17 页</a></p>

Because the distortion probabilities for assigning positions to later words do not depend on the positions assigned to earlier words, Model 3 wastes some of its probability on what we might call generalized strings, i.e., strings that have some positions with several words and others with none.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

给后面的词分配位置时，模型 3 的调序概率不考虑前面的词已占了哪些位置。因此，部分概率浪费在了可称为“广义串”的对象上：有些位置堆着好几个词，另一些位置却空着。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

假设两个词各自独立地在两个位置中抛硬币选一个。四种结果是（1,1）、（1,2）、（2,1）、（2,2）。头尾两种都撞车，合法词串只能分到一半概率。这是为解释 *deficiency* 自设的例子，不是论文测出的比例。

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=18">原文节选 · §4.6 · PDF 第 18 页</a></p>

The distortion probabilities of Model 3 do not account well for this tendency of phrases to move around as units. Movement of a long phrase will be much less likely than movement of a short phrase because each word must be moved independently.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

短语往往作为一个整体移动，模型 3 的调序概率没有很好地反映这一点。每个词都得独立移动，因而移动长短语的概率会比移动短短语小得多。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

模型 4 利用相对位置。一个词组开头的词先找参照点，组内其余词再相对前面的词定位。长距离移动的代价不必由组内每个词各付一次。然而，知道该往哪儿走，还不代表落脚处是空的。

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=19">原文节选 · §4.7 · PDF 第 19 页</a></p>

Models 3 and 4 are both deficient. In Model 4, not only can several words lie on top of one another, but words can be placed before the first position or beyond the last position in the French string. We remove this deficiency in Model 5.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

模型 3 和模型 4 都存在概率缺损。模型 4 中，几个词不但可能叠在一起，甚至可能排在法语串首位以前或末位以后。我们在模型 5 中消除了这种缺损。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

模型 5 排下一个词时要数还剩哪些空位。回到两词两格：第一词一旦落在 1，第二词就只能落在 2。“消除缺损”保证了落位合法，不能保证选中的译词正确。

</div>

## 5　表 1 的困惑度突然升高，训练失败了吗？

<div class="cl-parallel-pair" id="ibm-mt-pair-8" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=21">原文节选 · 训练迭代 · PDF 第 21 页</a></p>

At each iteration, we compute the probabilities of the various alignments of each translation using one model, and collect counts using a second (possibly different) model.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

每轮迭代都用一个模型计算各个句对的不同对齐方案的概率，再按第二个模型所需的方式收集计数。这两个模型可以不同。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=21">论文原件 · 表 1 · PDF 第 21 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 1原件" markdown="block">

![第七轮的困惑度为 45.15，第八轮为 124.28，输入模型从 2 变为 3](../../assets/images/paper-originals/ibm-mt/table1.webp)

</div>

<figcaption>沿着 In 一列往下读：第 7 轮和第 8 轮所用的概率模型并不相同。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

作者在[表后说明](https://aclanthology.org/J93-2003.pdf#page=22)，模型 3 给不少非法对象分配了概率，留给合法语句的自然变少。第 7、8 轮的数值不能当成同一模型连续训练时损失突然恶化的证据。再换一种检查办法：追踪同一个句对上的线。

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=23">论文原件 · 图 5 · PDF 第 23 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 5原件" markdown="block">

![同一法英句对在第 1、6、7、12 轮后的最优对齐](../../assets/images/paper-originals/ibm-mt/fig5.webp)

</div>

<figcaption>每组先列带编号的法语词，再列四次英语对齐结果。英语词后的括号写它连到的法语编号。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

第一组末行，*nodding* 后面从（5,7）扩成（4,5,6,7），终于覆盖整个 *faire signe que oui*。但远距离的 *Il* 与 *he* 却从第一行的连对变成后来错连到 *It*。位置偏好能帮助一处，也能损害另一处。论文自己的反例比“模型越来越好”更能说明新增假设付出的代价。

</div>

<details><summary>自测：英语有 3 个词，法语有 2 个词。模型 1 允许几种对齐？两个法语词能否都指向空词？</summary><p>加上空词，每个法语词各有 4 个可选位置，合计 16 种。两词都指向空词也是其中一种。不要把给定对齐的先验权重 1/16 当成看过词以后它的后验概率。</p></details>

**来源与许可**　Peter F. Brown, Stephen A. Della Pietra, Vincent J. Della Pietra & Robert L. Mercer (1993). *Computational Linguistics*, 19(2), 263–311. [*The Mathematics of Statistical Machine Translation: Parameter Estimation*](https://aclanthology.org/J93-2003/). [论文原件](https://aclanthology.org/J93-2003.pdf) © 1993 Association for Computational Linguistics。依 [ACL 许可说明](https://aclanthology.org/faq/copyright/)，本页所选英文、原图表、公式及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业性使用、相同方式共享，不适用仓库的 MIT 许可。英文按原版校正扫描识别及断行，图表裁自原页，中文为课程译注，并非作者或 ACL 的官方译本。

[返回 20 篇经典论文](../index.md)
