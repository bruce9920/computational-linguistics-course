---
hide:
  - navigation
search:
  boost: 0.4
---

# 条件随机场：明明有新证据，为什么两条路还是各占一半？

<span class="classic-study-marker" hidden></span>

**读到第二个字母，已经能分辨 rib 和 rob，模型为什么还可能不改主意？**

<div class="paper-intro" markdown="block">

John Lafferty, Andrew McCallum & Fernando Pereira (2001). *ICML 2001*, 282–289. [*Conditional Random Fields: Probabilistic Models for Segmenting and Labeling Sequence Data*](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download).

[阅读英文原文 PDF](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download) · 原文导读：按原文图 1–4 定位。下文为课程独立讲解、示意图和算例，不是论文译稿；完整图表与推导请对照宾夕法尼亚大学存档。

</div>

## 1　先找出被分母抵消的证据

[对照原文：§2 · 图 1，标签偏置 · PDF 第 2 页](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download#page=2)

作者在第 2 节设计了一个极短的辨词问题。输入是 *r i b*，两条候选路径分别认作 *rib* 和 *rob*。第一个字母 r 两者都有；第二个字母 i 本来能把二者分开。现在假定模型走上岔路后，每个中间状态只有一个出口。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程示意 · 同一组权重，两种分母</div>

把原文的困难换成下面这幅教学示意图。为了单独观察第二步，用相同的初始权重，假设 i 给上路的匹配权重为 9，给下路的只有 1。末步没有偏好。

| 候选路径 | 读 r：分岔 | 读 i：只有一个出口 | 读 b：抵达 |
| --- | --- | --- | --- |
| 上路 | 起点 → A，权重 1 | A → B，权重 **9** | B → 终点，权重 1 |
| 下路 | 起点 → C，权重 1 | C → D，权重 **1** | D → 终点，权重 1 |

数字是课堂假设的**正权重**，还不是概率。先按最大熵马尔可夫模型（MEMM）的办法，每个状态只在自己的出口之间分配概率。

- 还在起点时有两个出口：上路得 $1/(1+1)=1/2$，下路也一样。
- 到达 A 后只有一个出口，上路走下一步的概率是 $9/9=1$。到达 C 后也只有一个出口，下路是 $1/1=1$。
- 两条完整路径各拿到 $1/2\times1\times1=1/2$。把 9 改成 900 也无济于事。

第二步不是没有看到 i，而是 **9 同时出现在分子和分母里，约掉了**。原文把这一现象放在标签偏置问题下讨论。单出口是最直观的极端；不能由此推断每个 MEMM 都无法使用后文信息。若起点特征已读到第二个字母，第一次分岔就可能不再对半。

</div>

## 2　从选下一个标签，到比较整条路径

[对照原文：§3 · 条件随机场的定义 · PDF 第 3 页](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download#page=3)

[对照原文：图 2 · HMM、MEMM 和链式 CRF · PDF 第 4 页](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download#page=4)

读原图 2 时，先区分观察到的字词 $x$ 和要猜的标签 $y$。隐马尔可夫模型（HMM）为观察和标签建立联合分布；MEMM 在给定观察后，逐步给下一个状态分配概率；线性链条件随机场（CRF）也给定观察，却让整条标签序列一起竞争。一般的 CRF 不限于链，本页只推这个特例。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把每一步正权重写成 $\psi_i$。对每条路径先连乘，直到最后，才除以所有允许路径的权重之和：

$$
P(y\mid x)=\frac{\prod_{i=1}^T\psi_i(y_{i-1},y_i,x)}
{Z(x)},\qquad
Z(x)=\sum_{y'}\prod_{i=1}^T\psi_i(y'_{i-1},y'_i,x).
$$

$T$ 是序列长度，$y_0$ 是固定起点，$y'$ 表示另一种候选标注。这里把终点权重设为 1。上路整条权重 $1\times9\times1=9$，下路为 1，共用的分母 $Z(x)=10$。所以两条路径的概率分别为 **0.9 和 0.1**。这次 9 和另一条路的 1 直接竞争。

这些权重从哪里来？用一个常见的等价写法，把词和标签、相邻标签等特征合并：

$$
\psi_i(a,b,x)=\exp\left(\sum_k\lambda_k f_k(a,b,x,i)\right).
$$

$a,b$ 是前后标签。特征 $f_k$ 可以问“当前词是否以 -ing 结尾且当前标签是动词”，也可以问“上一个标签是限定词，当前标签是名词吗”。若某条边只亮起一个权重为 $\ln9$ 的特征，就得到 $\exp(\ln9)=9$。特征可以看整句输入；这里相邻的限制针对标签之间的依赖。

</div>

## 3　分母里有成千上万条路，真要一条条数吗？

[对照原文：§4 · 参数估计和前向递推 · PDF 第 4 页](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download#page=4)

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

假如每个位置有两种标签，长度 20 就有 $2^{20}$ 条路径。关键是：两段历史只要到达同一个标签，在这条一阶链中，后续用的转移权重就相同，不必各算一遍。

设 $\alpha_i(b)$ 为读到位置 $i$、以标签 $b$ 收尾的所有前缀的**权重和**，不是概率。把原文矩阵乘法拆成一列：

$$
\alpha_i(b)=\sum_a \alpha_{i-1}(a)\psi_i(a,b,x).
$$

换一个小例子。第一个词走到名词 N 的权重为 2，走到动词 V 的权重为 1。第二个词的四个转移权重如下。

| 从哪里来 | 到 N | 到 V |
| --- | ---: | ---: |
| N | 1 | 3 |
| V | 2 | 1 |

走到 N 的总权重 $2\times1+1\times2=4$；走到 V 的总权重 $2\times3+1\times1=7$。所以 $Z=4+7=11$。四条路径 NN、NV、VN、VV 分别重 2、6、2、1，加起来也正好是 11。

现在能区分三个不同问题了。**最可能的整条路径**是 NV，概率为 $6/11$；**最后一个标签是 V** 的概率为 $7/11$，因为 VV 也贡献了 1；**模型的分母**则为 11。求最佳路径用最大值并记录来路，求分母用加法，不能把两个算法混用。

</div>

训练时，若人工标注是 NV，对数似然就是 $\log 6-\log 11$。增大某条边的权重，既可能提高正确路径的分子，也会改变其他路径和分母。对于完全观测的标注，一项权重的对数似然梯度等于“标注路径的特征计数减去模型给所有路径加权后的期望计数”。前向与后向递推合用，就能求出一条边在所有路径中占的概率。作者据此构造参数估计方法，详见[原文第 5 页](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download#page=5)。

## 4　模型和特征，谁贡献了改进？

[对照原文：§5.1–5.2 · 图 3，合成数据 · PDF 第 6 页](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download#page=6)

图 3 把几种模型在同一份合成数据上的错误率两两比较。横纵坐标分别属于不同模型。读一个点，先判断哪个坐标小，再问数据生成过程是否符合模型假设。此前的两条路解释了一个机制，并不能预言所有真实语料上的胜负。

[对照原文：§5.3 · 图 4，Penn Treebank 词性标注 · PDF 第 7 页](https://repository.upenn.edu/bitstreams/4905e2c0-e9d5-4961-804b-973de8bdfc7c/download#page=7)

<div class="paper-lesson" markdown="block">

<div class="lesson-label">读图练习 · 一次只改一个条件</div>

这次任务有 45 个词性标签，论文图 4 使用一半语料训练一阶模型。下列数字是**逐词错误率**，越低越好。未登录词是训练中没出现过的词，在测试中占 5.45%。先用三个受控比较读图：

1. **固定基本特征，换模型。** MEMM 总错误率 6.37%，CRF 为 5.55%，降低 0.82 个百分点。
2. **固定 CRF，加入拼写特征。** 数字开头、大写、连字符、词尾等让未登录词错误率从 48.05% 降到 23.76%，下降 24.29 个百分点。没见过完整词，仍可能见过同一种词尾。
3. **固定扩展特征，再换模型。** MEMM+ 总错误率 4.81%，CRF+ 为 4.27%，相差 0.54 个百分点。若拿普通 MEMM 和 CRF+ 直接比较，就把两种改变混在一起了。

再找一个反例。基础 CRF 的总错误率低于 HMM 的 5.69%，在未登录词上却高于 HMM 的 45.99%。总体和子集可以有不同排序，因为未登录词只占很小一部分。

</div>

<details><summary>自测：如果只把上路中间权重从 9 改成 3，其余条件不变，两种模型分别给上路多少概率？</summary><p>局部归一化仍是 1/2，因为 3/3 仍等于 1。全局归一化变成 3/(3+1)=3/4。若给状态 A 再加一条出口，这个 3/3 的论证就不成立，要重新列出所有合法路径。</p></details>

[返回 20 篇经典论文](../index.md)
