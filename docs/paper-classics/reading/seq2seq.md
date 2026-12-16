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


## §2｜把翻译拆成连续的选择

“请／坐”可以译成 *Please / take / a / seat*。如果一个输入位置只允许对应一个输出位置，多出的词从哪里来？[原图 1，PDF 第 2 页](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=2)把读入和写出分成两个阶段。一个 LSTM 把输入读成定长表示 $v$，另一个 LSTM 从它出发，依次产生译文，直到给出句末符号。

[式 (1)，第 3 页](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=3)写的是整个输出序列的条件概率。用 $x$ 代指源句，$y_{<t}$ 表示已生成的词，记作：

$$
P(y\mid x)=\prod_{t=1}^{T'}P(y_t\mid v,y_{<t}).
$$

假设四个译词及句末符的条件概率依次是 0.8、0.5、0.9、0.5 和 0.8，整条路径给出的概率就是 $0.8\times0.5\times0.9\times0.5\times0.8=0.144$。每个因子以前面的选择为条件，不能把它们当成互不相干的词频。此处是**定长表示**，没有为每个译词重新挑选一组源词状态。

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

读出作者的保留语气：这是解释性假说。假定 A、B、C 分别对应甲、乙、丙。这里只数输入和输出词位之间的步数，省去两段间的分隔符。正常顺序的 A 在位置 1，甲在位置 4，间隔 3；反转源句后，A 到了位置 3，距离甲只剩 1。

<figure class="course-drawing" markdown="span">
![源句反转时，首对距离从 3 降至 1，末对从 3 升至 5，三对平均距离仍为 3。](../../assets/images/classics/seq2seq/lesson.svg)
<figcaption>课程自绘 · 三对词，平均距离仍是 3</figcaption>
</figure>

平均距离没有下降，最短距离却下降了。对最开始的译词，反向传播更快就能碰到对应的输入。这个理想化例子假定单调的一一对齐；实际翻译还会增词、删词、调序，不能把它当成对全部句对的证明。

## §§3.2–3.6｜哪两行才能检验这条假说？

[表 1 和表 2，第 6 页](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=6)都报告英译法 BLEU，但问题不同。先锁定表 1 的单模型、束宽 12。顺序输入 26.17，反序输入 30.59，表内差值为 **4.42 个 BLEU 分**。§3.3 行文另报 25.9 与 30.6；这里按表内同条件逐行比较，不把两个位置的数混着减。

同一张表里，五个反序模型集成、束宽仍为 12，得到 34.81。此时变化的不只是词序，不能把它与 26.17 的所有差距归于反转。束搜索指每一步保留若干条较有希望的译文前缀；它是对[式 (2) 的近似搜索](https://proceedings.neurips.cc/paper_files/paper/2014/file/5a18e133cbf9f257297f410bb7eca942-Paper.pdf#page=4)，没有保证一定找到全局最佳译文。

表 2 中的 36.5 又换了条件：先由统计机器翻译系统提出 1,000 条候选，再让五个反序模型参与重排。它检验的是联合系统，不是神经网络独立生成的成绩。比较这两张表，比只记住最高分更能看懂论文的贡献。

<details markdown="block">
<summary>自测：若源句和译文都反转，最短距离还会是 1 吗？</summary>

在上面的三对词假设下，输入变成 C、B、A，输出也变成丙、乙、甲。各对距离又都等于 3，第一对更近的优势消失了。若换成天然大幅调序的语言对，还需另做数据分析。

</details>

[返回经典论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
