---
hide:
  - navigation
search:
  boost: 0.4
---

# Transformer：一句话中，谁在向谁取信息？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Attention Is All You Need*

Ashish Vaswani、Noam Shazeer、Niki Parmar、Jakob Uszkoreit、Llion Jones、Aidan N. Gomez、Łukasz Kaiser、Illia Polosukhin · NIPS 2017 · [英文 PDF](https://arxiv.org/pdf/1706.03762v7) · [版本记录](https://arxiv.org/abs/1706.03762v7)

[从式 (1) 手算注意力](#scaled-dot-product){ .paper-jump }　[看消融实验](#ablation)

<span class="paper-scope">课程精读笔记，按 arXiv 第 7 版定位。站内收录自绘示意图和手算例，保留少量原文短引，不转载全文或原图表；每处读图提示均链接到论文 PDF 对应页。</span>

</div>

**请把“今天停课”译成英语。** 你已经写到 *Class is*。下一词是 *cancelled*，还是 *over*？两种说法在语法上都通，译者得回头查中文。现在追踪一个问题：**模型怎样在写到 *is* 的位置，拿到“停课”的信息，又把它变成一个英文词？**

<div class="paper-lesson paper-mlm">
<div class="lesson-label">课程自绘 · 先认出论文图 1 的两条路</div>
<div class="flow">
<div class="flow-many" style="grid-template-columns:repeat(2,minmax(0,1fr))">
<div><strong>左路：读原文</strong><span>今天 / 停课</span><span>词嵌入＋位置</span><span>编码器反复联系源词</span></div>
<div><strong>右路：读已写译文</strong><span>起始符 / Class / is</span><span>词嵌入＋位置</span><span>解码器先看左文和自己</span></div>
</div>
<div class="flow-arrow">↓ 在解码器里会合</div>
<div class="flow-start"><strong>交叉注意力</strong><span>用译文当前位置去查中文的两个位置</span></div>
<div class="flow-arrow">↓ 经过后续层和词表投影</div>
<div class="flow-end">给英文候选词打分 → 选择下一词 → 把选择接回右路</div>
</div>
</div>

这是 2017 年的**编码器–解码器**翻译模型。基础版左右各有六层，每个解码器层都会查询编码器顶层的输出。图中只展开一次会合。为便于手算，我们按词切分，实际论文使用子词，单个英文词未必只占一格。

## §1–3.1 · 去掉循环，怎么还要一个词一个词地翻译？ { #architecture }

<div class="cl-parallel-pair" id="no-recurrence">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://arxiv.org/pdf/1706.03762v7#page=1">原文短引 · 第 1 页</a></p>
<p>dispensing with recurrence and convolutions entirely</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">对应中译</p>
<p>完全不再使用循环和卷积。</p>
</div>
</div>

作者从一种**序列转写**任务出发：读一段源文，写另一段译文。请先分清两种“顺序”。一种是模型计算一句话的表示时，必须先算完前一个位置才能处理后一个；另一种是译文还没写出来，生成下一个词必须依赖已写的词。Transformer 拆掉了第一类循环依赖，并没有让第二类条件消失。

**读原文：[图 1 · 编码器与解码器（PDF 第 3 页）](https://arxiv.org/pdf/1706.03762v7#page=3)。** 从左下角沿箭头向上读完整个源句；再从右下角读已生成的译文。横跨两边的箭头把源句表示送到解码器中间的注意力层。

<figure class="course-drawing" markdown="block">

![同一步译词：译文曾经写到哪里，解码器就只能从哪里读取；源句则完整可见。](../../assets/images/paper-study/transformer/visible-prefix.svg)

<figcaption><b>课程自绘：</b>自设译例。右移输入中的 cancelled 位于未来位置，不能让当前查询看见。</figcaption>
</figure>

<div class="cl-parallel-pair" id="attention-types">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://arxiv.org/pdf/1706.03762v7#page=5">原文短引 · 第 5 页</a></p>
<p>The Transformer uses multi-head attention in three different ways:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">对应中译</p>
<p>Transformer 用三种不同的方式使用多头注意力：</p>
</div>
</div>

[§3.2.3（PDF 第 5 页）](https://arxiv.org/pdf/1706.03762v7#page=5)描述了三种使用方式。图 1 里相似的方框实际在做三件事。假设源句是“今天停课”，目标句是 *Class is cancelled today*。

| 图中位置 | 查询从哪里来 | 能向谁取信息 |
| --- | --- | --- |
| 左边的自注意力 | 源句各位置 | 整条源句，包括当前位置两侧 |
| 右下的带掩码自注意力 | 右移过的译文输入 | 当前位置及其左边的译文输入 |
| 右边中间的交叉注意力 | 解码器当前表示 | 编码器输出的全部有效源位置 |

为什么既要**右移**又要**遮挡**？训练时要预测 *cancelled*，这个位置作为输入放的是 *is*，而不是答案本身；同时还要挡住右边那个已经放入 *cancelled* 的输入位置。只做一件，答案仍可能泄露。训练时所有正确前缀已知，整批位置可以并行计算；真正生成时还不知道下一个词，需要逐步写。

## §3.4–3.5 · 先把词和位置写在同一行 { #embedding }

模型收到的是词元编号。“停课”编号即使恰比“今天”大一，也不表示两个词意思相近。编号只用来从表里**取一行**，这行可训练的数才是词嵌入。原版[§3.4–3.5](https://arxiv.org/pdf/1706.03762v7#page=5)先将它乘以 $\sqrt{d_{\mathrm{model}}}$，再逐维加上位置编码，维数不变。

下面搭一个能手算的小模型。把宽度缩成 2，表中第二列**已乘过缩放因子**。位置从 0 起，位置列用[后文的正弦、余弦](#positions)计算。为让读者看清每一步，课程特意选了相加后很整齐的嵌入；数值保留三位小数。

| 词元与位置 | 缩放后嵌入 | 位置编码 | 相加后 |
| --- | --- | --- | --- |
| 今天，源句第 0 位 | (1, −1) | (0, 1) | (1, 0) |
| 停课，源句第 1 位 | (−0.841, 0.460) | (0.841, 0.540) | (0, 1) |
| is，译文第 2 位 | (0.091, 0.416) | (0.909, −0.416) | (1, 0) |

输入的“今天”和 *is* 恰好同为 $(1,0)$，也不会混起来：它们走的是左右两条路。真正的模型要在各自的路上加工这些行。**本次演算只保留交叉注意力，把它之前的整段网络暂时当作原样传递**，所以可以直接沿用表中的行。学完后可在[双头前向实验](../../transformer-forward.md)里把省略的模块放回去。

## §3.2.1 · 把注意力从头算一次 { #scaled-dot-product }

**读原文：[图 2 · 缩放点积与多头注意力（PDF 第 4 页）](https://arxiv.org/pdf/1706.03762v7#page=4)。** 左图自下往上读：Q 与 K 矩阵相乘、缩放、必要时遮挡、归一化，最后才引入 V。右图把相同流程放到多组不同的投影中。

[原文式 (1) · 第 4 页](https://arxiv.org/pdf/1706.03762v7#page=4)把所有位置的计算叠在一起：

$$
\operatorname{Attention}(Q,K,V)
=\operatorname{softmax}\left(\frac{QK^{\mathsf T}}{\sqrt{d_k}}\right)V.
$$

把 $Q$ 看成“我要找什么”，$K$ 看成“我能与什么匹配”，$V$ 是实际传递的内容。三者由模型学到的投影得到，不能把它们当三个已经写好的汉语标签。$d_k$ 是**单个头里一个键向量的维数**，不是句子长度。

**第一步：三组向量从哪里来？** 在交叉注意力里，由 *is* 所在行发问。给这一行乘一个两行两列的矩阵，得到查询：

$$
q=(1,0)
\begin{pmatrix}0&\sqrt{2}\\1&0\end{pmatrix}
=(0,\sqrt{2}).
$$

源句的两行各做两次投影。为了看清区别，键投影用单位矩阵，保留原来的两维；值投影用一列 $(2,6)^{\mathsf T}$，把每行压成一个数。因此键分别为 $(1,0)$ 和 $(0,1)$，值分别为 $1\times2+0\times6=2$ 和 $0\times2+1\times6=6$。这些矩阵是课程设定的；真实的投影是在训练中学出来的。

**第二步：算匹配，再决定读多少。** 点积就是对应维相乘再相加。与“今天”比，$0\times1+\sqrt{2}\times0=0$；与“停课”比，$0\times0+\sqrt{2}\times1=\sqrt{2}$。别急着用后一个数去乘值，先除以 $\sqrt{2}$，再把两个分数放到**同一个分母**里。

<div class="paper-lesson paper-mlm">
<div class="lesson-label">课程自绘 · 一行查询、两列来源</div>
<div class="flow">
<div class="flow-start">is 所在行发问，分数按键的维数缩放</div>
<div class="flow-arrow">↓</div>
<div class="flow-many" style="grid-template-columns:repeat(2,minmax(0,1fr))">
<div><strong>今天</strong><span>点积 0 → 缩放后 0</span><span>指数 1</span><span>1 / (1 + e) ≈ 0.269</span></div>
<div><strong>停课</strong><span>点积 √2 → 缩放后 1</span><span>指数 e</span><span>e / (1 + e) ≈ 0.731</span></div>
</div>
<div class="flow-arrow">↓ 用两个权重去读两份值</div>
<div class="flow-end">0.269 × 2 ＋ 0.731 × 6 ≈ 4.924</div>
</div>
</div>

**第三步：核对形状。** 读出的是 4.924，不是一个英文词。它落在两个值之间，符合权重非负、总和为 1 的预期。下表只跟踪一个译文位置、一个注意力头，不写批次维。

| 对象 | 小算例 | 论文基础版，仍按两个源词算 |
| --- | --- | --- |
| 查询 $Q$ | 1 × 2 | 1 × 64 |
| 键 $K$ | 2 × 2 | 2 × 64 |
| 权重表 | 1 × 2 | 1 × 2 |
| 值 $V$ | 2 × 1 | 2 × 64 |
| 读出 | 1 × 1 | 1 × 64 |

**只动一处试试。** 把“停课”的值由 6 改成 2，键不动。注意力图一格都不变，输出却变成 2。高权重只能说这份值乘了较大的系数，不能单凭颜色判断它向下游传了什么。

**为什么要除以根号？** 对照原文脚注 4。若两边分量独立、均值为 0、方差为 1，点积是 $d_k$ 个乘积之和，方差为 $d_k$。除以 $\sqrt{d_k}$ 后方差回到 1。这样做是为了减轻分数差距过大带来的 softmax 饱和；这里的独立性是假设，不是对任意训练后网络的测量结论。

<details><summary>自检：换到译文自注意力，若打分仍为 0、1，第二列是未来词，直接清零它的值行吗？</summary><p>不行。沿用原值 2、6，只清零第二个值会得到约 0.538，因为未来位置还占了 0.731 的权重。应在 softmax 之前把那个分数设为负无穷。于是权重变成 1 和 0，读出值才是 2。论文图 2 的 Mask 必须放在 SoftMax 前面，理由就在这里。</p></details>

## §3.2.2–3.4 · 八个头是八次重复吗？ { #multi-head }

[原文第 5 页](https://arxiv.org/pdf/1706.03762v7#page=5)中，下标 $i$ 同时落在三组投影矩阵上。先为每个头计算：

$$
\mathrm{head}_i=\operatorname{Attention}(QW_i^Q,KW_i^K,VW_i^V).
$$

再把各头的结果沿特征维拼起来，经过输出投影：

$$
\operatorname{MultiHead}(Q,K,V)=\operatorname{Concat}(\mathrm{head}_1,\ldots,\mathrm{head}_h)W^O.
$$

在基础版里，输入宽度是 512，每个头只输出 64 维，八头拼接才回到 512。每头可以学习不同投影；这提供了分工的可能性，并没有把某个头预先指定为“找主语”或“找宾语”。

**再回到图 1 的蓝色框。** 注意力在不同位置之间传信息，前馈层则把每个位置单独拿出来加工，按式 (2) 先从 512 维升到 2048 维，经 ReLU，再回到 512 维：

$$
\operatorname{FFN}(x)=\max(0,xW_1+b_1)W_2+b_2.
$$

同一层不同位置共用这套参数，不同层不必相同。旁边绕过去的箭头对应残差连接。原版是 $\operatorname{LayerNorm}(x+\operatorname{Sublayer}(x))$，即先相加再归一化。标题中的“只需注意力”并不表示整张网络没有其他运算。

## 回到 *Class is*：要选词，为什么还要再做一次 softmax？ { #output }

回到[图 1 顶端](https://arxiv.org/pdf/1706.03762v7#page=3)。原模型把解码器最后一层每个位置的 512 维向量，线性映射成词表里每个词元的分数。上一次归一化回答“读哪几个**位置**”，这一次回答“输出哪个**词元**”。源句两个位置与英文词表大小没有相等的理由。

继续小模型，跳过多头拼接、残差和后续层，直接拿 $z=4.924$ 做一次自设的线性变换（含偏置）。假设词表只剩三个候选：

| 候选 | 词表分数 | 取指数 | 除以指数之和 |
| --- | ---: | ---: | ---: |
| cancelled | $z-3=1.924$ | 6.85 | 0.648 |
| over | 1 | 2.72 | 0.257 |
| today | 0 | 1 | 0.095 |

贪心选词会得到 *cancelled*，下一步右路变成“起始符 / Class / is / cancelled”。**0.731 与 0.648 不相等**：前者是“停课”所占的读入权重，后者是这个小词表里的输出概率。论文实际翻译解码还使用束搜索；这里用贪心只为展示一次选择。

<details><summary>把上一节的干预做到底：若两个值都变成 2，译词会变吗？</summary><p>会。此时 z 为 2，三个分数为 −1、1、0，贪心选择变成 over。虽然注意力仍偏向“停课”，译文却已经变了。这个课程构造的反例说明为什么不能拿一张热图直接当作模型的翻译解释。</p></details>

## §3.5 · “猫追狗”和“狗追猫” { #positions }

若只交换两个源词的位置，普通全局自注意力可随之交换两行输出，却没有独立的信号告诉它谁在前。作者在词嵌入上直接加同维的位置编码。把[原文第 6 页](https://arxiv.org/pdf/1706.03762v7#page=6)的两个式子共用的角度记为 $\theta=p/10000^{2i/d_{\mathrm{model}}}$，则

$$
\operatorname{PE}(p,2i)=\sin\theta,
\qquad \operatorname{PE}(p,2i+1)=\cos\theta.
$$

第一个维度对取 $i=0$。位置 $p=0$ 时得到 $(0,1)$，位置 $p=1$ 时约为 $(0.841,0.540)$。同一个“猫”换位置后，输入向量也随之改变。原文选择正弦方案并不等于用实验排除了可学习的位置向量，下面的表 3 正好能核对。

## §4–5 · “路径短”和“运算少”是两回事 { #complexity }

**读原文：[表 1 · 路径长度与计算量（PDF 第 6 页）](https://arxiv.org/pdf/1706.03762v7#page=6)。** 第二列是每层复杂度，第三列是必须串行的操作量，最后一列才是最长路径。不要把三列混成一个“快”。

<figure class="course-drawing" markdown="block">

![从三个位置扩到六个位置时，全局注意力打分表由九格扩到三十六格。](../../assets/images/paper-study/transformer/score-growth.svg)

<figcaption><b>课程自绘：</b>自设序列长度。每格是一对查询和键的分数；这里只数打分格子，不是计时。</figcaption>
</figure>

令 $n$ 为序列长度、$d$ 为表示维数。表中的全局自注意力项是 $O(n^2d)$，循环层是 $O(nd^2)$。若 $n$ 从 100 变为 200，注意力打分矩阵从一万个格子增至四万个。两个相隔很远的词在一层内就可直接联系，不代表序列加长没有代价；这张表也不是整套模型真实用时的测量。

[§5.3 的式 (3) · 第 7 页](https://arxiv.org/pdf/1706.03762v7#page=7)解释学习率如何先升后降。设步数 $t>0$，预热步数 $w=4000$：

$$
\eta(t)=d_{\mathrm{model}}^{-1/2}\min(t^{-1/2},tw^{-3/2}).
$$

在 $t=w$ 时两项相等。第 2000 步的学习率是峰值的一半；第 16000 步虽然已经过了四倍预热步数，按平方根倒数衰减，恰好也只降到峰值的一半。

## §6 · 先认清哪张表能回答哪一个问题 { #ablation }

**读原文：[表 2 · 机器翻译测试结果（PDF 第 8 页）](https://arxiv.org/pdf/1706.03762v7#page=8)。** 同看英译德列：基础版 27.3、大模型 28.4，相差 1.1 BLEU。这里是 newstest2014 测试集，不能与表 3 的开发集分数直接相减。

**读原文：[表 3 · 结构消融（PDF 第 9 页）](https://arxiv.org/pdf/1706.03762v7#page=9)。** 看列 h，先取基础行的八头 25.8，再读 (A) 组的一头 24.9、十六头 25.8、三十二头 25.4。横向同时看每头宽度。

**“头越多越好”经得起这张表吗？** 从 1 到 8 确实提高了 0.9 BLEU，但从 8 到 16 没有提高，32 头还下降了。并且随着头数增加，每头宽度在减小。实验比较的是这一组总宽度受限的方案，不能把结论推广为任意网络的最佳头数。

看 (E) 行，可学习的位置向量得到 25.7，基础版为 25.8。两个数非常接近，只能说在这项开发集实验中差别很小，不能证明两者在更长句子上也一样。

**读原文：[表 4 · 英语成分句法分析（PDF 第 10 页）](https://arxiv.org/pdf/1706.03762v7#page=10)。** 先看训练条件，再看 WSJ 第 23 节上的 F1。同为四层 Transformer，只用 WSJ 时是 91.3，半监督时是 92.7。

最后一张表换了任务：比较的是预测成分与参考成分的匹配，不再是译文的 BLEU。作者把句法树写成可生成的序列，测试这种结构能否迁移到翻译以外。读到 92.7 时应同时记住训练条件，不把它当成只用树库就能达到的分数。

## 附图 · 一条注意力连线能证明什么？ { #attention-plots }

**读原文：[图 3 · 远距离依赖（PDF 第 13 页）](https://arxiv.org/pdf/1706.03762v7#page=13)。** 这里只展示了从 making 出发的注意力。观察跨过多个词、连向 more difficult 的线，不要把它误读为所有位置的完整矩阵。

**读原文：[图 4 · 代词回指（PDF 第 14 页）](https://arxiv.org/pdf/1706.03762v7#page=14)。** 下半幅只保留 its 这个查询。两个头分别突出了 Law 和 application，连起来可提出一个有关领属与回指的假设。

**读原文：[图 5 · 不同头的结构偏好（PDF 第 15 页）](https://arxiv.org/pdf/1706.03762v7#page=15)。** 同一句、同一层的两个头画出了不同的连线模式。比较颜色之前要确认查询和键在哪一侧。

<figure class="course-drawing" markdown="block">

![自拟对照句把 它 前的动物从 猫 换成 狗，比较一个头的关注位置，并用干预验证预测是否改变。](../../assets/images/paper-study/transformer/attention-probe.svg)

<figcaption><b>课程自绘：</b>课程自拟检验方案，不是论文的注意力权重或实验结果。</figcaption>
</figure>

<details><summary>能否据此断言某个头专门负责回指？</summary><p>还不能。挑一个可检验的说法：若这个头稳定追踪先行词，那么更换名词、改变干扰词的位置后，连线应跟着正确的先行词移动。需要在多句标注数据上比较，还可以检查屏蔽这个头时真正的预测是否改变。几幅可视化本身不能完成这些检验。</p></details>

## 怎样对照其他讲解读这篇论文？ { #further-reading }

- 先沿着[费米子父的中文图解](https://zhuanlan.zhihu.com/p/2056397280274600235)和 [Jay Alammar 的图解](https://jalammar.github.io/illustrated-transformer/)辨认编码器和解码器，再把本页“停课”的键和值指给自己看。若把两者弄反，回到图 2 找与权重相乘的那条线。
- 打开 Harvard NLP 的 [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/)，在代码中找 `attention`，核对遮挡、归一化、乘值的执行顺序。代码版本和论文图示不一定处处相同，特别留意层归一化的位置。
- 在[注意力热图](../../attention-visual-lab.md#map)切换“因果”和“只清零第三个值”，看同一行的分母有没有变化。那是另一个可运行的例子，不是本页三词词表的测量结果。

## 出处与使用范围 { #credits }

Vaswani 等，*Attention Is All You Need*，2017。[论文版本记录](https://arxiv.org/abs/1706.03762v7) · [英文原文 PDF](https://arxiv.org/pdf/1706.03762v7)。站内提供课程笔记、自绘示意图、必要短引和原文入口；涉及论文的结构、公式和实验数据，均可通过就近的页码链接核对。站内短引及页码供对照；本站内容仅供学习交流；如有权利问题，请通过[仓库联系维护者](https://github.com/bruce9920/computational-linguistics-course/issues)。

接着读 [BERT：怎样把 Transformer 编码器用于预训练？](../../paper-parallel/bert.md#sec-3-1-pair-4)

[返回 20 篇经典论文](../index.md)
