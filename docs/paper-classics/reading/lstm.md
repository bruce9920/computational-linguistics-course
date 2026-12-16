---
hide:
  - navigation
---

# LSTM：为什么关上输出门不等于擦掉记忆？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Long Short-Term Memory*

Sepp Hochreiter、Jürgen Schmidhuber · Neural Computation 9(8)，1997，1735–1780 · [出版记录](https://doi.org/10.1162/neco.1997.9.8.1735) · [英文原文 PDF](https://people.idsia.ch/~juergen/lstm1997-2024head.pdf) · [论文索引](../../paper-library.md)

[从 1997 年的两道门读起](#gates){ .paper-jump }

<span class="paper-scope">原文短句对读与中文精讲，非全文翻译。原图表和完整推导请看各节标明的 PDF 页；算例和示意图为课程自编。 此处使用作者提供的 32 页版本，页码不等于期刊页码。</span>

</div>

## §3｜先看错误信号怎样回到前面

假设新闻开头提了一位人名，隔了许多修饰成分，句尾才出现能帮助判断它如何被指代的线索。难点不只在于读到句尾还记不记得人名。训练时，模型到了句尾才发现自己猜错，**这次错误还能给开头那一步多大的纠正信号？**

[§§3.1–3.2，作者版 PDF 第 3 至 6 页](https://people.idsia.ch/~juergen/lstm1997-2024head.pdf#page=3)分析信号沿时间回传时的连乘。只看一条假设每步导数均为 0.8 的路径，十步后比例约为 0.107，五十步后只剩 0.0000143。把局部导数改成 1.2，五十步后却约为 9,100。两种情形都难学。这个标量例子只解释一个连乘因子，完整循环网络存在多条路径。

## §4｜保留一条直通路径，把读写分开 { #gates }

<div class="cl-parallel-pair" id="excerpt-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://people.idsia.ch/~juergen/lstm1997-2024head.pdf#page=1">原文节选 · PDF 第 1 页</a></p>

Multiplicative gate units learn to open and close access to the constant error flow.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">对应中译</p>

乘性门单元会学习何时打开、何时关闭通往恒定误差信号流的通道。

</div>

</div>

[核对图 1 旁的状态与输出公式，作者版第 7 页](https://people.idsia.ch/~juergen/lstm1997-2024head.pdf#page=7)。将记号简化：$s_t$ 是内部状态，$i_t$ 是输入门，$g_t$ 是准备写入的内容，$o_t$ 是输出门，$h$ 把状态映射成可输出的值。原式的骨架是：

$$
s_t=s_{t-1}+i_tg_t,\qquad y_t=o_t h(s_t).
$$

直接连接的系数是 1。若暂时固定门和新增内容，只看从旧状态到新状态的这一条直连路径，导数就是 1。这是图中固定自连接的用意，不能推出整个网络内每条梯度都恒定。

<figure class="course-drawing" markdown="span">
![第一次写 0.6 后状态为 0.8 但输出为零；第二次不写入，仍可读出先前的 0.8 经映射后的值。](../../assets/images/classics/lstm/lesson.svg)
<figcaption>课程自绘 · 写入与读出是两个问题</figcaption>
</figure>

第一步“没有输出”，里面却有 0.8；第二步“没有输入新内容”，里面仍有 0.8。若两步都不允许读出，损失端也未必能把有用的学习信号送进这条路径。“内部可以传递”和“任务已教会模型何时使用它”必须分开。

## §5.4｜哪两个数字值得留下？

[加法任务，第 17 页](https://people.idsia.ch/~juergen/lstm1997-2024head.pdf#page=17)给每个位置一对值：一个实数和一个标记。序列里指定两处，等到末尾才要求给出结果。若两个被标记的数是 0.6 和 −0.2，其他位置哪怕出现 0.9，也不能加入。注意论文把输出缩放到区间内：

$$
r=0.5+\frac{0.6-0.2}{4}=0.6.
$$

若预测 0.57，绝对误差是 0.03，低于论文的 0.04 判准。这道题同时要求**选择、保存、合并**，只记最后一个数字是不够的。

[表 7，第 18 页](https://people.idsia.ch/~juergen/lstm1997-2024head.pdf#page=18)把最短序列长度和最短时间间隔分列。最短长度 1,000 对应的最短间隔是 500；最右列的 853,000 是达到停止条件所需的平均训练序列数，不是间隔，更不是测试集长度。这里的成功来自受控合成任务，不能直接推成能读懂一千词的真实篇章。

## 回到今天的 LSTM

[1997 年图 1](https://people.idsia.ch/~juergen/lstm1997-2024head.pdf#page=7)只标输入门和输出门。后来 [Gers、Schmidhuber 与 Cummins 的研究](https://pubmed.ncbi.nlm.nih.gov/11032042/)才专门引入遗忘门，允许主动削弱旧状态。读[课程里的现代 LSTM 实验](../../recurrent-training.md)时，先检查旧状态前面是否多了一个可学习的系数。

<details markdown="block">
<summary>自测：原始单元连续两次把输出门关掉，会发生什么？</summary>

只能确定这两次对外输出约为零。内部状态是否改变，要看输入门与候选写入量。若后者相乘为零，状态不变；若继续写入，状态仍会累加。

</details>

[返回经典论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
