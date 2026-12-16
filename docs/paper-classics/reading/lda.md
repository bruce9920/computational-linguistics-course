---
hide:
  - navigation
---

# LDA：一篇文章为什么可以有几个主题？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Latent Dirichlet Allocation*

David M. Blei、Andrew Y. Ng、Michael I. Jordan · JMLR 3，2003，993–1022 · [出版记录](https://www.jmlr.org/papers/v3/blei03a.html) · [英文原文 PDF](https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf) · [论文索引](../../paper-library.md)

[先算“开幕”究竟从哪个主题来](#mixture){ .paper-jump }

<span class="paper-scope">原文短句对读与中文精讲，非全文翻译。原图表和完整推导请看各节标明的 PDF 页；算例和示意图为课程自编。</span>

</div>

## §3｜先分清是谁在“混合” { #mixture }

“学校体育馆举办摄影展开幕式。”如果要把整篇报道塞进“体育”和“艺术”二选一的文件夹，体育馆和摄影展就会抢夺唯一的标签。论文把选择主题的动作往下挪了一层。

<div class="cl-parallel-pair" id="excerpt-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf#page=4">原文节选 · PDF 第 4 页</a></p>

The basic idea is that documents are represented as random mixtures over latent topics, where each topic is characterized by a distribution over words.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

基本想法是：每篇文档用若干潜在主题的随机混合来表示，每个主题则由一个词上的概率分布刻画。

</div>

</div>

[对照原图 1 与式 (3)，PDF 第 5 页](https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf#page=5)。先看套框：外框重复 $M$ 篇文档，内框在一篇中重复 $N$ 个词位。文档抽一次主题比例 $\theta$；每个词位 $n$ 再选一次主题 $z_n$，然后选词 $w_n$。语料层的 $\alpha$ 决定主题比例的先验，$\beta$ 的每一行是一类主题上的词分布。原文还给出文长的泊松假设；下面固定文长，和作者后续处理一致。

假定一篇文章的体育、艺术两类主题比例是 0.6 和 0.4。在体育主题下，“开幕”的概率是 0.05；在艺术主题下，它是 0.20。其余概率留给别的词。

<figure class="course-drawing" markdown="span">
![体育路径贡献 0.03，艺术路径贡献 0.08；相加得到词概率 0.11。](../../assets/images/classics/lda/lesson.svg)
<figcaption>课程自绘 · 同一个词，两条生成路径</figcaption>
</figure>
给定这篇文章的比例，不知道词来自哪个主题，就把两个互斥来源的概率相加：

$$
P(w_n=\text{开幕}\mid\theta,\beta)
=\sum_k \theta_k\beta_{k,\text{开幕}}=0.11.
$$

反过来，已看到“开幕”，要问它来自艺术主题的概率，就在总量中找艺术分支占多少：$0.08/0.11\approx72.7\%$。文档里权重较小的主题，在这个词位反而更可能。**0.4 是整篇的混合比例，72.7% 是看见这个词后对其来源的判断。**

## §§3–5｜手算里缺的，正是论文要推断的量

刚才是教师把 $\theta$ 告诉你了。实际拿到的通常只有词。把[式 (3)](https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf#page=5)从内到外读：每个位置先对可能的主题求和，接着把各位置的概率相乘；最后对**整篇共享的** $\theta$ 做积分。若对每个词重新抽一个互不相关的文档比例，就丢了同篇词位之间的联系。

[图 5、图 6，PDF 第 11 至 13 页](https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf#page=11)把任务反过来。作者以较容易计算的分布近似后验：一组参数表征整篇文档，另一组参数给每个词位分配主题权重；交替更新，直到近似稳定。它没有在字典中预先把“开幕”写死为体育词或艺术词。这里用的是论文的变分推断思路，不要把其他实现常用的采样法当成本文的原算法。

## §§6–7｜图上的颜色是不是人工标注？

[图 8，PDF 第 17 页](https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf#page=17)把同一则新闻里的词标成不同颜色。回读前一页说明：一个主题对应的近似概率超过 0.9 才按该主题着色。这是模型的推断，不是人工核实的标准答案。原文还指出，同一专名里的词可能被分给几个主题，因为基础模型忽略词序。

[图 9 与表 1，PDF 第 18 至 19 页](https://www.jmlr.org/papers/volume3/blei03a/blei03a.pdf#page=18)回答另一个问题：模型对未参与训练的文档赋予多高的概率？困惑度越低，按词折算的预测越好。表 1 专看两种对照模型的过拟合，**表中两列都不是 LDA**。即使在图 9 读出了更低的困惑度，也还没有证明人觉得那些主题更自然。

<details markdown="block">
<summary>自测：若体育主题的比例降至 0.2，而两个词概率不变呢？</summary>

体育路径是 $0.2\times0.05=0.01$，艺术路径是 $0.8\times0.20=0.16$。词概率变成 0.17，观察到“开幕”后，艺术主题的条件概率变成 $16/17$。两次算例都把主题比例当成已知量，不能据此声称已训练出 LDA。

</details>

[返回经典论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
