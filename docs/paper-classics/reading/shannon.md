---
hide:
  - navigation
---

# Shannon：怎样量出一句话还有多少不确定性？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*A Mathematical Theory of Communication*

Claude E. Shannon · 1948 · Bell System Technical Journal · [原文 PDF](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf) · [出版记录](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [论文索引](../../paper-library.md)

[直接算一遍：为什么 3∶1 不是 1 比特？](#entropy){ .paper-jump }

<span class="paper-scope">原文定位与中文精讲 · 非逐段译稿。点击各节页码查看原文图表和公式，页内图解及例题由课程编写。</span>

</div>

## 图 1：先把消息和信号分开 { #channel }

[原文定位 · 导言 · Fig. 1 · PDF 第 2 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=2)

同学要通知你讲座是否改期。她可以发“照常”或“改期”，也可以约好亮一次灯表示照常、亮两次表示改期。通知的内容没有变，传递的信号和出错的方式却变了。Shannon 在论文开头把这两层分开了。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 一则通知走过哪些环节？</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">① 信源与编码</span><span>从“照常、改期”中选一项，编码为一次或两次闪光。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">② 信道与噪声</span><span>雾遮住第二次闪光。发送了两次，接收端只观察到一次。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">③ 接收与还原</span><span>接收端按约定译成“照常”。信号受损导致消息还原错误。</span></div></div>
<figcaption>对照原图 1，分别找出信源、发射器、信道、接收器、目的地和噪声源。此处是教学类比，不是原图。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

“改期”对你也许很重要。但若它事先几乎确定，收到它时新增的不确定性消除量反而很小。论文首先处理的是从哪些可能消息中选出了哪一条。它并没有由此证明语义或后果不重要。

</div>

## §3：英文是怎样一步步“长”出来的？ { #approximations }

[原文定位 · §3 · 逐次近似 · PDF 第 7 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=7)

原文把不同条件下生成的英文样本排在一起。先看它们有没有保持字母频率，再看相邻字母的搭配是否开始像英语，最后看换成词作为单位有什么变化。第 8 页说明了怎样借助一本书抽取后续字母。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 把字母换成汉语词，改变观察范围</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">只看词频</span><span>“课、开、会、上”各取一次。打乱次序，“课会开上”也可能被抽中。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">看前一个词</span><span>若记录过“开→会”和“上→课”，生成时便能偏向这些搭配。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">仍缺什么？</span><span>“上课”和“开会”都像真的，并不说明把它们接起来就成了合适的整句。</span></div></div>
<figcaption>这里只演示条件分布改变的效果，并非论文的英文样本，也不是统一采用不放回抽样。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

映射回论文术语：字母的一阶近似能保留单字母频率；二阶近似用前一个字母选择下一个字母。换成现代语言模型的记号，二元模型要估的是 $P(w_i\mid w_{i-1})$，并非只增加一个“更像英语”的评分。

</div>

## §6：一个选项的信息量，和一组选择的熵 { #entropy }

[原文定位 · 定理 2、图 7 · PDF 第 11 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=11)

回到讲座。假设历次通知里“照常”的概率是 3/4，“改期”是 1/4。先问单次事件有多出乎意料，再问长期平均每次获得多少信息。二者不能拿同一个数字回答。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 每个结果分别贡献多少？</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">照常 · 概率 0.75</span><span>信息量约 0.415 比特。乘以出现概率，贡献约 0.311 比特。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">改期 · 概率 0.25</span><span>信息量为 2 比特。乘以出现概率，贡献 0.500 比特。</span></div></div>
<figcaption>两项相加得 0.811 比特／次。数值为四舍五入的教学算例。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

以 2 为底、比例常数取 1。若某结果的概率是 $p$，它的自信息是 $-\log_2 p$。负号很关键：小于 1 的正数取对数后是负数。对各个结果按出现概率加权，得到熵：

$$
H(X)=-\sum_i p_i\log_2 p_i
$$

$$
H(X)=-\tfrac34\log_2\tfrac34-\tfrac14\log_2\tfrac14\approx0.811
$$

沿图 7 的横轴从 0 走到 1，改变的是其中一种结果的概率。中点最难猜，熵为 1 比特；两边的确定情形都无需猜测，熵为 0。这里按极限把 $0\log_2 0$ 视为 0。

</div>

## §7 和 §9：为什么短短一个符号里还有上下文？ { #source }

[原文定位 · §7 · 信源的熵 · PDF 第 13 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=13)

假设通知严格交替，今天照常、下次改期，起始状态等概率随机。单看一个位置，两种结果各占一半；看过前一条，下一条就没有悬念。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

单个位置的边际熵是 1 比特；知道前一条后的条件熵为 0。若序列长度已经约定，整串只需要告诉对方从哪个状态开始，$n$ 条合起来只有 1 比特，平均每条 $1/n$ 比特会趋近 0。这才是把单次选择推进到信源的关键一步。

再读 [§9 的定理 9](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=16)：编码效率的极限针对长序列的平均表现。0.811 比特／次不意味着一条二选一通知可以直接发 0.811 个二进制位。

</div>

<details><summary>自测：如果“改期”概率只有 1/8，它这一次的信息量是 3 比特，平均熵也会有 3 比特吗？</summary><p>不会。另一项概率是 7/8，平均熵约为 0.544 比特。二选一的平均熵最多 1 比特，罕见结果自身的信息量可以大于 1 比特。</p></details>

## 出处与范围 { #credits }

Claude E. Shannon（1948），*A Mathematical Theory of Communication*，第 27 卷，379–423、623–656 页。[7 月原刊](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [10 月续篇](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x) · [带勘误的重印本](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)。本页按重印本 PDF 页码定位，聚焦离散信源，不涵盖原论文全部连续信道理论。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
