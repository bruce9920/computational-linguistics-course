---
hide:
  - navigation
---

# GloVe：冰和蒸汽都与水有关，如何把它们区分开？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*GloVe: Global Vectors for Word Representation*

Jeffrey Pennington、Richard Socher、Christopher D. Manning · EMNLP 2014，1532–1543 · [出版记录](https://aclanthology.org/D14-1162/) · [英文原文 PDF](https://aclanthology.org/D14-1162.pdf) · [论文索引](../../paper-library.md)

[先从原表 1 的比值读起](#ratio){ .paper-jump }

<span class="paper-scope">原文关键句与 8 则图表题注对读 · 收录原文 4 图、4 表和模型核心公式，非整篇译稿。</span>

</div>

## §3｜用第三个词看前两个词的区别 { #ratio }

把 *ice*（冰）和 *steam*（蒸汽）分别放在窗口中央，统计周围的词。单看两者附近出现 *water* 的次数，很可能两边都不少。那它究竟是识别“冰”还是识别“蒸汽”的线索？

<div class="cl-parallel-pair" id="excerpt-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">原文节选 · PDF 第 3 页</a></p>

The above argument suggests that the appropriate starting point for word vector learning should be with ratios of co-occurrence probabilities rather than the probabilities themselves.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

以上论证表明，学习词向量的合适起点应当是共现概率之比，而不是这些概率本身。

</div>

</div>

[回读记号，PDF 第 2 至 3 页](https://aclanthology.org/D14-1162.pdf#page=2)。$X_{ik}$ 是以词 $i$ 为中心时，词 $k$ 在窗口里贡献的共现计数；$X_i$ 是这一行所有上下文的计数总和，不是词 $i$ 本身的词频。先把行归一化，再比较两个中心词：

$$
P_{ik}=\frac{X_{ik}}{X_i},\qquad
R_k=\frac{P_{ik}}{P_{jk}}.
$$

<figure class="paper-original wide-source" id="table-1">
<div class="source-label"><strong>论文原件 · 表 1</strong><a href="https://aclanthology.org/D14-1162.pdf#page=3">PDF 第 3 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原表 1，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/table-1.webp" width="1495" height="426" alt="ice 和 steam 对 solid、gas、water 与 fashion 的条件概率及比值。">
</div>
<figcaption>原表 1及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">原文节选 · PDF 第 3 页</a></p>

Table 1: Co-occurrence probabilities for target words ice and steam with selected context words from a 6 billion token corpus. Only in the ratio does noise from non-discriminative words like water and fashion cancel out, so that large values (much greater than 1) correlate well with properties specific to ice, and small values (much less than 1) correlate well with properties specific of steam.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

表 1：在 60 亿词元的语料中，目标词 ice、steam 与选定上下文词的共现概率。只有取比值才能抵消 water 和 fashion 等缺乏区分力的词带来的噪声；因此，远大于 1 的值与冰特有的性质高度相关，远小于 1 的值则与蒸汽特有的性质高度相关。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先读最下面一行。solid 的比值为 8.9，偏向冰；gas 约 0.085，偏向蒸汽。water 为 1.36，fashion 为 0.96。两者都不太能区分冰和蒸汽，但理由相反：前者与两边都相关，后者与两边都不大相关。表中概率已舍入，所以不要用前两行的显示值要求复算结果与末行逐位相同。

</div>

## 从比值到向量差｜式 (1)–(7)

[原式 (1)–(6)，第 3 页](https://aclanthology.org/D14-1162.pdf#page=3)。作者希望用同一个探测词向量 $\tilde w_k$，去辨认两个目标词向量之差 $w_i-w_j$。先相减、再作点积，得到一个数；它才可以和一个比值联系起来。给出式 (3) 的结构：

$$
F\big((w_i-w_j)^\top\tilde w_k\big)
=\frac{P_{ik}}{P_{jk}}.
$$

为什么指数函数会出现？因为向量相减对应标量相除，而 $\exp(a-b)=\exp(a)/\exp(b)$。取自然对数，就可以把原来的概率比写成两个得分之差。式 (6) 将一个得分写成 $\log X_{ik}-\log X_i$。右边第二项与探测词 $k$ 无关，把它放进目标词的偏置，再给上下文词也加一个偏置，就得到[式 (7)，第 4 页](https://aclanthology.org/D14-1162.pdf#page=4)的拟合目标：

$$
w_i^\top \tilde w_k+b_i+\tilde b_k=\log X_{ik}.
$$

左侧的点积负责两词配对，两个偏置各自负责一行或一列的整体倾向。这个等式是建模目标，不是低维向量已经能把整个语料库精确还原的保证。

## 式 (8)–(9)｜真的要去算零的对数吗？

令每对词的预测误差为 $r_{ij}=w_i^\top\tilde w_j+b_i+\tilde b_j-\log X_{ij}$。原式 (8) 是加权平方误差。下式直接写成实现时只遍历非零项的等价记法：

$$
J=\sum_{i,j:X_{ij}>0} f(X_{ij})r_{ij}^2.
$$

[权重函数，PDF 第 4 页式 (9)](https://aclanthology.org/D14-1162.pdf#page=4)可以写成 $f(x)=\min\{1,(x/x_{\max})^{\alpha}\}$。零项跳过，不是先算 $\log 0$ 再乘零。小计数可信度低，权重小；大计数到达上限后不能再靠频次无限提高权重。

<figure class="paper-original" id="figure-1">
<div class="source-label"><strong>论文原件 · 图 1</strong><a href="https://aclanthology.org/D14-1162.pdf#page=4">PDF 第 4 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原图 1，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/figure-1.webp" width="737" height="413" alt="权重在 x 小于阈值时逐渐上升，达到阈值后固定为 1。">
</div>
<figcaption>原图 1及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">原文节选 · PDF 第 4 页</a></p>

Figure 1: Weighting function f with α = 3/4.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

图 1：取 α = 3/4 时的权重函数 f。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

用论文设定的 $x_{\max}=100$、$\alpha=3/4$ 算：计数 1、16、100、400 的权重约为 0.0316、0.253、1、1。若误差都是 2，其平方是 4，计数 16 那一对对损失贡献约 1.012，而计数 400 那一对贡献 4。这是给损失加权，不是把两词关系的概率设成 0.253。

</div>

另一个容易混淆的权重在[§4.2，第 7 页](https://aclanthology.org/D14-1162.pdf#page=7)。作者构建矩阵时，距离为 $d$ 的词对向计数贡献 $1/d$；刚才的 $f$ 则在矩阵建成后决定各项对损失有多大影响。一个作用于每次相遇，一个作用于累计总量。

## §4.3｜三种评估，三种分数

词类比测一种关系能否迁移，词相似度测向量排序与人的判断有多一致，命名实体识别则把向量作为特征放进真实任务。不要把三张表的数直接横向相减。

<figure class="paper-original" id="table-2">
<div class="source-label"><strong>论文原件 · 表 2</strong><a href="https://aclanthology.org/D14-1162.pdf#page=6">PDF 第 6 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原表 2，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/table-2.webp" width="737" height="1268" alt="词类比准确率，300 维 6B 语料条件下 GloVe 为 71.7%，SG† 为 69.1%。">
</div>
<figcaption>原表 2及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">原文节选 · PDF 第 6 页</a></p>

Table 2: Results on the word analogy task, given as percent accuracy. Underlined scores are best within groups of similarly-sized models; bold scores are best overall. HPCA vectors are publicly available [2]; (i)vLBL results are from (Mnih et al., 2013); skip-gram (SG) and CBOW results are from (Mikolov et al., 2013a,b); we trained SG† and CBOW† using the word2vec tool [3]. See text for details and a description of the SVD models.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

表 2：词类比任务结果，以百分比正确率表示。下划线代表同等规模组内最佳，粗体是总体最佳。HPCA 向量已公开（注 2）；(i)vLBL 结果来自 Mnih 等（2013）；Skip-gram（SG）和 CBOW 结果来自 Mikolov 等（2013a、b）；带 † 的 SG 与 CBOW 由作者用 word2vec 工具训练（注 3）。细节和 SVD 模型说明见正文。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先控制维度与语料规模。在 300 维、60 亿词元的组内，总正确率分别是 GloVe 71.7%、SG† 69.1%、CBOW† 65.7%。若直接用最末行的 75.0% 比前面的 69.1%，还换了语料与规模；差距就不能只归因于模型。

</div>

<figure class="paper-original" id="table-3">
<div class="source-label"><strong>论文原件 · 表 3</strong><a href="https://aclanthology.org/D14-1162.pdf#page=8">PDF 第 8 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原表 3，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/table-3.webp" width="737" height="640" alt="五个词相似度任务的斯皮尔曼等级相关结果。">
</div>
<figcaption>原表 3及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">原文节选 · PDF 第 8 页</a></p>

Table 3: Spearman rank correlation on word similarity tasks. All vectors are 300-dimensional. The CBOW∗ vectors are from the word2vec website and differ in that they contain phrase vectors.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

表 3：词相似度任务的斯皮尔曼等级相关。所有向量均为 300 维。带星号的 CBOW 向量来自 word2vec 网站，区别是它们还包含短语向量。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

若人把“舟／船”排得比“舟／山”更相似，模型是否也按这个顺序排？这种指标关注排序。只看 60 亿词元那组的 SCWS 列，SG† 的 58.1 高于 GloVe 的 53.9；不能把“总体表现好”误读为每个条件都赢。

</div>

<figure class="paper-original" id="table-4">
<div class="source-label"><strong>论文原件 · 表 4</strong><a href="https://aclanthology.org/D14-1162.pdf#page=9">PDF 第 9 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原表 4，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/table-4.webp" width="733" height="628" alt="命名实体识别使用 50 维特征，CoNLL 测试列中 HPCA 88.7，GloVe 88.3。">
</div>
<figcaption>原表 4及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">原文节选 · PDF 第 9 页</a></p>

Table 4: F1 score on NER task with 50d vectors. Discrete is the baseline without word vectors. We use publicly-available vectors for HPCA, HSMN, and CW. See text for details.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

表 4：使用 50 维词向量时命名实体识别任务的 F1 分数。Discrete 是不用词向量的基线。HPCA、HSMN 和 CW 使用公开向量，详见正文。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

看 Test 列：不加词向量的基线为 85.4，加入 GloVe 后为 88.3，增加 2.9 个 F1 点。但 HPCA 是 88.7，略高于 GloVe。与无词向量基线相比有所帮助，和始终超过其他向量，是两种不同断言。

</div>

## §§4.4–4.7｜换一个控制条件，结论还成立吗？

<figure class="paper-original wide-source" id="figure-2">
<div class="source-label"><strong>论文原件 · 图 2</strong><a href="https://aclanthology.org/D14-1162.pdf#page=7">PDF 第 7 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原图 2，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/figure-2.webp" width="1495" height="558" alt="词向量维度与上下文窗口对类比正确率的影响，区分语义、句法和总成绩三条曲线。">
</div>
<figcaption>原图 2及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">原文节选 · PDF 第 7 页</a></p>

Figure 2: Accuracy on the analogy task as function of vector size and window size/type. All models are trained on the 6 billion token corpus. In (a), the window size is 10. In (b) and (c), the vector size is 100.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

图 2：类比正确率随向量维度、窗口宽度和窗口类型的变化。所有模型均用 60 亿词元语料训练。(a) 固定窗口宽度为 10；(b)、(c) 固定向量维度为 100。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

找图 (a) 曲线开始变平的地方，再看 (b) 和 (c) 的蓝线与绿线。语义关系可能跨得较远；句法提示往往就在近邻，且方向有用。把窗口开大，未必使每类任务同时获益。

</div>

<figure class="paper-original" id="figure-3">
<div class="source-label"><strong>论文原件 · 图 3</strong><a href="https://aclanthology.org/D14-1162.pdf#page=9">PDF 第 9 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原图 3，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/figure-3.webp" width="740" height="541" alt="不同语料上的类比成绩；维基百科数据更小也可能在语义类比上占优。">
</div>
<figcaption>原图 3及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-8" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">原文节选 · PDF 第 9 页</a></p>

Figure 3: Accuracy on the analogy task for 300-dimensional vectors trained on different corpora.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

图 3：在不同语料上训练的 300 维向量在词类比任务上的正确率。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

维度固定为 300，但各柱的语料来源也变了。语义类比包含地名关系，较小的维基百科语料也可能比更大的新闻语料更贴题。这个结果提示检查语料与题目的匹配程度，并未单独识别语料规模的因果效应。

</div>

<figure class="paper-original wide-source" id="figure-4">
<div class="source-label"><strong>论文原件 · 图 4</strong><a href="https://aclanthology.org/D14-1162.pdf#page=10">PDF 第 10 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原图 4，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/figure-4.webp" width="1495" height="779" alt="在共同语料与窗口设定下，比较 GloVe 与 CBOW、Skip-gram 的词类比成绩和耗时。">
</div>
<figcaption>原图 4及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-9" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=10">原文节选 · PDF 第 10 页</a></p>

Figure 4: Overall accuracy on the word analogy task as a function of training time, which is governed by the number of iterations for GloVe and by the number of negative samples for CBOW (a) and skip-gram (b). In all cases, we train 300-dimensional vectors on the same 6B token corpus (Wikipedia 2014 + Gigaword 5) with the same 400,000 word vocabulary, and use a symmetric context window of size 10.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

图 4：词类比整体正确率随训练时间的变化。时间由 GloVe 的迭代次数、CBOW（a）和 Skip-gram（b）的负样本数控制。各实验都在相同的 60 亿词元语料（维基百科 2014 与 Gigaword 5）上训练 300 维向量，使用同样的 40 万词词表和宽度为 10 的对称窗口。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

上轴单位是小时，下方两条轴分别是迭代数和负样本数。要在相同时间下比较，应从上轴选定一个时间，向下读两条曲线。论文还另列了建共现矩阵所需的时间，不能把训练曲线直接当成每种机器上从原始语料起跑的速度排名。

</div>

<details markdown="block">
<summary>自测：若两个概率都微乎其微，为什么比值仍可能很大？</summary>

例如在课程自拟数据里，一边是百万分之九，另一边是百万分之一，比值仍为 9。如果实际观察次数很少，这个比值可能并不稳定。比值说明区分方向，权重函数处理低计数的影响，二者回答不同问题。

</details>

## 出处与许可 { #credits }

Jeffrey Pennington、Richard Socher、Christopher D. Manning：[GloVe: Global Vectors for Word Representation](https://aclanthology.org/D14-1162/)，EMNLP 2014，1532–1543，DOI 10.3115/v1/D14-1162。

原文及原图表 © 2014 Association for Computational Linguistics。按 [ACL 版权政策](https://aclanthology.org/faq/copyright/)，本页所用原作及本页改编内容按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 提供，限非商业使用、署名、相同方式共享，不适用仓库代码的 MIT 许可。改编包括摘选、整理断行、图表裁取、中译、公式重排与教学注释。译文和课程解读不是作者原稿；完整正文及参考文献见[正式 PDF](https://aclanthology.org/D14-1162.pdf)。

[返回经典论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
