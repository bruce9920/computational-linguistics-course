---
hide:
  - navigation
---

# Word2Vec：同一行文字，可以出两种预测题

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Efficient Estimation of Word Representations in Vector Space*

Tomas Mikolov、Kai Chen、Greg Corrado、Jeffrey Dean · 2013，arXiv v3 · [出版记录](https://arxiv.org/abs/1301.3781v3) · [英文原文 PDF](https://arxiv.org/pdf/1301.3781v3) · [论文索引](../../paper-library.md)

[对照 CBOW 与 Skip-gram 的箭头](#arrows){ .paper-jump }

<span class="paper-scope">原文短句对读与中文精讲，非全文翻译。原图表和完整推导请看各节标明的 PDF 页；算例和示意图为课程自编。</span>

</div>

## §3｜箭头指向哪个词？ { #arrows }

[图 1，PDF 第 5 页](https://arxiv.org/pdf/1301.3781v3#page=5)画了两个输入输出相反的网络。读图时把 “INPUT” 当题面，把 “OUTPUT” 当需要预测的答案。

<div class="cl-parallel-pair" id="excerpt-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://arxiv.org/pdf/1301.3781v3#page=5">原文节选 · PDF 第 5 页</a></p>

The CBOW architecture predicts the current word based on the context, and the Skip-gram predicts surrounding words given the current word.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

CBOW 架构根据上下文预测当前词，而 Skip-gram 在给定当前词的条件下预测周围的词。

</div>

</div>

把“同学／借阅／古籍”中的“借阅”设为中心，窗口半径暂取 1。CBOW 收到一组线索，一次猜出中心词；Skip-gram 在同一中心位置给出两条训练样本。换中心以后再重复这个过程。

<figure class="course-drawing" markdown="span">
![CBOW 以同学和古籍为输入猜借阅；Skip-gram 以借阅为输入分别预测同学和古籍。](../../assets/images/classics/word2vec/lesson.svg)
<figcaption>课程自绘 · 窗口不变，预测方向相反</figcaption>
</figure>
[回到 §3.1 至 §3.2，PDF 第 4 页](https://arxiv.org/pdf/1301.3781v3#page=4)。去掉非线性隐层、共享投影，是作者为降低训练成本做的选择。CBOW 将词向量取平均，左右互换不会改变这个平均值。Skip-gram 对较远的词少抽样，所以同在最大窗口内，远邻也未必和近邻同样频繁地参加训练。

## 手算｜为什么交换语序以后模型可能看不出来？

若“同学”的向量是 $(2,0)$，“古籍”是 $(0,2)$，CBOW 的上下文向量就是 $(1,1)$。假设输出层候选“借阅”“跑步”的权重分别为 $(1,1)$ 和 $(0,1)$，不加偏置，点积得分分别是 2 和 1。只在这两个候选间作归一化：

$$
P(\text{借阅}\mid\text{同学、古籍})
=\frac{e^2}{e^2+e^1}\approx0.731.
$$

现在交换“同学”和“古籍”。输入均值没有变，因而这一步仍得 0.731。语言中的施事与受事可以明显不同，但这层平均表示无法凭借先后顺序区分它们。这是二选一教学演算，不是原论文的大词表训练配置。

## §4｜向量类比为什么只算第一名？

[第 5 页的类比方法与第 6 页表 1](https://arxiv.org/pdf/1301.3781v3#page=5)把关系题拆成两对词。先把第一对相减得到方向，再把方向加到第三个词上，在候选表中找余弦相似度最高的词，并排除题面中给出的词。训练时预测的是邻词或中心词，评估时才问这种关系能否迁移。两件事不能倒过来。

[表 3，PDF 第 7 页](https://arxiv.org/pdf/1301.3781v3#page=7)控制了训练数据和向量维度（640）。在作者自建题集的语义列，Skip-gram 与 CBOW 的准确率是 55% 和 24%；在句法列却是 59% 和 64%。第三列是另一套测试，不是前两列的平均。结论必须说清任务；也不能从英语形态题直接推出谁在中文分词上较好。

<details markdown="block">
<summary>自测：窗口左右各 2 个词、无边界和抽样干扰时，能得到几个训练目标？</summary>

以同一个中心位置计，CBOW 的目标是 1 个；Skip-gram 会有 4 个中心词与邻词的配对。若按原文作随机窗口抽样，这个数就不一定等于 4。可以再用[课程的 Skip-gram 小实验](../../skipgram-training.md)看一个词对怎样更新两组向量。

</details>

[返回经典论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
