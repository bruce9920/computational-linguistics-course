---
hide:
  - navigation
search:
  boost: 0.22
---

# GloVe：冰和蒸汽都与水有关，如何把它们区分开？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*GloVe: Global Vectors for Word Representation*

Jeffrey Pennington、Richard Socher、Christopher D. Manning · EMNLP 2014，1532–1543 · [出版记录](https://aclanthology.org/D14-1162/) · [英文原文 PDF](https://aclanthology.org/D14-1162.pdf) · 对读范围：摘要至致谢，含正文、脚注、公式和原图表。参考文献见[原文末两页](https://aclanthology.org/D14-1162.pdf#page=11)。图表内的英文保留原貌，中文读图提示和课程笔记与译文分开。

[从表 1 的冰与蒸汽读起](#ratio){ .paper-jump }

</div>

## 摘要　Abstract

<div class="cl-parallel-pair" id="glove-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=1">英文原文 · 摘要 · PDF 第 1 页</a></p>

Recent methods for learning vector space representations of words have succeeded in capturing fine-grained semantic and syntactic regularities using vector arithmetic, but the origin of these regularities has remained opaque. We analyze and make explicit the model properties needed for such regularities to emerge in word vectors. The result is a new global log-bilinear regression model that combines the advantages of the two major model families in the literature: global matrix factorization and local context window methods. Our model efficiently leverages statistical information by training only on the nonzero elements in a word-word co-occurrence matrix, rather than on the entire sparse matrix or on individual context windows in a large corpus. The model produces a vector space with meaningful substructure, as evidenced by its performance of 75% on a recent word analogy task. It also outperforms related models on similarity tasks and named entity recognition.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

近来的词向量空间表示学习方法，已经能通过向量运算捕捉细致的语义和句法规律，但这些规律从何而来仍不清楚。我们分析并明确了让词向量呈现这些规律所需的模型性质。由此得到一种新的全局对数双线性回归模型，兼具文献中两大类模型的优势：全局矩阵分解和局部上下文窗口方法。我们的模型只在词与词的共现矩阵的非零元素上训练，而不是遍历整个稀疏矩阵或大型语料中一个个上下文窗口，因而能高效利用统计信息。模型生成的向量空间具有有意义的内部结构，证据是在最近一项词类比任务中取得了 75% 的成绩。在相似度任务和命名实体识别方面，它也胜过相关模型。

</div>

</div>

## 1　引言 · Introduction

<div class="cl-parallel-pair" id="glove-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=1">英文原文 · 1 · PDF 第 1 页</a></p>

Semantic vector space models of language represent each word with a real-valued vector. These vectors can be used as features in a variety of applications, such as information retrieval (Manning et al., 2008), document classification (Sebastiani, 2002), question answering (Tellex et al., 2003), named entity recognition (Turian et al., 2010), and parsing (Socher et al., 2013).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

语言的语义向量空间模型用一个实数向量表示每个词。这些向量可以作为特征，用于信息检索（Manning 等，2008）、文档分类（Sebastiani，2002）、问答（Tellex 等，2003）、命名实体识别（Turian 等，2010）和句法分析（Socher 等，2013）等应用。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=1">英文原文 · 1 · PDF 第 1 页</a></p>

Most word vector methods rely on the distance or angle between pairs of word vectors as the primary method for evaluating the intrinsic quality of such a set of word representations. Recently, Mikolov et al. (2013c) introduced a new evaluation scheme based on word analogies that probes the finer structure of the word vector space by examining not the scalar distance between word vectors, but rather their various dimensions of difference. For example, the analogy “king is to queen as man is to woman” should be encoded in the vector space by the vector equation king − queen = man − woman. This evaluation scheme favors models that produce dimensions of meaning, thereby capturing the multi-clustering idea of distributed representations (Bengio, 2009).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

大多数词向量方法主要依靠两个词向量之间的距离或夹角，评价一组词表示的内在质量。最近，Mikolov 等（2013c）提出了一种基于词类比的新评价方案。它不再考察词向量间一个标量形式的距离，而是考察它们在不同维度上的差异，以探查词向量空间更细致的结构。例如，“国王之于王后，如同男人之于女人”这一类比，应该在向量空间中编码为等式 king − queen = man − woman。这种评估方案青睐能够产生意义维度的模型，从而体现分布式表示的多重聚类思想（Bengio，2009）。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=1">英文原文 · 1 · PDF 第 1 页</a></p>

The two main model families for learning word vectors are: 1) global matrix factorization methods, such as latent semantic analysis (LSA) (Deerwester et al., 1990) and 2) local context window methods, such as the skip-gram model of Mikolov et al. (2013c). Currently, both families suffer significant drawbacks. While methods like LSA efficiently leverage statistical information, they do relatively poorly on the word analogy task, indicating a sub-optimal vector space structure. Methods like skip-gram may do better on the analogy task, but they poorly utilize the statistics of the corpus since they train on separate local context windows instead of on global co-occurrence counts.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

学习词向量的模型主要有两类：一是全局矩阵分解方法，例如潜在语义分析（LSA；Deerwester 等，1990）；二是局部上下文窗口方法，例如 Mikolov 等（2013c）的 skip-gram 模型。目前，两类方法都有明显缺陷。LSA 等方法能高效利用统计信息，词类比表现却相对较差，说明向量空间结构不够理想。skip-gram 等方法可能在类比任务上做得更好，但没有充分利用语料统计信息，因为它们逐个局部窗口训练，没有直接使用全局共现次数。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=1">英文原文 · 1 · PDF 第 1 页</a></p>

In this work, we analyze the model properties necessary to produce linear directions of meaning and argue that global log-bilinear regression models are appropriate for doing so. We propose a specific weighted least squares model that trains on global word-word co-occurrence counts and thus makes efficient use of statistics. The model produces a word vector space with meaningful substructure, as evidenced by its state-of-the-art performance of 75% accuracy on the word analogy dataset. We also demonstrate that our methods outperform other current methods on several word similarity tasks, and also on a common named entity recognition (NER) benchmark.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本文分析产生表示意义的线性方向所需的模型性质，并论证全局对数双线性回归模型适合这一目标。我们提出一种具体的加权最小二乘模型，在全局词对共现计数上训练，从而高效利用统计信息。模型生成的词向量空间有富含意义的内部结构，证据是它在词类比数据集上达到当时领先的 75% 准确率。我们还表明，本方法在多项词相似度任务和一个常用的命名实体识别（NER）基准上超过了当时的其他方法。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=1">英文原文 · 1 · PDF 第 1 页</a></p>

We provide the source code for the model as well as trained word vectors at http://nlp.stanford.edu/projects/glove/.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们在 [GloVe 项目页](https://nlp.stanford.edu/projects/glove/)提供模型源代码和训练好的词向量。

</div>

</div>

> **读前笔记**　“国王”和“王后”靠得很近，只告诉我们这两个词相似。若从 king 走向 queen 的方向和步长也能把 man 带到 woman 附近，空间就多记住了一种可迁移的关系。作者接下来要找的是：语料中的什么数值，能给这个“有方向的差”提供训练信号？

## 2　相关工作 · Related Work

<div class="cl-parallel-pair" id="glove-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Matrix Factorization Methods. Matrix factorization methods for generating low-dimensional word representations have roots stretching as far back as LSA. These methods utilize low-rank approximations to decompose large matrices that capture statistical information about a corpus. The particular type of information captured by such matrices varies by application. In LSA, the matrices are of “term-document” type, i.e., the rows correspond to words or terms, and the columns correspond to different documents in the corpus. In contrast, the Hyperspace Analogue to Language (HAL) (Lund and Burgess, 1996), for example, utilizes matrices of “term-term” type, i.e., the rows and columns correspond to words and the entries correspond to the number of times a given word occurs in the context of another given word.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**矩阵分解方法。** 用矩阵分解生成低维词表示，可以追溯到 LSA。这些方法采用低秩近似分解记录语料统计信息的大矩阵。矩阵具体记录什么信息因应用而异。LSA 用“词项—文档”矩阵，每一行对应一个词或词项，每一列对应语料库中的一篇文档。相比之下，超空间语言类比模型（HAL；Lund 和 Burgess，1996）等用“词项—词项”矩阵，行和列都对应词，单元格记录给定词在另一个词的上下文中出现的次数。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-8" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

A main problem with HAL and related methods is that the most frequent words contribute a disproportionate amount to the similarity measure: the number of times two words co-occur with the or and, for example, will have a large effect on their similarity despite conveying relatively little about their semantic relatedness. A number of techniques exist that addresses this shortcoming of HAL, such as the COALS method (Rohde et al., 2006), in which the co-occurrence matrix is first transformed by an entropy- or correlation-based normalization. An advantage of this type of transformation is that the raw co-occurrence counts, which for a reasonably sized corpus might span 8 or 9 orders of magnitude, are compressed so as to be distributed more evenly in a smaller interval. A variety of newer models also pursue this approach, including a study (Bullinaria and Levy, 2007) that indicates that positive pointwise mutual information (PPMI) is a good transformation. More recently, a square root type transformation in the form of Hellinger PCA (HPCA) (Lebret and Collobert, 2014) has been suggested as an effective way of learning word representations.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

HAL 和相关方法的主要问题之一是，最高频词对相似度的贡献过大。例如，两个词分别与 *the* 或 *and* 共现的次数会强烈影响二者的相似度，却很少反映二者语义上的关联。已有多种技术解决这一缺点，如 COALS 方法（Rohde 等，2006）先用基于熵或相关性的归一化变换共现矩阵。这类变换的好处是，原始共现计数在一定规模的语料中可能跨越八九个数量级，压缩后能在较小区间内分布得更均匀。许多新模型也采用这一思路，Bullinaria 和 Levy（2007）的研究就指出，正点互信息（PPMI）是一种好的变换。最近又有人提出，Hellinger 主成分分析（HPCA；Lebret 和 Collobert，2014）这种平方根型变换能有效学习词表示。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-9" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Shallow Window-Based Methods. Another approach is to learn word representations that aid in making predictions within local context windows. For example, Bengio et al. (2003) introduced a model that learns word vector representations as part of a simple neural network architecture for language modeling. Collobert and Weston (2008) decoupled the word vector training from the downstream training objectives, which paved the way for Collobert et al. (2011) to use the full context of a word for learning the word representations, rather than just the preceding context as is the case with language models.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**基于窗口的浅层方法。** 另一种思路是学习有助于在局部上下文窗口中进行预测的词表示。例如，Bengio 等（2003）把词向量表示的学习放进简单的神经网络语言模型中。Collobert 和 Weston（2008）将词向量训练与下游训练目标分开，由此，Collobert 等（2011）得以利用一个词的完整上下文学习词表示，而不必像语言模型那样只用上文。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-10" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Recently, the importance of the full neural network structure for learning useful word representations has been called into question. The skip-gram and continuous bag-of-words (CBOW) models of Mikolov et al. (2013a) propose a simple single-layer architecture based on the inner product between two word vectors. Mnih and Kavukcuoglu (2013) also proposed closely-related vector log-bilinear models, vLBL and ivLBL, and Levy et al. (2014) proposed explicit word embeddings based on a PPMI metric.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

近来，有人质疑：学习有用的词表示，完整的神经网络结构究竟有多重要？Mikolov 等（2013a）的 skip-gram 和连续词袋（CBOW）模型提出了以两个词向量内积为基础的简单单层架构。Mnih 和 Kavukcuoglu（2013）也提出了密切相关的向量对数双线性模型 vLBL 和 ivLBL，Levy 等（2014）则提出基于 PPMI 指标的显式词嵌入。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-11" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

In the skip-gram and ivLBL models, the objective is to predict a word’s context given the word itself, whereas the objective in the CBOW and vLBL models is to predict a word given its context. Through evaluation on a word analogy task, these models demonstrated the capacity to learn linguistic patterns as linear relationships between the word vectors.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

skip-gram 和 ivLBL 的目标是给定词本身预测其上下文，而 CBOW 和 vLBL 的目标是给定上下文预测词。词类比任务的评估表明，这些模型能把语言规律学成词向量之间的线性关系。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-12" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Unlike the matrix factorization methods, the shallow window-based methods suffer from the disadvantage that they do not operate directly on the co-occurrence statistics of the corpus. Instead, these models scan context windows across the entire corpus, which fails to take advantage of the vast amount of repetition in the data.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

相对于矩阵分解，基于窗口的浅层方法的不足是不能直接利用语料的共现统计。它们逐个扫描整个语料中的上下文窗口，没能利用数据中的大量重复。

</div>

</div>

## 3　GloVe 模型 · The GloVe Model { #ratio }

<div class="cl-parallel-pair" id="glove-pair-13" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=2">英文原文 · 3 · PDF 第 2 页</a></p>

The statistics of word occurrences in a corpus is the primary source of information available to all unsupervised methods for learning word representations, and although many such methods now exist, the question still remains as to how meaning is generated from these statistics, and how the resulting word vectors might represent that meaning. In this section, we shed some light on this question. We use our insights to construct a new model for word representation which we call GloVe, for Global Vectors, because the global corpus statistics are captured directly by the model.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

对所有无监督词表示学习方法来说，语料中词出现的统计规律都是主要的信息来源。尽管已有很多这样的方法，意义如何从这些统计量中产生，得到的词向量又如何表示这种意义，依然有待回答。本节试图澄清这个问题。我们由此构造出一个新的词表示模型，称作 GloVe，即“全局向量”（Global Vectors），因为模型直接捕捉语料库的全局统计信息。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-14" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=2">英文原文 · 3 · PDF 第 2–3 页</a></p>

First we establish some notation. Let the matrix of word-word co-occurrence counts be denoted by $X$, whose entries $X_{ij}$ tabulate the number of times word $j$ occurs in the context of word $i$. Let $X_i=\sum_k X_{ik}$ be the number of times any word appears in the context of word $i$. Finally, let $P_{ij}=P(j\mid i)=X_{ij}/X_i$ be the probability that word $j$ appear in the context of word $i$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

先约定符号。用 $X$ 表示词与词的共现计数矩阵，元素 $X_{ij}$ 记录词 $j$ 在词 $i$ 的上下文里出现的次数。记 $X_i=\sum_k X_{ik}$ 为所有词在词 $i$ 上下文中出现的总次数。最后，记 $P_{ij}=P(j\mid i)=X_{ij}/X_i$ 为词 $j$ 出现在词 $i$ 上下文中的概率。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-15" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文原文 · 3 · PDF 第 3 页</a></p>

We begin with a simple example that showcases how certain aspects of meaning can be extracted directly from co-occurrence probabilities. Consider two words i and j that exhibit a particular aspect of interest; for concreteness, suppose we are interested in the concept of thermodynamic phase, for which we might take i = ice and j = steam. The relationship of these words can be examined by studying the ratio of their co-occurrence probabilities with various probe words, k. For words k related to ice but not steam, say k = solid, we expect the ratio $P_{ik}$/$P_{jk}$ will be large. Similarly, for words k related to steam but not ice, say k = gas, the ratio should be small. For words k like water or fashion, that are either related to both ice and steam, or to neither, the ratio should be close to one. Table 1 shows these probabilities and their ratios for a large corpus, and the numbers confirm these expectations. Compared to the raw probabilities, the ratio is better able to distinguish relevant words (solid and gas) from irrelevant words (water and fashion) and it is also better able to discriminate between the two relevant words.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

先用一个简单例子展示如何直接从共现概率中提取意义的某些方面。取两个能体现我们感兴趣的特性的词 $i$、$j$。具体说，假设我们关心热力学中的相态，可以取 $i$ 为冰（ice），$j$ 为蒸汽（steam）。考察它们分别与各种探测词 $k$ 的共现概率之比，就能研究两词的关系。若 $k$ 和冰相关而与蒸汽无关，如 solid（固态的），我们预期 $P_{ik}/P_{jk}$ 很大。相应地，若 $k$ 与蒸汽有关而与冰无关，如 gas（气体），比值就应很小。对于 water（水）、fashion（时尚）这样与两者都相关或都无关的词，比值应接近 1。表 1 列出大型语料中的概率及其比值，数字证实了这些预期。与原始概率相比，比值既更能把相关词（solid、gas）同无关词（water、fashion）区分开来，也更能区分两个相关词。

</div>

</div>

<figure class="paper-original wide-source" id="table-1">
<div class="source-label"><strong>论文原件 · 表 1</strong><a href="https://aclanthology.org/D14-1162.pdf#page=3">PDF 第 3 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原表 1，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/table-1.webp" width="1495" height="426" alt="ice 和 steam 对 solid、gas、water 与 fashion 的条件概率及比值。">
</div>
<figcaption>原表 1及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文图表题注 · PDF 第 3 页</a></p>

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

<div class="cl-parallel-pair" id="glove-pair-16" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文原文 · 3 · PDF 第 3 页</a></p>

The above argument suggests that the appropriate starting point for word vector learning should be with ratios of co-occurrence probabilities rather than the probabilities themselves. Noting that the ratio $P_{ik}$/$P_{jk}$ depends on three words i, j, and k, the most general model takes the form,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

以上论证表明，学习词向量的合适起点应当是共现概率之比，而不是这些概率本身。注意到比值 $P_{ik}/P_{jk}$ 取决于 $i,j,k$ 三个词，最一般的模型形式为：

</div>

</div>

$$
F(w_i,w_j,\tilde w_k)=\frac{P_{ik}}{P_{jk}}.\qquad(1)
$$

<div class="cl-parallel-pair" id="glove-pair-17" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文原文 · 3 · PDF 第 3 页</a></p>

where $w\in\mathbb R^d$ are word vectors and $\tilde w\in\mathbb R^d$ are separate context word vectors whose role will be discussed in Section 4.2. In this equation, the right-hand side is extracted from the corpus, and F may depend on some as-of-yet unspecified parameters. The number of possibilities for F is vast, but by enforcing a few desiderata we can select a unique choice. First, we would like F to encode the information present the ratio $P_{ik}$/$P_{jk}$ in the word vector space. Since vector spaces are inherently linear structures, the most natural way to do this is with vector differences. With this aim, we can restrict our consideration to those functions F that depend only on the difference of the two target words, modifying Eqn. (1) to,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

其中 $w\in\mathbb R^d$ 为词向量，$\tilde w\in\mathbb R^d$ 为另设的上下文词向量，其作用将在第 4.2 节讨论。等式右边从语料中提取，$F$ 可能依赖某些尚未指定的参数。$F$ 有大量选择，但通过施加几项期望的条件，就能选定一种。首先，我们希望 $F$ 把比值 $P_{ik}/P_{jk}$ 包含的信息编码到词向量空间里。向量空间天生具有线性结构，最自然的做法就是用向量差。为此，我们只考虑对两个目标词仅通过它们的差起作用的函数 $F$，把式（1）改为：

</div>

</div>

$$
F(w_i-w_j,\tilde w_k)=\frac{P_{ik}}{P_{jk}}.\qquad(2)
$$

<div class="cl-parallel-pair" id="glove-pair-18" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文原文 · 3 · PDF 第 3 页</a></p>

Next, we note that the arguments of F in Eqn. (2) are vectors while the right-hand side is a scalar. While F could be taken to be a complicated function parameterized by, e.g., a neural network, doing so would obfuscate the linear structure we are trying to capture. To avoid this issue, we can first take the dot product of the arguments,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

再看式（2）：$F$ 的参数是向量，右边却是一个标量。虽然可以让 $F$ 成为复杂的函数，比如交给神经网络来参数化，但这会掩盖我们希望捕捉的线性结构。为避免这个问题，可以先对参数取点积：

</div>

</div>

$$
F\big((w_i-w_j)^\top\tilde w_k\big)=\frac{P_{ik}}{P_{jk}}.\qquad(3)
$$

<div class="cl-parallel-pair" id="glove-pair-19" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文原文 · 3 · PDF 第 3 页</a></p>

which prevents F from mixing the vector dimensions in undesirable ways. Next, note that for word-word co-occurrence matrices, the distinction between a word and a context word is arbitrary and that we are free to exchange the two roles. To do so consistently, we must not only exchange $w\leftrightarrow\tilde w$ but also $X\leftrightarrow X^\top$. Our final model should be invariant under this relabeling, but Eqn. (3) is not.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这样可以防止 $F$ 以不希望的方式混合向量各维度。再注意，对于词与词的共现矩阵，区分目标词和上下文词是一种人为约定，两者角色可以互换。要一致地做到这一点，既要互换 $w$ 与 $\tilde w$，也要互换 $X$ 和 $X^\top$。最终模型应在这种重新标记下保持不变，式（3）却不满足这一点。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-20" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文原文 · 3 · PDF 第 3 页</a></p>

However, the symmetry can be restored in two steps. First, we require that F be a homomorphism between the groups $(\mathbb R,+)$ and $(\mathbb R_{>0},\times)$, i.e.,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

不过，只要两步就能恢复对称性。第一步，要求 $F$ 是群 $(\mathbb R,+)$ 和 $(\mathbb R_{>0},\times)$ 之间的同态，即：

</div>

</div>

$$
F\big((w_i-w_j)^\top\tilde w_k\big)=\frac{F(w_i^\top\tilde w_k)}{F(w_j^\top\tilde w_k)}.\qquad(4)
$$

<div class="cl-parallel-pair" id="glove-pair-21" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文原文 · 3 · PDF 第 3 页</a></p>

which, by Eqn. (3), is solved by,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

根据式（3），下面的取法就能满足这个等式：

</div>

</div>

$$
F(w_i^\top\tilde w_k)=P_{ik}=\frac{X_{ik}}{X_i}.\qquad(5)
$$

<div class="cl-parallel-pair" id="glove-pair-22" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=3">英文原文 · 3 · PDF 第 3 页</a></p>

The solution to Eqn. (4) is F = exp, or,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

式（4）的解取 $F=\exp$，即：

</div>

</div>

$$
w_i^\top\tilde w_k=\log P_{ik}=\log X_{ik}-\log X_i.\qquad(6)
$$

<div class="cl-parallel-pair" id="glove-pair-23" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

Next, we note that Eqn. (6) would exhibit the exchange symmetry if not for the $\log X_i$ on the right-hand side. However, this term is independent of k so it can be absorbed into a bias $b_i$ for $w_i$. Finally, adding an additional bias $\tilde b_k$ for $\tilde w_k$ restores the symmetry,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

接下来注意，若不是右侧有 $\log X_i$，式（6）就有了交换对称性。但这一项与 $k$ 无关，可以吸收到目标词向量 $w_i$ 的偏置 $b_i$ 中。最后，再给 $\tilde w_k$ 添加一个偏置 $\tilde b_k$，就恢复了对称性：

</div>

</div>

$$
w_i^\top\tilde w_k+b_i+\tilde b_k=\log X_{ik}.\qquad(7)
$$

> **推导笔记**　式（3）把一个向量差压成数字。式（4）说，这个差应当变成一个比值。因为 $\exp(a-b)=\exp(a)/\exp(b)$，指数函数正好能做到这一点；这并不排除改变尺度后的指数函数。把表 1 的 8.9 和 0.085 取自然对数，分别约为 2.19 和 −2.47。换一个探测词，同一个“冰 − 蒸汽”在这个词方向上的投影就会变号。式（7）是拟合目标，不保证低维向量能精确还原所有计数。

<div class="cl-parallel-pair" id="glove-pair-24" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

Eqn. (7) is a drastic simplification over Eqn. (1), but it is actually ill-defined since the logarithm diverges whenever its argument is zero. One resolution to this issue is to include an additive shift in the logarithm, $\log X_{ik}$ → $\log(1+X_{ik})$, which maintains the sparsity of X while avoiding the divergences. The idea of factorizing the log of the co-occurrence matrix is closely related to LSA and we will use the resulting model as a baseline in our experiments. A main drawback to this model is that it weighs all co-occurrences equally, even those that happen rarely or never. Such rare co-occurrences are noisy and carry less information than the more frequent ones — yet even just the zero entries account for 75–95% of the data in X, depending on the vocabulary size and corpus.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

式（7）比式（1）简化了很多，但其实没有处处良好定义，因为对数的自变量为零时会发散。一种解决办法是在对数内部加一个常数，把 $\log X_{ik}$ 换成 $\log(1+X_{ik})$，既保持 $X$ 的稀疏性，又避开发散。分解共现矩阵的对数这一思路与 LSA 密切相关，我们会把得到的模型用作实验基线。它的主要缺点是对所有共现一视同仁，连极少发生或从未发生的也不例外。罕见的共现噪声大，所含信息不如更常见的共现多，可是，视词表大小和语料而定，光是零元素就占了 $X$ 中数据的 75% 到 95%。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-25" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

We propose a new weighted least squares regression model that addresses these problems. Casting Eqn. (7) as a least squares problem and introducing a weighting function $f(X_{ij})$ into the cost function gives us the model

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

为解决这些问题，我们提出一种新的加权最小二乘回归模型。将式（7）写成最小二乘问题，并在代价函数里引入权重函数 $f(X_{ij})$，就得到：

</div>

</div>

$$
J=\sum_{i,j=1}^V f(X_{ij})\big(w_i^\top\tilde w_j+b_i+\tilde b_j-\log X_{ij}\big)^2.\qquad(8)
$$

<div class="cl-parallel-pair" id="glove-pair-26" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

where V is the size of the vocabulary. The weighting function should obey the following properties:

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

其中 $V$ 为词表大小。权重函数应满足以下性质：

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-27" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

1\. $f(0)=0$. If $f$ is viewed as a continuous function, it should vanish as $x\to0$ fast enough that the $\lim_{x\to0}f(x)\log^2 x$ is finite.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

① $f(0)=0$。若把 $f$ 看成连续函数，当 $x\to 0$ 时它应足够快地趋于零，使 $\lim_{x\to0}f(x)\log^2 x$ 有限。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-28" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

2\. $f(x)$ should be non-decreasing so that rare co-occurrences are not overweighted.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

② $f(x)$ 应当单调不减，避免给罕见共现过大的权重。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-29" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

3\. $f(x)$ should be relatively small for large values of x, so that frequent co-occurrences are not overweighted.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

③ 当 $x$ 很大时，$f(x)$ 应相对较小，避免给频繁共现过大的权重。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-30" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

Of course a large number of functions satisfy these properties, but one class of functions that we found to work well can be parameterized as,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

当然，许多函数都能满足这些性质。我们发现其中一类效果良好，可用以下参数表示：

</div>

</div>

$$
f(x)=\begin{cases}(x/x_{\max})^\alpha&x<x_{\max},\\1&\text{otherwise}.\end{cases}\qquad(9)
$$

<figure class="paper-original" id="figure-1">
<div class="source-label"><strong>论文原件 · 图 1</strong><a href="https://aclanthology.org/D14-1162.pdf#page=4">PDF 第 4 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原图 1，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/figure-1.webp" width="737" height="413" alt="权重在 x 小于阈值时逐渐上升，达到阈值后固定为 1。">
</div>
<figcaption>原图 1及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文图表题注 · PDF 第 4 页</a></p>

Figure 1: Weighting function f with α = 3/4.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

图 1：取 α = 3/4 时的权重函数 f。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-31" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3 · PDF 第 4 页</a></p>

The performance of the model depends weakly on the cutoff, which we fix to $x_{max}$ = 100 for all our experiments. We found that α = 3/4 gives a modest improvement over a linear version with α = 1. Although we offer only empirical motivation for choosing the value 3/4, it is interesting that a similar fractional power scaling was found to give the best performance in (Mikolov et al., 2013a).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

模型表现对截断点不太敏感，全部实验都固定 $x_{\max}=100$。我们发现 $\alpha=3/4$ 比 $\alpha=1$ 的线性版本略有改善。虽然选择 3/4 只出于经验，有意思的是，Mikolov 等（2013a）也发现类似的分数次幂缩放取得了最佳表现。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

用论文设定的 $x_{\max}=100$、$\alpha=3/4$ 算：计数 1、16、100、400 的权重约为 0.0316、0.253、1、1。若误差都是 2，其平方是 4，计数 16 那一对对损失贡献约 1.012，而计数 400 那一对贡献 4。这是给损失加权，不是把两词关系的概率设成 0.253。

</div>

> **实现笔记**　先找出 $X_{ij}>0$ 的格子，再计算其对数和损失。不要先算 $\log 0$ 再乘零。前面提过的 $\log(1+X)$ 是另一种基线，不是式（8）偷偷加上的 1。

### 3.1　和其他模型的关系 · Relationship to Other Models

<div class="cl-parallel-pair" id="glove-pair-32" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3.1 · PDF 第 4 页</a></p>

Because all unsupervised methods for learning word vectors are ultimately based on the occurrence statistics of a corpus, there should be commonalities between the models. Nevertheless, certain models remain somewhat opaque in this regard, particularly the recent window-based methods like skip-gram and ivLBL. Therefore, in this subsection we show how these models are related to our proposed model, as defined in Eqn. (8).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

既然所有无监督词向量学习方法最终都以语料出现统计为基础，模型之间应当有共同点。不过，有些模型在这方面仍不太透明，特别是 skip-gram 和 ivLBL 这些新近的窗口方法。因此本小节将说明，它们和式（8）中我们提出的模型有何关联。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-33" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3.1 · PDF 第 4 页</a></p>

The starting point for the skip-gram or ivLBL methods is a model $Q_{ij}$ for the probability that word j appears in the context of word i. For concreteness, let us assume that $Q_{ij}$ is a softmax,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

skip-gram 或 ivLBL 从一个概率模型 $Q_{ij}$ 出发，描述词 $j$ 在词 $i$ 的上下文中出现的概率。具体地，假定 $Q_{ij}$ 是一个 softmax：

</div>

</div>

$$
Q_{ij}=\frac{\exp(w_i^\top\tilde w_j)}{\sum_{k=1}^V\exp(w_i^\top\tilde w_k)}.\qquad(10)
$$

<div class="cl-parallel-pair" id="glove-pair-34" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3.1 · PDF 第 4 页</a></p>

Most of the details of these models are irrelevant for our purposes, aside from the the fact that they attempt to maximize the log probability as a context window scans over the corpus. Training proceeds in an on-line, stochastic fashion, but the implied global objective function can be written as,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这些模型的多数细节与我们的问题无关，关键在于它们试图在上下文窗口扫描语料时最大化对数概率。训练以在线随机方式进行，但隐含的全局目标函数可写为：

</div>

</div>

$$
J=-\sum_{i\in\mathrm{corpus},\;j\in\mathrm{context}(i)}\log Q_{ij}.\qquad(11)
$$

<div class="cl-parallel-pair" id="glove-pair-35" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=4">英文原文 · 3.1 · PDF 第 4–5 页</a></p>

Evaluating the normalization factor of the softmax for each term in this sum is costly. To allow for efficient training, the skip-gram and ivLBL models introduce approximations to $Q_{ij}$. However, the sum in Eqn. (11) can be evaluated much more efficiently if we first group together those terms that have the same values for i and j,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

对求和中的每一项计算 softmax 的归一化因子，代价高昂。为提高训练效率，skip-gram 和 ivLBL 引入了 $Q_{ij}$ 的近似。不过，如果先把 $i$ 和 $j$ 取值相同的项合并，式（11）的和就能更高效地计算：

</div>

</div>

$$
J=-\sum_{i=1}^V\sum_{j=1}^V X_{ij}\log Q_{ij}.\qquad(12)
$$

<div class="cl-parallel-pair" id="glove-pair-36" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.1 · PDF 第 5 页</a></p>

where we have used the fact that the number of like terms is given by the co-occurrence matrix $X$. Recalling our notation for $X_i=\sum_k X_{ik}$ and $P_{ij}=X_{ij}/X_i$, we can rewrite $J$ as,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这里利用了一个事实：相同项的数量由共现矩阵 $X$ 给出。回想前面约定的 $X_i=\sum_k X_{ik}$ 和 $P_{ij}=X_{ij}/X_i$，我们可以改写 $J$：

</div>

</div>

$$
J=-\sum_{i=1}^V X_i\sum_{j=1}^V P_{ij}\log Q_{ij}=\sum_{i=1}^V X_i H(P_i,Q_i).\qquad(13)
$$

<div class="cl-parallel-pair" id="glove-pair-37" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.1 · PDF 第 5 页</a></p>

where $H(P_i,Q_i)$ is the cross entropy of the distributions $P_i$ and $Q_i$, which we define in analogy to $X_i$. As a weighted sum of cross-entropy error, this objective bears some formal resemblance to the weighted least squares objective of Eqn. (8). In fact, it is possible to optimize Eqn. (13) directly as opposed to the on-line training methods used in the skip-gram and ivLBL models. One could interpret this objective as a “global skip-gram” model, and it might be interesting to investigate further.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

其中 $H(P_i,Q_i)$ 是分布 $P_i$ 和 $Q_i$ 的交叉熵，这两者的记号仿照 $X_i$ 约定。作为交叉熵误差的加权和，这个目标与式（8）的加权最小二乘目标在形式上有些相似。实际上，可以直接优化式（13），不必采用 skip-gram 和 ivLBL 的在线训练方法。可以把这个目标理解为“全局 skip-gram”模型，它或许值得进一步研究。

</div>

</div>

> **手算笔记**　假设在窗口里“冰”（$i$）与“冷”（$j$）相遇了 12 次。按式（11）展开，会写 12 次 $-\log Q_{i,j}$；式（12）把它们合成一项，系数是 12。在固定参数下这两种写法相等，不代表边读边更新参数和整批训练会经过相同的中间步骤。

<div class="cl-parallel-pair" id="glove-pair-38" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.1 · PDF 第 5 页</a></p>

On the other hand, Eqn. (13) exhibits a number of undesirable properties that ought to be addressed before adopting it as a model for learning word vectors.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

另一方面，式（13）有些性质不够理想，把它用作学习词向量的模型前需要处理。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-39" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.1 · PDF 第 5 页</a></p>

To begin, cross entropy error is just one among many possible distance measures between probability distributions, and it has the unfortunate property that distributions with long tails are often modeled poorly with too much weight given to the unlikely events. Furthermore, for the measure to be bounded it requires that the model distribution Q be properly normalized. This presents a computational bottleneck owing to the sum over the whole vocabulary in Eqn. (10), and it would be desirable to consider a different distance measure that did not require this property of Q. A natural choice would be a least squares objective in which normalization factors in Q and P are discarded,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

首先，交叉熵误差只是概率分布之间许多种可能的距离度量之一。它有个缺点：对长尾分布的建模往往不好，对低概率事件赋予过多权重。此外，要让这一度量有界，还要求模型分布 $Q$ 正确归一化。由于式（10）要对整个词表求和，这就带来了计算瓶颈。值得考虑另一种对 $Q$ 没有这一要求的距离度量。一个自然选择是采用最小二乘目标，去掉 $Q$ 和 $P$ 中的归一化因子：

</div>

</div>

$$
\hat J=\sum_{i,j}X_i\big(\hat P_{ij}-\hat Q_{ij}\big)^2.\qquad(14)
$$

<div class="cl-parallel-pair" id="glove-pair-40" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.1 · PDF 第 5 页</a></p>

where $\hat P_{ij}=X_{ij}$ and $\hat Q_{ij}=\exp(w_i^\top\tilde w_j)$ are the unnormalized distributions. At this stage another problem emerges, namely that $X_{ij}$ often takes very large values, which can complicate the optimization. An effective remedy is to minimize the squared error of the logarithms of $\hat P$ and $\hat Q$ instead,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

其中 $\hat P_{ij}=X_{ij}$、$\hat Q_{ij}=\exp(w_i^\top\tilde w_j)$ 为未归一化分布。这时又有一个问题：$X_{ij}$ 常常取很大的值，会增加优化的难度。有效的补救办法是改为最小化 $\hat P$ 和 $\hat Q$ 的对数之间的平方误差：

</div>

</div>

$$
\hat J=\sum_{i,j}X_i\big(\log\hat P_{ij}-\log\hat Q_{ij}\big)^2=\sum_{i,j}X_i\big(w_i^\top\tilde w_j-\log X_{ij}\big)^2.\qquad(15)
$$

<div class="cl-parallel-pair" id="glove-pair-41" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.1 · PDF 第 5 页</a></p>

Finally, we observe that while the weighting factor $X_i$ is preordained by the on-line training method inherent to the skip-gram and ivLBL models, it is by no means guaranteed to be optimal. In fact, Mikolov et al. (2013a) observe that performance can be increased by filtering the data so as to reduce the effective value of the weighting factor for frequent words. With this in mind, we introduce a more general weighting function, which we are free to take to depend on the context word as well. The result is,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

最后我们注意到，虽然权重因子 $X_i$ 由 skip-gram 和 ivLBL 固有的在线训练方法预先决定，却没有任何保证说它是最优的。实际上，Mikolov 等（2013a）观察到，通过过滤数据降低高频词的实际权重可以改善表现。由此我们引入更一般的权重函数，可以让它也取决于上下文词。结果为：

</div>

</div>

$$
\hat J=\sum_{i,j}f(X_{ij})\big(w_i^\top\tilde w_j-\log X_{ij}\big)^2.\qquad(16)
$$

<div class="cl-parallel-pair" id="glove-pair-42" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.1 · PDF 第 5 页</a></p>

which is equivalent¹ to the cost function of Eqn. (8), which we derived previously.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

它和我们先前推导的式（8）代价函数等价。¹

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-43" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.1 · PDF 第 5 页</a></p>

**1** We could also include bias terms in Eqn. (16).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 1** 我们也可以在式（16）中加入偏置项。

</div>

</div>

> **对读笔记**　式（11）到（13）只是把同一笔账改写。到了式（14），作者换了误差的定义；式（15）又换到对数尺度；式（16）再改变权重。因此 GloVe 与 skip-gram 共享的是共现信息，不能说两者的训练目标完全相同。

### 3.2　模型复杂度 · Complexity of the model

<div class="cl-parallel-pair" id="glove-pair-44" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.2 · PDF 第 5 页</a></p>

As can be seen from Eqn. (8) and the explicit form of the weighting function f (X), the computational complexity of the model depends on the number of nonzero elements in the matrix X. As this number is always less than the total number of entries of the matrix, the model scales no worse than $O(|V|^2)$. At first glance this might seem like a substantial improvement over the shallow window-based approaches, which scale with the corpus size, $|C|$. However, typical vocabularies have hundreds of thousands of words, so that $|V|^2$ can be in the hundreds of billions, which is actually much larger than most corpora. For this reason it is important to determine whether a tighter bound can be placed on the number of nonzero elements of X.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

由式（8）和权重函数 $f(X)$ 的具体形式可见，模型的计算复杂度取决于矩阵 $X$ 的非零元素个数。由于这个数总是小于矩阵元素总数，模型的增长阶不超过 $O(|V|^2)$。乍看这比随语料规模 $|C|$ 增长的浅层窗口方法改进很大。但常见词表有数十万个词，$|V|^2$ 可达数千亿，实际上远大于绝大多数语料。因此，重要的是判断能否给 $X$ 中非零元素的个数找到更紧的界。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-45" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=5">英文原文 · 3.2 · PDF 第 5 页</a></p>

In order to make any concrete statements about the number of nonzero elements in X, it is necessary to make some assumptions about the distribution of word co-occurrences. In particular, we will assume that the number of co-occurrences of word i with word j, $X_{ij}$, can be modeled as a power-law function of the frequency rank of that word pair, $r_{ij}$:

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

要对 $X$ 的非零元素个数作具体论断，必须对词共现分布作一些假设。具体而言，我们假设词 $i$ 和词 $j$ 的共现次数 $X_{ij}$，可以建模为该词对频率排名 $r_{ij}$ 的幂律函数：

</div>

</div>

$$
X_{ij}=\frac{k}{(r_{ij})^\alpha}.\qquad(17)
$$

<div class="cl-parallel-pair" id="glove-pair-46" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 3.2 · PDF 第 6 页</a></p>

The total number of words in the corpus is proportional to the sum over all elements of the co-occurrence matrix X,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

语料中的词总数与共现矩阵 $X$ 全部元素之和成正比：

</div>

</div>

$$
|C|\sim\sum_{ij}X_{ij}=\sum_{r=1}^{|X|}\frac{k}{r^\alpha}=kH_{|X|,\alpha}.\qquad(18)
$$

<div class="cl-parallel-pair" id="glove-pair-47" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 3.2 · PDF 第 6 页</a></p>

where we have rewritten the last sum in terms of the generalized harmonic number $H_{n,m}$. The upper limit of the sum, |X|, is the maximum frequency rank, which coincides with the number of nonzero elements in the matrix X. This number is also equal to the maximum value of r in Eqn. (17) such that $X_{ij}$ ≥ 1, i.e., |X| = $k^{1/\alpha}$. Therefore we can write Eqn. (18) as,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这里我们用广义调和数 $H_{n,m}$ 改写了最后一个求和。求和上限 $|X|$ 是最大的频率排名，也就是矩阵 $X$ 的非零元素数。它还等于式（17）里使 $X_{ij}\ge1$ 成立的最大 $r$ 值，即 $|X|=k^{1/\alpha}$。因此式（18）可以写成：

</div>

</div>

$$
|C|\sim |X|^\alpha H_{|X|,\alpha}.\qquad(19)
$$

<div class="cl-parallel-pair" id="glove-pair-48" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 3.2 · PDF 第 6 页</a></p>

We are interested in how |X| is related to |C| when both numbers are large; therefore we are free to expand the right hand side of the equation for large |X|. For this purpose we use the expansion of generalized harmonic numbers (Apostol, 1976),

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们关心的是两者都很大时 $|X|$ 与 $|C|$ 的关系，因此可以在 $|X|$ 很大时将右侧展开。这里用到广义调和数的展开式（Apostol，1976）：

</div>

</div>

$$
H_{x,s}=\frac{x^{1-s}}{1-s}+\zeta(s)+O(x^{-s}),\quad s>0,\ s\ne1.\qquad(20)
$$

<div class="cl-parallel-pair" id="glove-pair-49" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 3.2 · PDF 第 6 页</a></p>

giving,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

得到：

</div>

</div>

$$
|C|\sim\frac{|X|}{1-\alpha}+\zeta(\alpha)|X|^\alpha+O(1).\qquad(21)
$$

<div class="cl-parallel-pair" id="glove-pair-50" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 3.2 · PDF 第 6 页</a></p>

where ζ(s) is the Riemann zeta function. In the limit that X is large, only one of the two terms on the right hand side of Eqn. (21) will be relevant, and which term that is depends on whether α > 1,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

其中 $\zeta(s)$ 是黎曼 ζ 函数。当 $X$ 足够大时，式（21）右侧的两项只有一项起主要作用，具体是哪一项，取决于 $\alpha$ 是否大于 1：

</div>

</div>

$$
|X|=\begin{cases}O(|C|)&\alpha<1,\\O(|C|^{1/\alpha})&\alpha>1.\end{cases}\qquad(22)
$$

<div class="cl-parallel-pair" id="glove-pair-51" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 3.2 · PDF 第 6 页</a></p>

For the corpora studied in this article, we observe that $X_{ij}$ is well-modeled by Eqn. (17) with α = 1.25. In this case we have that |X| = $O(|C|^{0.8})$. Therefore we conclude that the complexity of the model is much better than the worst case $O(V^2)$, and in fact it does somewhat better than the on-line window-based methods which scale like $O(|C|)$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

对本文研究的语料，我们观察到 $\alpha=1.25$ 时式（17）能很好地刻画 $X_{ij}$。此时 $|X|=O(|C|^{0.8})$。因此我们得出结论，模型的复杂度远好于最坏情况下的 $O(V^2)$，事实上也比按 $O(|C|)$ 增长的在线窗口方法略好。

</div>

</div>

> **别把两个 α 混在一起**　式（9）的 0.75 控制训练时怎样给共现项加权。式（17）的 1.25 则描述作者观察到的词对排名分布。假设这种分布不变，语料翻倍，非零格子数量按估计约变为原来的 $2^{0.8}\approx1.74$ 倍。这不是说整套流程只花 1.74 倍时间：构建矩阵仍然需要读入语料，见 §4.6。

## 4　实验 · Experiments

### 4.1　评估方法 · Evaluation methods

<div class="cl-parallel-pair" id="glove-pair-52" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 4.1 · PDF 第 6 页</a></p>

We conduct experiments on the word analogy task of Mikolov et al. (2013a), a variety of word similarity tasks, as described in (Luong et al., 2013), and on the CoNLL-2003 shared benchmark dataset for NER (Tjong Kim Sang and De Meulder, 2003).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们在 Mikolov 等（2013a）的词类比任务、Luong 等（2013）介绍的多项词相似度任务，以及 CoNLL-2003 命名实体识别共享基准数据集（Tjong Kim Sang 和 De Meulder，2003）上开展实验。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-53" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 4.1 · PDF 第 6 页</a></p>

Word analogies. The word analogy task consists of questions like, “a is to b as c is to ?” The dataset contains 19,544 such questions, divided into a semantic subset and a syntactic subset. The semantic questions are typically analogies about people or places, like “Athens is to Greece as Berlin is to ?”. The syntactic questions are typically analogies about verb tenses or forms of adjectives, for example “dance is to dancing as fly is to ?”. To correctly answer the question, the model should uniquely identify the missing term, with only an exact correspondence counted as a correct match. We answer the question “a is to b as c is to ?” by finding the word d whose representation $w_d$ is closest to $w_b-w_a+w_c$ according to the cosine similarity.⁴

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**词类比。** 这项任务的问题形如“a 之于 b，正如 c 之于什么？”数据集有 19,544 题，分为语义和句法两个子集。语义问题通常是有关人物或地点的类比，如“雅典之于希腊，正如柏林之于什么？”句法问题通常涉及动词时态或形容词形式，如“dance 之于 dancing，正如 fly 之于什么？”模型必须唯一确定缺失的词，完全吻合才算答对。我们根据余弦相似度找出表示 $w_d$ 与 $w_b-w_a+w_c$ 最接近的词 $d$，借此回答这类问题。⁴

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-54" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 4.1 · PDF 第 6–7 页</a></p>

**4** Levy et al. (2014) introduce a multiplicative analogy evaluation, 3COSMUL, and report an accuracy of 68.24% on the analogy task. This number is evaluated on a subset of the dataset so it is not included in Table 2. 3COSMUL performed worse than cosine similarity in almost all of our experiments.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 4** Levy 等（2014）提出乘法类比评价法 3COSMUL，在这项类比任务上报告的准确率为 68.24%。这个数是在数据子集上评估的，所以未列入表 2。在我们几乎所有的实验中，3COSMUL 都不如余弦相似度。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-55" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">英文原文 · 4.1 · PDF 第 7 页</a></p>

Word similarity. While the analogy task is our primary focus since it tests for interesting vector space substructures, we also evaluate our model on a variety of word similarity tasks in Table 3. These include WordSim-353 (Finkelstein et al., 2001), MC (Miller and Charles, 1991), RG (Rubenstein and Goodenough, 1965), SCWS (Huang et al., 2012), and RW (Luong et al., 2013).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**词相似度。** 由于类比任务检验向量空间中有意思的内部结构，它是我们关注的重点；但我们也在表 3 列出的多项词相似度任务上评估模型，包括 WordSim-353（Finkelstein 等，2001）、MC（Miller 和 Charles，1991）、RG（Rubenstein 和 Goodenough，1965）、SCWS（Huang 等，2012）以及 RW（Luong 等，2013）。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-56" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">英文原文 · 4.1 · PDF 第 7 页</a></p>

Named entity recognition. The CoNLL-2003 English benchmark dataset for NER is a collection of documents from Reuters newswire articles, annotated with four entity types: person, location, organization, and miscellaneous. We train models on CoNLL-03 training data on test on three datasets: 1) ConLL-03 testing data, 2) ACE Phase 2 (2001-02) and ACE-2003 data, and 3) MUC7 Formal Run test set. We adopt the BIO2 annotation standard, as well as all the preprocessing steps described in (Wang and Manning, 2013). We use a comprehensive set of discrete features that comes with the standard distribution of the Stanford NER model (Finkel et al., 2005). A total of 437,905 discrete features were generated for the CoNLL-2003 training dataset. In addition, 50-dimensional vectors for each word of a five-word context are added and used as continuous features. With these features as input, we trained a conditional random field (CRF) with exactly the same setup as the CRFjoin model of (Wang and Manning, 2013).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**命名实体识别。** CoNLL-2003 英文命名实体识别基准数据集由路透社新闻稿组成，标注了人名、地名、机构名和其他四类实体。我们在 CoNLL-03 训练数据上训练，在三组数据上测试：① CoNLL-03 测试数据；② ACE 第二阶段（2001–02 年）及 ACE-2003 数据；③ MUC7 正式评测测试集。我们采用 BIO2 标注标准，并沿用 Wang 和 Manning（2013）所述的全部预处理步骤。我们使用斯坦福 NER 模型标准发行版自带的完整离散特征集（Finkel 等，2005），在 CoNLL-2003 训练集上共生成 437,905 个离散特征。还加入五词上下文中每个词的 50 维向量作为连续特征。我们用这些特征作为输入，训练条件随机场（CRF），设置与 Wang 和 Manning（2013）的 CRFjoin 模型完全相同。

</div>

</div>

### 4.2　语料与训练细节 · Corpora and training details

<div class="cl-parallel-pair" id="glove-pair-57" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">英文原文 · 4.2 · PDF 第 7 页</a></p>

We trained our model on five corpora of varying sizes: a 2010 Wikipedia dump with 1 billion tokens; a 2014 Wikipedia dump with 1.6 billion tokens; Gigaword 5 which has 4.3 billion tokens; the combination Gigaword5 + Wikipedia2014, which has 6 billion tokens; and on 42 billion tokens of web data, from Common Crawl⁵. We tokenize and lowercase each corpus with the Stanford tokenizer, build a vocabulary of the 400,000 most frequent words⁶, and then construct a matrix of co-occurrence counts X. In constructing X, we must choose how large the context window should be and whether to distinguish left context from right context. We explore the effect of these choices below. In all cases we use a decreasing weighting function, so that word pairs that are d words apart contribute 1/d to the total count. This is one way to account for the fact that very distant word pairs are expected to contain less relevant information about the words’ relationship to one another.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们在五种规模的语料上训练模型：2010 年维基百科快照（10 亿词元），2014 年维基百科快照（16 亿），Gigaword 5（43 亿），Gigaword 5 和 2014 年维基百科合并的语料（60 亿），以及 Common Crawl 的网页数据（420 亿）⁵。我们使用斯坦福分词器切分语料并转为小写，选最高频的 40 万词建立词表⁶，然后构造共现计数矩阵 $X$。构造时必须决定上下文窗口多大，以及是否区分左、右上下文。下文会考察这些选择的影响。所有情况下都采用递减权重函数，间距为 $d$ 个词的词对向总计数贡献 $1/d$。这是一种体现以下事实的做法：相隔很远的词对预计只包含较少反映彼此关系的有用信息。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-58" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">英文原文 · 4.2 · PDF 第 7 页</a></p>

**5** To demonstrate the scalability of the model, we also trained it on a much larger sixth corpus, containing 840 billion tokens of web data, but in this case we did not lowercase the vocabulary, so the results are not directly comparable.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 5** 为展示模型可扩展性，我们还在规模更大的第六种语料上训练，包含 8400 亿词元的网页数据。不过，这次没有把词表转为小写，因此结果不可直接比较。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-59" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">英文原文 · 4.2 · PDF 第 7 页</a></p>

**6** For the model trained on Common Crawl data, we use a larger vocabulary of about 2 million words.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 6** 用 Common Crawl 数据训练的模型使用了更大的词表，约 200 万词。

</div>

</div>

另一个容易混淆的权重在[§4.2，第 7 页](https://aclanthology.org/D14-1162.pdf#page=7)。作者构建矩阵时，距离为 $d$ 的词对向计数贡献 $1/d$；刚才的 $f$ 则在矩阵建成后决定各项对损失有多大影响。一个作用于每次相遇，一个作用于累计总量。

<div class="cl-parallel-pair" id="glove-pair-60" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">英文原文 · 4.2 · PDF 第 7 页</a></p>

For all our experiments, we set $x_{max}$ = 100, α = 3/4, and train the model using AdaGrad (Duchi et al., 2011), stochastically sampling non-zero elements from X, with initial learning rate of 0.05. We run 50 iterations for vectors smaller than 300 dimensions, and 100 iterations otherwise (see Section 4.6 for more details about the convergence rate). Unless otherwise noted, we use a context of ten words to the left and ten words to the right.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

全部实验都设 $x_{\max}=100$、$\alpha=3/4$，使用 AdaGrad（Duchi 等，2011）训练，从 $X$ 随机抽取非零元素，初始学习率 0.05。向量不足 300 维时迭代 50 次，否则迭代 100 次（收敛速度详见第 4.6 节）。除非另有说明，我们取左边十个词和右边十个词为上下文。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-61" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">英文原文 · 4.2 · PDF 第 7–8 页</a></p>

The model generates two sets of word vectors, $W$ and $\tilde W$. When X is symmetric, $W$ and $\tilde W$ are equivalent and differ only as a result of their random initializations; the two sets of vectors should perform equivalently. On the other hand, there is evidence that for certain types of neural networks, training multiple instances of the network and then combining the results can help reduce overfitting and noise and generally improve results (Ciresan et al., 2012). With this in mind, we choose to use the sum $W+\tilde W$ as our word vectors. Doing so typically gives a small boost in performance, with the biggest increase in the semantic analogy task.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

模型产生两套词向量 $W$ 和 $\tilde W$。当 $X$ 对称时，两者等价，差别只来自随机初始化，表现应当相当。另一方面，证据表明，对某些类型的神经网络，训练多个网络实例再组合结果有助于减少过拟合和噪声，并普遍改善结果（Ciresan 等，2012）。考虑到这一点，我们选择用两者的和 $W+\tilde W$ 作为词向量。这通常能小幅提升表现，其中语义类比任务的提升最大。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-62" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.2 · PDF 第 8 页</a></p>

We compare with the published results of a variety of state-of-the-art models, as well as with our own results produced using the word2vec tool and with several baselines using SVDs. With word2vec, we train the skip-gram (SG†) and continuous bag-of-words (CBOW†) models on the 6 billion token corpus (Wikipedia 2014 + Gigaword 5) with a vocabulary of the top 400,000 most frequent words and a context window size of 10. We used 10 negative samples, which we show in Section 4.6 to be a good choice for this corpus.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们把结果与多种当时领先模型的公开结果、自己用 word2vec 工具得到的结果，以及几种奇异值分解（SVD）基线进行比较。用 word2vec 在 60 亿词元的语料（2014 年维基百科 + Gigaword 5）上训练 skip-gram（SG†）和连续词袋（CBOW†），词表取最高频的 40 万词，窗口大小为 10。我们采用 10 个负样本，在第 4.6 节会说明这对该语料是合适的选择。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-63" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.2 · PDF 第 8 页</a></p>

For the SVD baselines, we generate a truncated matrix $X_{\mathrm{trunc}}$ which retains the information of how frequently each word occurs with only the top 10,000 most frequent words. This step is typical of many matrix-factorization-based methods as the extra columns can contribute a disproportionate number of zero entries and the methods are otherwise computationally expensive.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

对于 SVD 基线，我们生成截断矩阵 $X_{\mathrm{trunc}}$，只保留每个词与最高频的一万个词共现的频率信息。这一步在许多矩阵分解方法中很常见，因为保留更多列会引入大量零元素，否则方法的计算代价就很高。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-64" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.2 · PDF 第 8 页</a></p>

The singular vectors of this matrix constitute the baseline “SVD”. We also evaluate two related baselines: “SVD-S” in which we take the SVD of $\sqrt{X_{\mathrm{trunc}}}$, and “SVD-L” in which we take the SVD of $\log(1+X_{\mathrm{trunc}})$. Both methods help compress the otherwise large range of values in X.⁷

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这个矩阵的奇异向量构成“SVD”基线。还评估了两个相关基线：“SVD-S”对 $\sqrt{X_{\mathrm{trunc}}}$ 进行 SVD，“SVD-L”对 $\log(1+X_{\mathrm{trunc}})$ 进行 SVD。两种方法都有助于压缩 $X$ 原本很大的数值范围。⁷

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-65" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.2 · PDF 第 8 页</a></p>

**7** We also investigated several other weighting schemes for transforming X; what we report here performed best. Many weighting schemes like PPMI destroy the sparsity of X and therefore cannot feasibly be used with large vocabularies. With smaller vocabularies, these information-theoretic transformations do indeed work well on word similarity measures, but they perform very poorly on the word analogy task.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 7** 我们还研究了另外几种变换 $X$ 的权重方案，这里报告的是表现最好的。许多权重方案（如 PPMI）会破坏 $X$ 的稀疏性，因此在大型词表上不可行。使用较小词表时，这些信息论变换在词相似度度量上的确很有效，但在词类比任务上表现很差。

</div>

</div>

### 4.3　结果 · Results

词类比测一种关系能否迁移，词相似度测向量排序与人的判断有多一致，命名实体识别则把向量作为特征放进真实任务。不要把三张表的数直接横向相减。

<div class="cl-parallel-pair" id="glove-pair-66" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.3 · PDF 第 8 页</a></p>

We present results on the word analogy task in Table 2. The GloVe model performs significantly better than the other baselines, often with smaller vector sizes and smaller corpora. Our results using the word2vec tool are somewhat better than most of the previously published results. This is due to a number of factors, including our choice to use negative sampling (which typically works better than the hierarchical softmax), the number of negative samples, and the choice of the corpus.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

词类比任务的结果见表 2。GloVe 比其他基线模型好得多，所用向量维度和语料规模还经常更小。我们使用 word2vec 工具得到的成绩也比此前发表的大多数结果略好。这归因于多种因素，包括选择负采样（它通常比层次 softmax 表现更好）、负样本数和所用语料。

</div>

</div>

<figure class="paper-original" id="table-2">
<div class="source-label"><strong>论文原件 · 表 2</strong><a href="https://aclanthology.org/D14-1162.pdf#page=6">PDF 第 6 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原表 2，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/table-2.webp" width="737" height="1268" alt="词类比准确率，300 维 6B 语料条件下 GloVe 为 71.7%，SG† 为 69.1%。">
</div>
<figcaption>原表 2及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文图表题注 · PDF 第 6 页</a></p>

Table 2: Results on the word analogy task, given as percent accuracy. Underlined scores are best within groups of similarly-sized models; bold scores are best overall. HPCA vectors are publicly available [2]; (i)vLBL results are from (Mnih et al., 2013); skip-gram (SG) and CBOW results are from (Mikolov et al., 2013a,b); we trained SG† and CBOW† using the word2vec tool [3]. See text for details and a description of the SVD models.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

表 2：词类比任务结果，以百分比正确率表示。下划线代表同等规模组内最佳，粗体是总体最佳。HPCA 向量已公开（注 2）；(i)vLBL 结果来自 Mnih 等（2013）；Skip-gram（SG）和 CBOW 结果来自 Mikolov 等（2013a、b）；带 † 的 SG 与 CBOW 由作者用 word2vec 工具训练（注 3）。细节和 SVD 模型说明见正文。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-67" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 4.3 · PDF 第 6 页</a></p>

**2** http://lebret.ch/words/

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 2** HPCA 向量的原始发布地址：http://lebret.ch/words/ 。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-68" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=6">英文原文 · 4.3 · PDF 第 6 页</a></p>

**3** http://code.google.com/p/word2vec/

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 3** word2vec 工具的原始发布地址：http://code.google.com/p/word2vec/ 。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先控制维度与语料规模。在 300 维、60 亿词元的组内，总正确率分别是 GloVe 71.7%、SG† 69.1%、CBOW† 65.7%。若直接用最末行的 75.0% 比前面的 69.1%，还换了语料与规模；差距就不能只归因于模型。

</div>

<div class="cl-parallel-pair" id="glove-pair-69" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.3 · PDF 第 8 页</a></p>

We demonstrate that the model can easily be trained on a large 42 billion token corpus, with a substantial corresponding performance boost. We note that increasing the corpus size does not guarantee improved results for other models, as can be seen by the decreased performance of the SVD-L model on this larger corpus. The fact that this basic SVD model does not scale well to large corpora lends further evidence to the necessity of the type of weighting scheme proposed in our model.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们展示了模型很容易在 420 亿词元的大规模语料上训练，并且随之大幅提升表现。值得注意的是，扩大语料对其他模型未必保证改善，例如 SVD-L 在这个更大的语料上反而表现下降。这种基础 SVD 模型难以扩展到大规模语料，为我们所提这类权重方案的必要性提供了进一步证据。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-70" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.3 · PDF 第 8 页</a></p>

Table 3 shows results on five different word similarity datasets. A similarity score is obtained from the word vectors by first normalizing each feature across the vocabulary and then calculating the cosine similarity. We compute Spearman’s rank correlation coefficient between this score and the human judgments. CBOW∗ denotes the vectors available on the word2vec website that are trained with word and phrase vectors on 100B words of news data. GloVe outperforms it while using a corpus less than half the size.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

表 3 给出在五个词相似度数据集上的结果。我们先在整个词表上将每个特征归一化，再计算词向量的余弦相似度，得到相似度分数。随后计算这一分数与人工判断之间的斯皮尔曼秩相关系数。CBOW∗ 表示 word2vec 网站提供的向量，它在 1000 亿词的新闻数据上同时训练了词和短语向量。GloVe 使用不到一半大小的语料，表现却超过了它。

</div>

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

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文图表题注 · PDF 第 8 页</a></p>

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

<div class="cl-parallel-pair" id="glove-pair-71" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.3 · PDF 第 8 页</a></p>

Table 4 shows results on the NER task with the CRF-based model. The L-BFGS training terminates when no improvement has been achieved on the dev set for 25 iterations. Otherwise all configurations are identical to those used by Wang and Manning (2013). The model labeled Discrete is the baseline using a comprehensive set of discrete features that comes with the standard distribution of the Stanford NER model, but with no word vector features. In addition to the HPCA and SVD models discussed previously, we also compare to the models of Huang et al. (2012) (HSMN) and Collobert and Weston (2008) (CW). We trained the CBOW model using the word2vec tool⁸.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

表 4 给出基于 CRF 的命名实体识别结果。开发集连续 25 次迭代没有改善时，L-BFGS 训练终止。其余配置与 Wang 和 Manning（2013）相同。“Discrete”是基线，使用斯坦福 NER 模型标准发行版附带的完整离散特征集，但不用词向量特征。除了前面讨论的 HPCA 和 SVD 模型，我们还与 Huang 等（2012）的 HSMN 和 Collobert 与 Weston（2008）的 CW 比较。我们用 word2vec 工具训练了 CBOW 模型。⁸

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-72" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.3 · PDF 第 8 页</a></p>

**8** We use the same parameters as above, except in this case we found 5 negative samples to work slightly better than 10.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 8** 参数与上文相同，唯一例外是本任务中我们发现用 5 个负样本比用 10 个略好。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-73" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=8">英文原文 · 4.3 · PDF 第 8–9 页</a></p>

The GloVe model outperforms all other methods on all evaluation metrics, except for the CoNLL test set, on which the HPCA method does slightly better. We conclude that the GloVe vectors are useful in downstream NLP tasks, as was first shown for neural vectors in (Turian et al., 2010).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

除了 CoNLL 测试集上 HPCA 略胜一筹，GloVe 在各评价指标上都超过了所有其他方法。因此我们认为，GloVe 向量对下游自然语言处理任务有用；对神经网络词向量，Turian 等（2010）最早展示了这一点。

</div>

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

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">英文图表题注 · PDF 第 9 页</a></p>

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

### 4.4　向量长度与上下文大小 · Model Analysis: Vector Length and Context Size

<div class="cl-parallel-pair" id="glove-pair-74" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">英文原文 · 4.4 · PDF 第 9 页</a></p>

In Fig. 2, we show the results of experiments that vary vector length and context window. A context window that extends to the left and right of a target word will be called symmetric, and one which extends only to the left will be called asymmetric. In (a), we observe diminishing returns for vectors larger than about 200 dimensions. In (b) and (c), we examine the effect of varying the window size for symmetric and asymmetric context windows. Performance is better on the syntactic subtask for small and asymmetric context windows, which aligns with the intuition that syntactic information is mostly drawn from the immediate context and can depend strongly on word order. Semantic information, on the other hand, is more frequently non-local, and more of it is captured with larger window sizes.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 2 给出改变向量长度和上下文窗口的实验结果。向目标词左右两侧延伸的窗口称为对称窗口，只向左延伸的称为非对称窗口。图（a）中，超过约 200 维后，继续增加维度的收益逐渐减小。图（b）、（c）考察对称和非对称窗口大小改变的影响。较小的非对称窗口在句法子任务上表现更好，符合直觉：句法信息主要来自紧邻上下文，而且可能强烈依赖语序。语义信息则更经常不在局部，更大的窗口能捕捉更多这类信息。

</div>

</div>

<figure class="paper-original wide-source" id="figure-2">
<div class="source-label"><strong>论文原件 · 图 2</strong><a href="https://aclanthology.org/D14-1162.pdf#page=7">PDF 第 7 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="原图 2，宽图可水平滑动">
<img src="../../../assets/images/classics/glove/figure-2.webp" width="1495" height="558" alt="词向量维度与上下文窗口对类比正确率的影响，区分语义、句法和总成绩三条曲线。">
</div>
<figcaption>原图 2及英文原注 · Pennington、Socher 与 Manning，2014 · CC BY-NC-SA 3.0</figcaption>
</figure>

<div class="cl-parallel-pair" id="excerpt-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=7">英文图表题注 · PDF 第 7 页</a></p>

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

### 4.5　语料规模 · Model Analysis: Corpus Size

<div class="cl-parallel-pair" id="glove-pair-75" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">英文原文 · 4.5 · PDF 第 9 页</a></p>

In Fig. 3, we show performance on the word analogy task for 300-dimensional vectors trained on different corpora. On the syntactic subtask, there is a monotonic increase in performance as the corpus size increases. This is to be expected since larger corpora typically produce better statistics. Interestingly, the same trend is not true for the semantic subtask, where the models trained on the smaller Wikipedia corpora do better than those trained on the larger Gigaword corpus. This is likely due to the large number of city- and country-based analogies in the analogy dataset and the fact that Wikipedia has fairly comprehensive articles for most such locations. Moreover, Wikipedia’s entries are updated to assimilate new knowledge, whereas Gigaword is a fixed news repository with outdated and possibly incorrect information.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 3 显示在不同语料上训练的 300 维向量在词类比任务上的表现。在句法子任务上，语料越大，表现单调上升。这符合预期，因为更大的语料通常能提供更好的统计量。有意思的是，语义子任务不呈现同样趋势：在较小的维基百科语料上训练的模型，胜过在更大的 Gigaword 上训练的模型。可能是因为类比数据集中有大量涉及城市和国家的类比，而维基百科对大多数这类地点都有相当全面的条目。另外，维基百科的条目会更新以吸收新知识，而 Gigaword 是固定的新闻库，含有过时甚至可能不正确的信息。

</div>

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

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">英文图表题注 · PDF 第 9 页</a></p>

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

### 4.6　运行时间 · Model Analysis: Run-time

<div class="cl-parallel-pair" id="glove-pair-76" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">英文原文 · 4.6 · PDF 第 9 页</a></p>

The total run-time is split between populating X and training the model. The former depends on many factors, including window size, vocabulary size, and corpus size. Though we did not do so, this step could easily be parallelized across multiple machines (see, e.g., Lebret and Collobert (2014) for some benchmarks). Using a single thread of a dual 2.1GHz Intel Xeon E5-2658 machine, populating X with a 10 word symmetric context window, a 400,000 word vocabulary, and a 6 billion token corpus takes about 85 minutes. Given X, the time it takes to train the model depends on the vector size and the number of iterations. For 300-dimensional vectors with the above settings (and using all 32 cores of the above machine), a single iteration takes 14 minutes. See Fig. 4 for a plot of the learning curve.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

总运行时间分为填充 $X$ 和训练模型两部分。前者受窗口大小、词表大小和语料规模等多种因素影响。虽然我们没有这样做，但这一步很容易在多台机器上并行处理（部分基准测试可参见 Lebret 和 Collobert，2014）。在配有两颗 2.1 GHz Intel Xeon E5-2658 的机器上，用一个线程、大小为 10 的对称窗口、40 万词的词表和 60 亿词元的语料，填充 $X$ 约需 85 分钟。有了 $X$，训练时间取决于向量维度和迭代次数。在上述设置下训练 300 维向量，使用该机器的全部 32 个核心时，迭代一次需 14 分钟。学习曲线见图 4。

</div>

</div>

### 4.7　与 word2vec 比较 · Model Analysis: Comparison with word2vec

<div class="cl-parallel-pair" id="glove-pair-77" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">英文原文 · 4.7 · PDF 第 9 页</a></p>

A rigorous quantitative comparison of GloVe with word2vec is complicated by the existence of many parameters that have a strong effect on performance. We control for the main sources of variation that we identified in Sections 4.4 and 4.5 by setting the vector length, context window size, corpus, and vocabulary size to the configuration mentioned in the previous subsection.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

由于许多参数都会显著影响表现，严格定量比较 GloVe 和 word2vec 并不简单。为了控制第 4.4 和 4.5 节确定的主要变异来源，我们把向量长度、上下文窗口大小、语料和词表大小都设为上一小节所述配置。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-78" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=9">英文原文 · 4.7 · PDF 第 9–10 页</a></p>

The most important remaining variable to control for is training time. For GloVe, the relevant parameter is the number of training iterations. For word2vec, the obvious choice would be the number of training epochs. Unfortunately, the code is currently designed for only a single epoch: it specifies a learning schedule specific to a single pass through the data, making a modification for multiple passes a non-trivial task. Another choice is to vary the number of negative samples. Adding negative samples effectively increases the number of training words seen by the model, so in some ways it is analogous to extra epochs.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

剩下最重要的控制变量是训练时间。对 GloVe 来说，相关参数是训练迭代次数。对 word2vec，自然的选择是训练轮数。遗憾的是，当时的代码只为单轮训练设计：学习率调度专门针对遍历一遍数据，改成多遍并不容易。另一种选择是改变负样本的数量。增加负样本实际上增加了模型看到的训练词数，因而从某种意义上类似于增加轮数。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-79" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=10">英文原文 · 4.7 · PDF 第 10 页</a></p>

We set any unspecified parameters to their default values, assuming that they are close to optimal, though we acknowledge that this simplification should be relaxed in a more thorough analysis.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

所有未指定的参数都采用默认值，假定这些值接近最优。不过，我们承认更全面的分析应该放宽这一简化假设。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-80" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=10">英文原文 · 4.7 · PDF 第 10 页</a></p>

In Fig. 4, we plot the overall performance on the analogy task as a function of training time. The two x-axes at the bottom indicate the corresponding number of training iterations for GloVe and negative samples for word2vec. We note that word2vec’s performance actually decreases if the number of negative samples increases beyond about 10. Presumably this is because the negative sampling method does not approximate the target probability distribution well.⁹

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 4 以训练时间为横轴，绘制词类比任务上的总体表现。底部两条横轴分别表示对应的 GloVe 训练迭代次数和 word2vec 负样本数。我们注意到，负样本数超过约 10 后，word2vec 的表现反而下降。我们推测这是因为负采样方法没有很好地逼近目标概率分布。⁹

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-81" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=10">英文原文 · 4.7 · PDF 第 10 页</a></p>

**9** In contrast, noise-contrastive estimation is an approximation which improves with more negative samples. In Table 1 of (Mnih et al., 2013), accuracy on the analogy task is a non-decreasing function of the number of negative samples.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 9** 相比之下，噪声对比估计是一种随负样本数增多而改善的近似方法。Mnih 等（2013）的表 1 中，类比任务准确率是负样本数的非减函数。

</div>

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

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=10">英文图表题注 · PDF 第 10 页</a></p>

Figure 4: Overall accuracy on the word analogy task as a function of training time, which is governed by the number of iterations for GloVe and by the number of negative samples for CBOW (a) and skip-gram (b). In all cases, we train 300-dimensional vectors on the same 6B token corpus (Wikipedia 2014 + Gigaword 5) with the same 400,000 word vocabulary, and use a symmetric context window of size 10.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

图 4：词类比整体正确率随训练时间的变化。时间由 GloVe 的迭代次数、CBOW（a）和 Skip-gram（b）的负样本数控制。各实验都在相同的 60 亿词元语料（维基百科 2014 与 Gigaword 5）上训练 300 维向量，使用同样的 40 万词词表和宽度为 10 的对称窗口。

</div>

</div>

<div class="cl-parallel-pair" id="glove-pair-82" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=10">英文原文 · 4.7 · PDF 第 10 页</a></p>

For the same corpus, vocabulary, window size, and training time, GloVe consistently outperforms word2vec. It achieves better results faster, and also obtains the best results irrespective of speed.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

在语料、词表、窗口大小和训练时间相同的条件下，GloVe 始终优于 word2vec。它能更快取得更好的结果，即便不考虑速度，也能取得最佳结果。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

上轴单位是小时，下方两条轴分别是迭代数和负样本数。要在相同时间下比较，应从上轴选定一个时间，向下读两条曲线。论文还另列了建共现矩阵所需的时间，不能把训练曲线直接当成每种机器上从原始语料起跑的速度排名。

</div>

## 5　结论 · Conclusion

<div class="cl-parallel-pair" id="glove-pair-83" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=10">英文原文 · 5 · PDF 第 10 页</a></p>

Recently, considerable attention has been focused on the question of whether distributional word representations are best learned from count-based methods or from prediction-based methods. Currently, prediction-based models garner substantial support; for example, Baroni et al. (2014) argue that these models perform better across a range of tasks. In this work we argue that the two classes of methods are not dramatically different at a fundamental level since they both probe the underlying co-occurrence statistics of the corpus, but the efficiency with which the count-based methods capture global statistics can be advantageous. We construct a model that utilizes this main benefit of count data while simultaneously capturing the meaningful linear substructures prevalent in recent log-bilinear prediction-based methods like word2vec. The result, GloVe, is a new global log-bilinear regression model for the unsupervised learning of word representations that outperforms other models on word analogy, word similarity, and named entity recognition tasks.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

近来，一个备受关注的问题是：学习基于分布的词表示，究竟用计数方法还是预测方法更好？目前，预测模型得到了相当多的支持；例如，Baroni 等（2014）认为这些模型在一系列任务上表现更好。本文主张，两类方法在根本上差异不大，因为二者探究的都是语料背后的共现统计，不过，计数方法高效捕捉全局统计的能力可能是一个优势。我们构造的模型既利用了计数数据这一主要优点，又捕捉到了 word2vec 等近来基于预测的对数双线性方法中常见的、有意义的线性子结构。最终得到的 GloVe 是一种用于无监督学习词表示的新型全局对数双线性回归模型，在词类比、词相似度和命名实体识别任务上优于其他模型。

</div>

</div>

## 致谢　Acknowledgments

<div class="cl-parallel-pair" id="glove-pair-84" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/D14-1162.pdf#page=10">英文原文 · 致谢 · PDF 第 10 页</a></p>

We thank the anonymous reviewers for their valuable comments. Stanford University gratefully acknowledges the support of the Defense Threat Reduction Agency (DTRA) under Air Force Research Laboratory (AFRL) contract no. FA8650-10-C-7020 and the Defense Advanced Research Projects Agency (DARPA) Deep Exploration and Filtering of Text (DEFT) Program under AFRL contract no. FA8750-13-2-0040. Any opinions, findings, and conclusion or recommendations expressed in this material are those of the authors and do not necessarily reflect the view of the DTRA, AFRL, DEFT, or the US government.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

感谢匿名审稿人提出宝贵意见。斯坦福大学感谢美国国防威胁降低局（DTRA）通过空军研究实验室（AFRL）合同 FA8650-10-C-7020 提供支持，也感谢国防高级研究计划局（DARPA）“文本深度探索与过滤”（DEFT）项目通过 AFRL 合同 FA8750-13-2-0040 提供支持。本材料中表达的任何观点、发现、结论或建议均属作者，不一定反映 DTRA、AFRL、DEFT 或美国政府的看法。

</div>

</div>

<details markdown="block">
<summary>自测：若两个概率都微乎其微，为什么比值仍可能很大？</summary>

例如在课程自拟数据里，一边是百万分之九，另一边是百万分之一，比值仍为 9。如果实际观察次数很少，这个比值可能并不稳定。比值说明区分方向，权重函数处理低计数的影响，二者回答不同问题。

</details>

## 出处与许可 { #credits }

Jeffrey Pennington、Richard Socher、Christopher D. Manning：[GloVe: Global Vectors for Word Representation](https://aclanthology.org/D14-1162/)，EMNLP 2014，1532–1543，DOI 10.3115/v1/D14-1162。

原文及原图表 © 2014 Association for Computational Linguistics。按 [ACL 版权政策](https://aclanthology.org/faq/copyright/)，本页所用原作及本页改编内容按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 提供，限非商业使用、署名、相同方式共享，不适用仓库代码的 MIT 许可。改编包括整理断行、图表裁取、中译、公式重排与教学注释。译文和课程解读不是作者原稿；完整正文及参考文献见[正式 PDF](https://aclanthology.org/D14-1162.pdf)。

[返回经典论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
