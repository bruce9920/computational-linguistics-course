---
hide:
  - navigation
search:
  boost: 0.4
---

# 最大熵模型：已知一半答案，剩下的一半怎么分？

<span class="classic-study-marker" hidden></span>

**一条“有上下文就看上下文”的直觉，怎样写成一条可以用数据检验的约束？**

<div class="paper-intro" markdown="block">

Adam L. Berger, Stephen A. Della Pietra & Vincent J. Della Pietra (1996). *Computational Linguistics*, 22(1), 39–71. [*A Maximum Entropy Approach to Natural Language Processing*](https://aclanthology.org/J96-1002/).

[阅读英文原文 PDF](https://aclanthology.org/J96-1002.pdf) · 节选对读：第 3 节的约束和对偶、第 5 节的译词与调序。选录 2 幅图、4 个表，公式按原文重排。

</div>

## 1　先分清三件事：观察、特征、约束

<div class="cl-parallel-pair" id="maxent-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J96-1002.pdf#page=6">原文节选 · §3.2 · PDF 第 6 页</a></p>

A feature is a binary-valued function of $(x,y)$; a constraint is an equation between the expected value of the feature function in the model and its expected value in the training data.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

特征是取值为 0 或 1 的函数，输入为 $(x,y)$；约束则是一个等式，要求特征函数在模型中的期望值与在训练数据中的期望值相等。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

自设十条包含“开”的中英平行语料。四条是“开会”，其中三条译作 *hold*，一条译作 *attend*；剩下六条写的是“开门”“开车”等。把上下文记作 $x$，候选译词记作 $y$。

**特征**像一个开关：只有上下文是“开会”且候选词是 *hold*，$f(x,y)$ 才取 1。**统计量**是开关在十条真实译文中亮了几次：$3/10$。**约束**要求把十条上下文交给模型后，预测亮起的期望次数也是三次。

$$
\sum_x \tilde p(x)\sum_y p(y\mid x)f(x,y)
=\sum_{x,y}\tilde p(x,y)f(x,y).
$$

波浪线表示从语料中数出来的频率。左边让模型给每个候选词分配概率，右边直接看译者选了什么。若这四条只保留同一个上下文标记，左边就是 $0.4\,p(\mathrm{hold}\mid\text{开会})$。令它等于 0.3，得 $p=0.75$。

为什么不是 0.3？前者分母是四条“开会”，后者分母是全部十条。“有四分之三的开会译作 hold”和“有十分之三的样本同时满足两个条件”可以同时成立。

</div>

## 2　图 1 中的线，到底限制了什么？

<div class="cl-parallel-pair" id="maxent-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J96-1002.pdf#page=6">原文节选 · §3.3 · PDF 第 6 页</a></p>

Among the models $p\in C$, the maximum entropy philosophy dictates that we select the most uniform distribution. But now we face a question left open in Section 2: what does “uniform” mean?

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

在所有满足 $p\in C$ 的模型中，按照最大熵的思路，应当选择最均匀的分布。但第 2 节留下的问题又出现了：“均匀”是什么意思？

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J96-1002.pdf#page=7">论文原件 · 图 1 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 1原件" markdown="block">

![四个三角形依次表示无约束、一个约束、相容的两个约束、互相矛盾的两个约束](../../assets/images/paper-originals/maxent/fig1.webp)

</div>

<figcaption>每个点代表一整套概率分布。加一条约束后，可选范围从一个面缩到一条线；再加一条，可能只剩一个交点，也可能没有交点。</figcaption>
</figure>

<div class="cl-parallel-pair" id="maxent-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J96-1002.pdf#page=7">原文节选 · §3.3 · PDF 第 7 页</a></p>

To select a model from a set $C$ of allowed probability distributions, choose the model $p_*\in C$ with maximum entropy $H(p)$:

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

从允许的概率分布集合 $C$ 中选取模型时，选择其中熵 $H(p)$ 最大的那个模型 $p_*$：

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

原文式（5）和式（6）连起来读：

$$
H(p)=-\sum_{x,y}\tilde p(x)p(y\mid x)\log p(y\mid x),
\qquad p_*=\arg\max_{p\in C} H(p).
$$

把图 1(b) 具体化。先只看一个上下文，三个候选 A、B、C 的概率和为 1。证据只告诉你 A 占一半。沿着那条线，试算三点（下表以 2 为对数底，单位为比特，$0\log 0$ 按极限取 0）：

| A | B | C | 熵 |
| ---: | ---: | ---: | ---: |
| 0.50 | 0.50 | 0 | 1.000 |
| 0.50 | 0.40 | 0.10 | 1.361 |
| 0.50 | 0.25 | 0.25 | 1.500 |

最后一行把没有证据区分的 B 和 C 平分。为什么一定在中间最大？互换 B、C 不改变熵；把两个不相同的分布取中点，由熵的严格凹性，熵反而更大。三个都取 $1/3$ 虽然更均匀，却违反了 A 已占一半的约束。

</div>

## 3　为什么最后会出现指数和归一化？

<div class="cl-parallel-pair" id="maxent-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J96-1002.pdf#page=9">原文节选 · §3.5 · PDF 第 9 页</a></p>

Table 1 summarizes the primal-dual framework we have established.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

表 1 汇总了我们建立的原问题与对偶问题的框架。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J96-1002.pdf#page=10">论文原件 · 表 1 · PDF 第 10 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 1原件" markdown="block">

![左列在允许的分布中最大化熵，右列在权重空间中最大化似然](../../assets/images/paper-originals/maxent/table1.webp)

</div>

<figcaption>左边搜索概率分布，要遵守约束；右边搜索实数权重，概率由权重算出。两边瞄准同一个解。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

给每个特征一个权重 $\lambda_i$。一条候选激活哪些特征，就把相应权重相加。指数把分数变成正数，分母再把同一上下文下的所有候选归一化：

$$
p_\lambda(y\mid x)=
\frac{\exp\left(\sum_i\lambda_i f_i(x,y)\right)}
{\sum_{y'}\exp\left(\sum_i\lambda_i f_i(x,y')\right)}.
$$

沿用上面的 A、B、C。只给 A 一个开关，权重设成 $\ln 2$。于是三者得分 $\ln2,0,0$，取指数得 $2,1,1$，除以 4 后正是 $0.5,0.25,0.25$。

为什么训练权重能实现约束？按样本平均的对数似然对某个权重求导，得到“数据中的特征均值减去模型中的特征均值”。如果 A 在训练集占一半而模型只给三分之一，导数为正，就有理由提高 A 的权重。达到有限的无正则最优点时，导数为零，恰好回到开头那个等式。

这里有个容易忽略的条件。若要求 A 概率恰好为 1，任意有限的分数都会给 B、C 留下一点概率。作者在[第 9 页脚注 2](https://aclanthology.org/J96-1002.pdf#page=9)专门谈到了只能用极限表示的情形。

</div>

## 4　看见什么上下文，才值得加一个特征？

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J96-1002.pdf#page=18">论文原件 · 表 2 · PDF 第 18 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 2原件" markdown="block">

![脱离上下文估计的 in 的法语译词：dans 为 0.3004，à 为 0.2275](../../assets/images/paper-originals/maxent/table2.webp)

</div>

<figcaption>单有这张词表，不管前后文怎么变，in 的候选分布都相同。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J96-1002.pdf#page=18">论文原件 · 图 5 · PDF 第 18 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 5原件" markdown="block">

![法译英错误包括把概率高于一半译成 superior to 50%，把无人称句误解为 He appears](../../assets/images/paper-originals/maxent/fig5.webp)

</div>

<figcaption>箭头指向选词出错处。只看单词，法语形容词确实可能译为 superior；看到后面的百分比，英语更自然的选择是 greater 或 higher。</figcaption>
</figure>

<div class="cl-parallel-pair" id="maxent-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J96-1002.pdf#page=18">原文节选 · §5.2 · PDF 第 18 页</a></p>

In the hope of rectifying these errors, we consider the problem of context-sensitive modeling of word translation.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

为了纠正这些错误，我们考虑在建立词语翻译模型时，把上下文纳入考虑。

</div>

</div>

<div class="cl-parallel-pair" id="maxent-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J96-1002.pdf#page=22">原文节选 · §5.2 · PDF 第 22 页</a></p>

Table 6 lists the first few selected features for the model for translating the English word *run*.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

表 6 列出了为英语词 *run* 的翻译模型最先选中的几个特征。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J96-1002.pdf#page=22">论文原件 · 表 6 · PDF 第 22 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 6原件" markdown="block">

![run 的译词特征将候选法语词与上下文中的 out、time、up 等词组合](../../assets/images/paper-originals/maxent/table6.webp)

</div>

<figcaption>小方格标出查找邻词的范围。看前两行：即便上下文都出现 out，也能为不同候选译词分别设特征。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

读 *run out of time* 时，*out* 和 *time* 可以同时提供证据。模型不必在两条规则之间二选一，而是把各自对候选词的贡献相加。表右侧的增益列衡量加入特征怎样改善拟合，不是译词概率。至于从大量候选特征中挑哪些，作者另用[第 4 节](https://aclanthology.org/J96-1002.pdf#page=11)讨论；单靠最大熵原则，不能保证人选的上下文有用。

</div>

## 5　表 9：为什么总体更好，某一类却更差？

<div class="cl-parallel-pair" id="maxent-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J96-1002.pdf#page=27">原文节选 · §5.4 · PDF 第 27 页</a></p>

To test the model, we constructed a NOUN de NOUN word-reordering module which interchanges the order of the nouns if $p(\mathrm{interchange}\mid x)>0.5$ and keeps the order the same otherwise.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

为了测试模型，我们构建了一个处理“名词 de 名词”的调序模块：若 $p(\text{调换}\mid x)>0.5$，便交换两个名词的位置，否则保留原来的次序。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J96-1002.pdf#page=28">论文原件 · 表 9 · PDF 第 28 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 9原件" markdown="block">

![两类共 71555 例。简单模型总准确率 70.2%，最大熵模型为 80.4%](../../assets/images/paper-originals/maxent/table9.webp)

</div>

<figcaption>先分开看“本不该换”和“应该换”两行，再看合计。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

基线从不调换。它在 50,229 个不用换的例子上全对，在另 21,326 个应该换的例子上全错，仍有 $50\,229/71\,555\approx70.2\%$ 的总体准确率。

新模型在第一类降至 93.5%，损失约 $50\,229\times 0.065\approx3\,265$ 例；第二类升至 49.2%，挽回约 $21\,326\times0.492\approx10\,492$ 例。得多于失。分组百分比已四舍五入，用它们反算总数有误差，整体结果以表中 80.4% 为准。这个数回答的是两个名词该不该调换，不是整句译对的比例。

</div>

<details><summary>自测：两个候选的分数都加 3，哪个概率会升高？</summary><p>都不变。分子与分母都乘了同一个正数 exp(3)。对所有候选都亮起的开关不能帮助它们彼此区分。</p></details>

**来源与许可**　Adam L. Berger, Stephen A. Della Pietra & Vincent J. Della Pietra (1996). *Computational Linguistics*, 22(1), 39–71. [*A Maximum Entropy Approach to Natural Language Processing*](https://aclanthology.org/J96-1002/). [论文原件](https://aclanthology.org/J96-1002.pdf) © 1996 Association for Computational Linguistics。依 [ACL 许可说明](https://aclanthology.org/faq/copyright/)，本页所选英文、原图表、公式及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业性使用、相同方式共享，不适用仓库的 MIT 许可。英文按原版校正扫描识别及断行，图表裁自原页，中文为课程译注，并非作者或 ACL 的官方译本。

[返回 20 篇经典论文](../index.md)
