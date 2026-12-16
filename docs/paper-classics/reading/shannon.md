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

**一条通知只有“照常”和“改期”两种结果。约定用 0 和 1 来发，每次明明得发一位。为什么论文里的公式偏说，平均只要约 0.811 比特？那少掉的 0.189 位到底省在哪里？**

别急着背公式。假设讲座每周举行，四次里平均有三次照常、一次改期。先把自己放在收信人的位置：一条消息能告诉你多少新东西？再换到发信人那一端：怎样把这点差别兑现成更短的电码？

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 跟着一则通知读离散信源</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));gap:.5rem;margin:.6rem 0;"><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">① 图 1 · 传什么</strong>把“是否改期”和“闪了几次灯”拆开。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">② 图 6、7 · 量什么</strong>一次改期带来 2 比特，平均每次却不到 1 比特。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">③ 定理 9 · 怎么省</strong>两周一起编，16 组平均可以少发 5 位。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">④ §3、§7 · 看过上文呢</strong>同样的词频，下一词可以难猜，也可以完全确定。</div></div>
</figure>

## 图 1：先把消息和信号分开 { #channel }

[导言与图 1 · PDF 第 1–2 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=2)

同学负责把讲座通知从楼这头发到楼那头。约定在固定时段看灯，亮一次代表照常，亮两次代表改期。天一冷，玻璃起了雾。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 一则通知走过哪些环节？</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">① 信源与编码</span><span>从“照常、改期”中选一项，编码为一次或两次闪光。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">② 信道与噪声</span><span>雾遮住第二次闪光。发送了两次，接收端只观察到一次。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">③ 接收与还原</span><span>接收端按约定译成“照常”。信号受损导致消息还原错误。</span></div></div>
<figcaption>对照原图 1，分别找出信源、发射器、信道、接收器、目的地和噪声源。此处是教学类比，不是原图。</figcaption>
</figure>

如果问题出在雾上，多发几遍可能有用；如果每次讲座都照常，双方事先知道这个规律，哪怕灯完全不亮，收信人也能猜对。**前一个困难来自信道，后一个规律来自信源。** 本页先把雾去掉，只研究消息本身留下了多少选择。在后面的编码例子中改用等时长的 0、1，成本就按发了几位来算。

“改期”可能让人错过一场重要的报告。对 Shannon 的通信问题来说，决定信息量的却是事先有多难料到它，后果严重与否不在这个量的定义里。

## §6：为什么选对数，还得乘一次概率？ { #entropy }

[图 6 · 拆开一次选择 · PDF 第 10 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=10) · [定理 2、图 7 · PDF 第 11 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=11)

先拿一件能直观数出来的事作尺子。掷公平硬币，猜中一次的概率是 $1/2$，猜中连续两次指定结果的概率是 $1/4$。概率相乘，知道的两次结果却应该各算一份，信息量相加。对数恰好能把乘法变成加法。用 2 作底，再加负号，概率越小，数值越大。于是概率为 $p$ 的一个具体结果带来的自信息写成 $I=-\log_2 p$。

回到通知。**刚刚收到“改期”**，答案是 $-\log_2(1/4)=2$ 比特。这是一个已经发生的结果。**下周通知还没来**，问平均能得到多少信息，就不能把每种结果当作同样常见。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 每个结果分别贡献多少？</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">照常 · 概率 0.75</span><span>信息量约 0.415 比特。乘以出现概率，贡献约 0.311 比特。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">改期 · 概率 0.25</span><span>信息量为 2 比特。乘以出现概率，贡献 0.500 比特。</span></div></div>
<figcaption>两项相加得 0.811 比特／次。数值为四舍五入的教学算例。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">一个乘号里的两份工作</div>

把某个结果标成 $i$，它的概率为 $p_i$。括号里是遇上它一次得到多少信息，括号外是长期来看有多大比例的机会遇上它。这里的 $X$ 指一次通知的结果。

$$
H(X)=\sum_i p_i\bigl(-\log_2 p_i\bigr)
$$

$$
H(X)=\tfrac34 \times 0.415\ldots+\tfrac14\times 2\approx0.811
$$

只把两项相加会得到约 2.415；再除以 2 也不对，那相当于照常和改期各占一半，却还沿用原来的惊讶程度。

</div>

**现在回去看图 6。** 这张图比二元熵曲线更能说明作者为什么这样定义平均。原图的三个终点概率是 $1/2,1/3,1/6$。可以一次报告终点，也可以先问“是第一个吗”，只有走到“否”的那一半才需要在后两项间继续选。第二问的条件概率要重新算，分别是 $(1/3)/(1/2)=2/3$ 和 $1/3$。

第一问贡献 1 比特，第二问自身的熵约为 0.918 比特，**只有一半的机会问到**。总计 $1+0.5\times0.918\approx1.459$ 比特，与直接按三个终点计算一致。再加上概率连续变化时量值也连续、等可能选项越多不确定性越大，定理 2 才给出这个形式，差一个决定单位的正常数。硬币的例子只是直觉，不能代替这些条件。

看图 7 时，沿横轴把改期概率从 0 拖到 1。最难猜的是中间，不是最右边。肯定改期和肯定照常一样，都没有悬念。两个端点都按极限约定 $0\log_2 0=0$。

## §9：造一张真的能少发几位的码表 { #coding }

[无噪信道的基本定理 · 定理 9 · PDF 第 16 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=16)

假设各周结果相互独立，概率一直不变。收信人可以等两周才收一次汇总。把“照常”缩写成“常”，“改期”缩写成“改”。两周都照常的概率是 $3/4\times3/4=9/16$，其余三行也这样相乘。下表是课上另造的码，不是论文原表。

| 结果 | 概率 | 单发 | 合发 |
|:--|--:|:--:|:--:|
| 常常 | 9/16 | 00 | 0 |
| 常改 | 3/16 | 01 | 10 |
| 改常 | 3/16 | 10 | 110 |
| 改改 | 1/16 | 11 | 111 |

为什么接收端不会断错？从左读，收到 0 就结束这一组；读到 1 再看一位，10 也结束；读到 11 必须看第三位。没有一个完整码字是另一个的开头。试把 **010110** 拆开：只能是 **0 / 10 / 110**，还原成“常常、常改、改常”。

假如 16 组恰好按上表比例出现，逐周发要 32 位；合起来发要 $9\times1+3\times2+3\times3+1\times3=27$ 位。把 27 除以 **32 次通知**，得每次 0.84375 位。这就是“小数位”出现的地方：短的码字用得多，长的用得少，平均数可以不是整数。

<details><summary>换一个条件：四组结果等可能，这张码表还合算吗？</summary><p>不合算。四个码字长度平均为 (1+2+3+3)/4 = 2.25 位／组，比逐周发的 2 位还多。码表要和信源匹配。上例里能省位的代价还包括等待两周，不适合发送必须立刻知道的临时通知。</p></details>

0.84375 还没到 0.811。定理 9 讨论在无噪信道上高效编码的极限：信道每秒能传 $C$ 比特，信源每符号产生 $H>0$ 比特，平均发送速率可以任意逼近 $C/H$ 个符号／秒，但不能越过。这里的两周编码只示范了一种可行改进，既没证明定理，也不保证任意加长分组都会自动变好。

## §3：同样的词频，为什么生成的句子不一样？ { #approximations }

[逐次近似的六组英文样本 · PDF 第 7–8 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=7)

原文先改字母的抽取概率，再让前面的字母影响下一个字母，后来又换成按词抽取。请对照样本看：哪一步出现了像英语的短搭配？又在哪一步会看到局部像话、整段却接不上的停顿？作者在第 8 页讲了借助书页来取样的方法。

我们也做一次，只用通知里的词。假设十条通知里九条是“讲座 照常 举行”，一条是“讲座 改期 举行”。忽略句界，先问抽到“改期”的概率。按全体词次，30 个词里有 1 个，概率 $1/30$。换成“刚读完‘讲座’，下一词是‘改期’的概率呢”，只在 10 个“讲座”后面数，答案变成 $1/10$。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 换一个分母，生成方式随之改变</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));gap:.5rem;margin:.6rem 0;"><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">只按词频抽</strong>“讲座”占 10/30，“举行”也占 10/30。抽过“讲座”再抽到“讲座”依然可能。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">以前词作条件</strong>“讲座”后的 10 个位置，9 个接“照常”，1 个接“改期”。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">接着生成</strong>刚抽到“改期”，这批材料里它只有 1 次后续，接“举行”。换一批材料未必如此。</div></div>
</figure>

这对应现代二元语言模型的 $P(w_i\mid w_{i-1})$。原文所谓二阶字母近似也只向前看一个字母。这里的十条是另造的语言样本，不沿用前面两周码表的比例。样本中的零频尤其不能当成语法禁令。

## §7：读过上一条，下一条还剩多少悬念？ { #source }

[信源的熵 · PDF 第 13 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=13) · [定理 5、6 · PDF 第 14 页](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=14)

让两台机器都长期发出一半“照常”、一半“改期”。甲逐条独立抛公平硬币。乙只在第一条抛一次，以后严格交替。只查词频，二者没有差别。要分出高下，遮住下一条，只给你看上一条。

| 已知上一条 | 甲：下一条改期的概率 | 乙：下一条改期的概率 |
|:--|:--:|:--:|
| 照常 | 1/2 | 1 |
| 改期 | 1/2 | 0 |

乙无论从哪一行出发，下一条的条件熵都是 0。若长度预先约定，乙发 $n$ 条只有两种整串可能，一共只需交代开头的 1 比特，平均每条 $1/n$ 比特。甲则仍需平均每条 1 比特。读定理 5、6 时留意作者怎样从两头逼近同一问题：**一头算整段的熵再除以长度，另一头把过去交给你，看下一个符号还剩多少不确定性。**

<details><summary>自测：如果“改期”概率只有 1/8，它这一次的信息量是 3 比特，平均熵也会有 3 比特吗？</summary><p>不会。另一项概率是 7/8，平均熵约为 0.544 比特。二选一的平均熵最多 1 比特，罕见结果自身的信息量却可以大于 1 比特。</p></details>

## 延伸阅读 { #further }

- [Christopher Olah：Visual Information Theory](https://colah.github.io/posts/2015-09-Visual-Information/)。看他怎样把概率、码长和平均成本画在一起，再试着解释上表为什么让“常常”占去最短的码字。
- [第 6 讲：信息论](../../06-information-theory.md) · [第 7 讲：统计语言模型](../../07-ngram-language-model.md)。前者复习对数与条件熵，后者接着追问看多少上文才够。

## 出处与范围 { #credits }

Claude E. Shannon（1948），*A Mathematical Theory of Communication*，第 27 卷，379–423、623–656 页。[7 月原刊](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) · [10 月续篇](https://doi.org/10.1002/j.1538-7305.1948.tb00917.x) · [带勘误的重印本](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)。本页按重印本 PDF 页码定位，聚焦离散信源，不涵盖原论文全部连续信道理论。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
