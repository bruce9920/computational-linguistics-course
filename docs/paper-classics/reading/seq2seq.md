---
hide:
  - navigation
---

# Seq2Seq：为什么只倒过来读原句，不倒着写译文？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Sequence to Sequence Learning with Neural Networks*

Ilya Sutskever、Oriol Vinyals、Quoc V. Le · NIPS 2014 · [出版记录](https://proceedings.neurips.cc/paper_files/paper/2014/hash/5a18e133cbf9f257297f410bb7eca942-Abstract.html) · [英文原文 PDF](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf) · [论文索引](../../paper-library.md)

[先在纸上数一数，哪条路径变短了](#reverse){ .paper-jump }

<span class="paper-scope">原文短句对读与中文精讲，非全文翻译。原图表和完整推导请看各节标明的 PDF 页；算例和示意图为课程自编。</span>

</div>


## 先把词典拿开：输入两个词，输出几个词？

假设把一个逐词打标签的程序拿来翻译。程序每读到一个词就输出一个标签，做词性标注很顺手；现在输入“请／坐”，它只有两个输出格。第一格写 *Please*，第二格若写 *take*，余下的 *a seat* 写在哪儿？当然可以专门设计插入、删除和调序规则，但作者尝试把“读到哪里”和“写到哪里”交给两套不同的循环过程。

读这篇论文时，先区分三个常被混用的问题：**原句存在哪里？下一步如何打分？有了分数，最后选出哪条译文？** 第一问属于表示，第二问属于概率模型，第三问属于搜索。下面用同一句“请坐”一直走到句末，再看作者那项反直觉的改动：把“请／坐”读成“坐／请”。

## §2｜把翻译拆成连续的选择

[原图 1，PDF 第 2 页](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=2)把读入和写出分成两个阶段。一个 LSTM 把输入读成定长表示 $v$，另一个 LSTM 从它出发，依次产生译文，直到给出句末符号。

| 阶段 | 本例中依次发生什么 | 下一步可以用什么 |
| --- | --- | --- |
| 编码 | 读“请”，再读“坐”，到源句边界 | 最后得到的状态 $v$ |
| 交接 | 用 $v$ 初始化解码器 | 源句信息随状态带过去 |
| 解码 | 写 *Please*，再写 *take*、*a*、*seat* | 已写的前缀和不断更新的状态 |
| 停止 | 选择句末标记 EOS | 不必事先知道目标句有几个词 |

这里的“定长”指表示的维数固定，并不要求每句话得到相同的数值，也不限制译文长度。上表画的是信息流，不是逐层列出所有 LSTM 单元。回头看图 1 时，把手指放在两阶段交界处：**目标句写到最后，模型已无法重新翻看某一个源词的编码结果。**

[式 (1)，第 3 页](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=3)写的是整个输出序列的条件概率。用 $x$ 代指源句，$y_{<t}$ 表示已生成的词，记作：

$$
P(y\mid x)=\prod_{t=1}^{T'}P(y_t\mid v,y_{<t}).
$$

假设四个译词及句末符的条件概率依次是 0.8、0.5、0.9、0.5 和 0.8，整条路径给出的概率就是 $0.8\times0.5\times0.9\times0.5\times0.8=0.144$。每个因子以前面的选择为条件，不能把它们当成互不相干的词频。此处是**定长表示**，没有为每个译词重新挑选一组源词状态。

### 训练时能看标准译文，使用时呢？

同样是预测第 3 个词，训练时可以把参考译文的 *Please take* 当作已知前缀，问模型给 *a* 多少概率。若模型刚才其实更偏好 *sit*，训练仍可把正确的 *take* 喂回去。这个做法常叫教师强制（teacher forcing）；对照[《动手学深度学习》的编码器与解码器演算](https://d2l.ai/chapter_recurrent-modern/seq2seq.html)，注意参考译文会错开一个位置：作为输入的是已经发生的词，作为答案的才是当前词。没有把第 3 个词预先亮出来。

翻译新句子时没有参考答案。如果已经写了 *Please sit*，下一步就要在这个前缀下重算，而不是继续沿用 *Please take* 后面的概率。这个差别会带来一个有趣的误会：**每步都选最可能的词，未必得到整句概率最高的译文。**

### 一次岔路：局部最优为什么会输？

沿用前面的数字。假设 *Please* 之后，*take* 得 0.5，*sit* 得 0.4，其余候选合计 0.1。下面只追踪两条完整路径：

| 路径 | 从 *Please* 往后的各步概率（含 EOS） | 连同 *Please* 的整句概率 |
| --- | --- | ---: |
| *Please take a seat* | $0.5\times0.9\times0.5\times0.8$ | 0.144 |
| *Please sit down* | $0.4\times0.9\times0.9$ | 0.2592 |

只保留一个前缀，第二步就把 *sit* 淘汰了。暂时保留前两名，下一步两条前缀的累计概率是 $0.8\times0.5\times0.9=0.36$ 和 $0.8\times0.4\times0.9=0.288$。到第四步，前者还要乘 0.5 才能写出 *seat*，后者却能乘 0.9 结束，名次反转。这里按原始概率比较，不另加长度修正；两条路径只是教学假设，不能据此判断哪句英语更地道。

这就是**束搜索**的用处：每轮让仍在竞争的前缀各自向后延伸，把累积分数较低的分支剪掉，已完成的候选另存。束宽是同时保留的候选规模，不是译文长度，也不是训练出的模型数量。树越早被剪掉的分支，后面越没有机会翻盘。再看[论文 §3.2 的解码过程](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=4)，就能看出为什么要把模型概率与搜索结果分开。

## §3.3｜为什么只翻转源句？ { #reverse }

<div class="cl-parallel-pair" id="excerpt-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=4">原文节选 · PDF 第 4 页</a></p>

While we do not have a complete explanation to this phenomenon, we believe that it is caused by the introduction of many short term dependencies…

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

虽然我们还不能完全解释这一现象，但我们认为，它可能源于引入了许多短期依赖……

</div>

</div>

读出作者的保留语气：这是解释性假说。回到“请／坐”：若对应 *Please* 的“请”最先读入，等模型准备写 *Please* 时，中间已经隔了“坐”。反过来读成“坐／请”，刚读完“请”就能准备写 *Please*。注意，这是**训练与使用时约定一致的源端预处理**，不是把中文倒着输入一个按正常词序训练好的系统，更不是让模型倒着输出英语。

为了把“变近”说得更准确，换成有三对整齐对应的词来计数。假定 A、B、C 分别对应甲、乙、丙。这里只数输入和输出词位之间的步数，省去两段间的分隔符。正常顺序的 A 在位置 1，甲在位置 4，间隔 3；反转源句后，A 到了位置 3，距离甲只剩 1。

<figure class="course-drawing" markdown="span">
![源句反转时，首对距离从 3 降至 1，末对从 3 升至 5，三对平均距离仍为 3。](../../assets/images/classics/seq2seq/lesson.svg)
<figcaption>课程自绘 · 三对词，平均距离仍是 3</figcaption>
</figure>

平均距离没有下降，最短距离却下降了。对最开始的译词，反向传播更快就能碰到对应的输入。这个理想化例子假定单调的一一对齐；实际翻译还会增词、删词、调序，不能把它当成对全部句对的证明。

## §§3.2–3.6｜哪两行才能检验这条假说？

[表 1 和表 2，第 6 页](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=6)都报告英译法 BLEU，但问题不同。先锁定表 1 的单模型、束宽 12。顺序输入 26.17，反序输入 30.59，表内差值为 **4.42 个 BLEU 分**。§3.3 行文另报 25.9 与 30.6；这里按表内同条件逐行比较，不把两个位置的数混着减。

同一张表里，五个反序模型集成、束宽仍为 12，得到 34.81。此时变化的不只是词序，不能把它与 26.17 的所有差距归于反转。束搜索指每一步保留若干条较有希望的译文前缀；它是对[式 (2) 的近似搜索](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=4)，没有保证一定找到全局最佳译文。

表 2 中的 36.5 又换了条件：先由统计机器翻译系统提出 1,000 条候选，再让五个反序模型参与重排。它检验的是联合系统，不是神经网络独立生成的成绩。比较这两张表，比只记住最高分更能看懂论文的贡献。

再做一个交叉检查。表 1 里同是五模型反序集成，束宽从 1 提到 2，BLEU 从 33.00 升到 34.50；从 2 提到 12，只再升 0.31。这里改的是**怎么搜**，不是“多学了多少语言知识”。若要理解 BLEU 为何不是上面的整句概率，可以转到[BLEU 原文对读](bleu.md)：前者依据候选译文与参考译文的重合等因素评分，后者是模型自己给一条生成路径打的分。

<details markdown="block">
<summary>自测：若源句和译文都反转，最短距离还会是 1 吗？</summary>

在上面的三对词假设下，输入变成 C、B、A，输出也变成丙、乙、甲。各对距离又都等于 3，第一对更近的优势消失了。若换成天然大幅调序的语言对，还需另做数据分析。

</details>

**留一个问题给下一篇。** 倒序可以让第一个译词离某个输入更近，但写到第十个译词时，能不能主动回头查第一个词？[Bahdanau 等人的解法](bahdanau.md#soft-alignment)改变了交接处能留下什么，而不只是调换读入顺序。

[返回经典论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
