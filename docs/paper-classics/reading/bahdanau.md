---
hide:
  - navigation
search:
  boost: 0.4
---

# Bahdanau 等：为什么翻译到一个新词，就要重新看一遍原句？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Neural Machine Translation by Jointly Learning to Align and Translate*

Dzmitry Bahdanau、Kyunghyun Cho、Yoshua Bengio · ICLR 2015 · [英文 PDF](https://arxiv.org/pdf/1409.0473v7) · [版本记录](https://arxiv.org/abs/1409.0473v7)

[直接手算一次软对齐](#soft-alignment){ .paper-jump }

<span class="paper-scope">原文短句对读与中文精讲，非全文译稿。页码按 arXiv 第 7 版；图示和算例由课程绘制。</span>

</div>

## §1 · 读完整句，再把原文收走？ { #bottleneck }

<div class="cl-parallel-pair" id="fixed-vector">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://arxiv.org/pdf/1409.0473v7#page=1">原文短引 · 第 1 页</a></p>
<p>A decoder then outputs a translation from the encoded vector.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">对应中译</p>
<p>解码器随后根据这个编码得到的向量输出译文。</p>
</div>
</div>

留意这个单数的 *vector*。在作者拿来比较的那类模型中，源句无论多长，都要把翻译时用得上的信息塞进一个固定长度的向量。解码器每写一个词，自己的状态都会变，但每次读到的**源句摘要**都是同一份。

试译“上周在图书馆借的那本书，我今天终于还了”。写到 *borrowed*，需要辨认“借”；写到 *returned*，还得分清“还”是归还，不是“仍然”。问题不是一个向量在逻辑上绝对存不下这句话，而是训练出的网络能否从同一份摘要中反复准确取回不同细节。这是作者要检验的猜想。

把[上一篇 Seq2Seq](seq2seq.md)的“交接”改一次就能看出区别：

| 时刻 | 只交一份摘要 | 本文的 RNNsearch |
| --- | --- | --- |
| 读完原句 | 编码为一份定长表示 | 留下每个位置的表示，按原句顺序排好 |
| 准备写 *borrowed* | 根据摘要和译文前缀继续 | 用当前需要为所有位置打分，读出偏向“借”的摘要 |
| 准备写 *returned* | 只能从原有表示继续 | 保留同一排表示，重新打分，读出偏向“还”的摘要 |

这里容易产生一个新误会：是不是注意力把定长向量换成了不定长向量？仔细看最后一格。**留给解码器查阅的位置个数**随句子长度变，**每一步混合出来的摘要维度**仍然固定。真正改变的是：压缩一次就结束，还是知道自己需要什么以后再压缩。上表描述的是机制，具体英文词和接下来的数值都是教学假设，不是论文的英法翻译结果。

## §3.1 · 从同一个 c 到每一步自己的 cᵢ { #soft-alignment }

<div class="cl-parallel-pair" id="weighted-sum">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://arxiv.org/pdf/1409.0473v7#page=3">原文短引 · 第 3 页</a></p>
<p>a weighted sum of these annotations</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">对应中译</p>
<p>这些位置表示的加权和</p>
</div>
</div>

[对照原图 1 和式 (4)–(6) · 第 3 页](https://arxiv.org/pdf/1409.0473v7#page=3)。图中纵向的一列对应源句的一个位置，汇到加号的线表示各位置为当前译词贡献多少。下标 $i$ 表示**正在写的译词**，$j$ 表示**回看的源词**。

1. 双向编码器给源句的第 $j$ 个位置产生表示 $h_j$，它已经包含左右语境，不是词典里的孤立词义。
2. 取写上一个词时的解码状态 $s_{i-1}$，给每个源位置打一个匹配分 $e_{ij}=a(s_{i-1},h_j)$。这里的 $a$ 是随翻译任务一起训练的前馈网络。
3. 固定 $i$，沿着源句把这些分数转成总和为 1 的权重，再对位置表示做加权求和：

$$
\alpha_{ij}=\frac{\exp(e_{ij})}{\sum_{k=1}^{T_x}\exp(e_{ik})},
\qquad c_i=\sum_{j=1}^{T_x}\alpha_{ij}h_j.
$$

先停在第 2 步。解码器还没生成 *returned*，凭什么知道要看“还”？它其实不知道答案。$s_{i-1}$ 概括了已经写过的内容和此前读到的源句信息，代表此时翻译进行到了哪里。**给这一行起名叫 returned，是我们看见最后的输出以后，回头给它加的标签。** 它不是交给打分器的小抄。

如果想打开 $a$ 这个黑箱，可以看[附录第 14 页](https://arxiv.org/pdf/1409.0473v7#page=14)：

$$
e_{ij}=v_a^\top\tanh(W_a s_{i-1}+U_a h_j).
$$

$W_a$ 和 $U_a$ 先把两种表示变换成同样长的一列数，逐项相加。$\tanh$ 对每一项做非线性变换，最后用 $v_a$ 把这列数汇成一个分数。“加性注意力”中的“加”就在这里。假如去掉中间的非线性，分数会拆成只依赖上一步状态的常数与只依赖源位置的分数。对同一行做 softmax，那个常数会抵消；换了译文前缀，也没法改变各位置的相对权重。后面的自检会用到这件事。

这里的 $T_x$ 是源句长度。先别急着用整条句子，只取“借／今天／还”三个位置。假设生成 *returned* 之前，分数是 $0,0,\ln 3$，取指数就变成 $1,1,3$。三项相加是 5，分别除以 5。

<div class="paper-lesson paper-mlm">
<div class="lesson-label">课程自绘 · 固定一个目标词，横向读这一行</div>
<div class="flow">
<div class="flow-start">准备写 returned，回看源词</div>
<div class="flow-arrow">↓</div>
<div class="flow-many">
<div><strong>借</strong><span>1 ÷ 5 = 0.2</span></div>
<div><strong>今天</strong><span>1 ÷ 5 = 0.2</span></div>
<div><strong>还</strong><span>3 ÷ 5 = 0.6</span></div>
</div>
<div class="flow-arrow">↓</div>
<div class="flow-end">按 0.2、0.2、0.6 混合三个位置的表示</div>
</div>
</div>

接下来不要把 0.2、0.2、0.6 三个数当作最终摘要，向量还没有加起来。把每个位置的两维表示分别乘上该位置的权重：

| 来源 | 原来的位置表示 | × 权重 | 对此次摘要的贡献 |
| --- | --- | ---: | --- |
| 借 | $(1,0)$ | 0.2 | $(0.2,0)$ |
| 今天 | $(0,1)$ | 0.2 | $(0,0.2)$ |
| 还 | $(2,1)$ | 0.6 | $(1.2,0.6)$ |

第一列坐标相加是 $0.2+0+1.2=1.4$，第二列是 $0+0.2+0.6=0.8$，得到 $c_i=(1.4,0.8)$。第三个位置权重最高，但它没有独占结果。反过来检查写 *borrowed* 那一步：用同一批表示，若权重为 $0.6,0.2,0.2$，则读出 $(1.0,0.4)$。改变的是这一次查阅原句的方式，不是重做一遍编码。

接着算 $s_i=f(s_{i-1},y_{i-1},c_i)$，再用 $g(y_{i-1},s_i,c_i)$ 给候选译词分配概率。**0.6 是“还”这个源位置的权重，不是生成 returned 的概率。** 一个分布在源位置上，另一个分布在目标词表上。

### 为什么不用人手工连好每一对词？

假设只剩 *returned* 和 *borrowed* 两个候选，模型给前者的概率为 0.4，参考译文写的却是 *returned*。训练损失中的这一项就是 $-\ln 0.4\approx0.916$。若模型改进后给它 0.8，损失会降至约 0.223。这里的训练信号来自**译词**，并没有哪一步告诉模型“请把‘还’的权重调成 0.6”。

能这样训练，靠的是前面那次加权求和。稍微改变某个位置的分数，就可能改变混合摘要、候选词概率和最后的损失。沿这条链反向求导，可以同时调整对齐网络和翻译网络。假如一开始只挑分数最高的一个位置，分数稍微变动却没有换掉第一名，读出的内容就完全不变，普通求导也就很难教会这个离散选择器。原文标题里的“联合学习”指的正是两部分用同一个翻译任务来学。使用模型时则没有参考译文，作者用[束搜索选取译文，第 5 页](https://arxiv.org/pdf/1409.0473v7#page=5)。

## §3.2、§5.2 · 一条不沿对角线的路径 { #alignment-plot }

[第 4 页的双向编码器](https://arxiv.org/pdf/1409.0473v7#page=4)把从左向右和从右向左读到的信息拼起来。因此读某个位置，不等于只读那一个字。

再看[第 6 页图 3(a)、(d)](https://arxiv.org/pdf/1409.0473v7#page=6)和[第 7 页的解释](https://arxiv.org/pdf/1409.0473v7#page=7)。**原图里黑色是 0，白色是 1**，越亮才表示权重越大。横轴是英语源词，纵轴是生成的法语词。先横着读同一个目标词所在的一行，再把下一行最亮的位置与它比较：

- 图 3(a) 中，法语的中心名词 *zone* 比修饰语先出现，英语对应的 *Area* 却在短语末尾。强权重跳到后面、再折回，恰好能容纳语序差异。
- 图 3(d) 中，英语冠词 *the* 要怎么译，与后面的名词有关。英语 *the man* 译成法语 *l’homme*，只有同时考虑后面的名词，才容易解释为什么冠词在这里要省音。只画“冠词对冠词”的一根线，反而不容易看出这种关联。

这些热区能提出一种语言学解释，却不是人工词对齐的金标准。若要检验一种对齐规则是否普遍成立，应对许多相似结构做独立标注，再比较预测与标注。

## §5.1 · 一张表为何能让结论反过来？ { #table-one }

[原图 2 · 第 5 页](https://arxiv.org/pdf/1409.0473v7#page=5)按长度比较翻译表现；[原表 1 · 第 7 页](https://arxiv.org/pdf/1409.0473v7#page=7)则要特别看列名。下表只摘取做这道比较所需的数字，末行差值由课程计算。

| 比较对象 | 全部测试句 BLEU | 不含未知词的子集 BLEU |
| --- | ---: | ---: |
| RNNsearch-50★ | 28.45 | 36.15 |
| Moses | 33.30 | 35.63 |
| 前者减后者 | −4.85 | +0.52 |

星号意味着训练更久；右列除去原句或参考译文含未知词的样本，还禁止模型生成未知词标记。不能把右列的微弱领先当成全测试集领先。若要更直接比较同一训练长度上限下的两种神经模型，应回到左列：RNNencdec-50 为 17.82，RNNsearch-50 为 26.75，相差 8.93 BLEU。这个比较支持整套架构的改进，不单独识别其中某一个零件的因果贡献。

<details><summary>自检：只给同一行所有匹配分加 8，会让对齐更集中吗？</summary><p>不会。取指数后分子和分母都乘上相同的常数，权重不变。要让某个位置更突出，必须改变它与其他位置的相对分差。</p></details>

## 对着动画辨认：谁在查谁？

[Jay Alammar 的机器翻译动画](https://jalammar.github.io/visualizing-neural-machine-translation-mechanics-of-seq2seq-models-with-attention/)把编码器保留下来的状态排成一列。看到解码器准备写下一个词时暂停，试着指出哪些量保持不变，哪些量会重新计算。再读[Transformer 的缩放点积](transformer.md#scaled-dot-product)，不要用一个“注意力”把两处差异抹平：

- **谁查谁？** 本文是译文端向源句查阅。Transformer 的编码器自注意力则是源句中的位置互相查阅；它也有译文端向源句查阅的交叉注意力。
- **怎么算分？** 本文用加法和非线性网络。Transformer 常用投影后的查询和键做点积再缩放。这和“谁查谁”是两个不同的问题。

一个更苛刻的自测：若“借”和“还”的位置表示刚好完全相同，在其他位置权重不变时，把这两处的权重对调，摘要会变吗？不会。两项可以合并成同一个向量乘权重之和。仅凭一张亮暗分明的图，不能断言它就是模型作出译词选择的唯一理由。

[返回 20 篇经典论文](../index.md)
