---
hide:
  - navigation
search:
  boost: 0.4
---

# IBM 翻译模型：没有词对词标注，词典从哪里来？

<span class="classic-study-marker" hidden></span>

**只知道两句话互为译文，能不能学到其中哪些词互相对应？**

<div class="paper-intro" markdown="block">

Peter F. Brown, Stephen A. Della Pietra, Vincent J. Della Pietra & Robert L. Mercer (1993). *Computational Linguistics*, 19(2), 263–311. [*The Mathematics of Statistical Machine Translation: Parameter Estimation*](https://aclanthology.org/J93-2003/).

[阅读英文原文 PDF](https://aclanthology.org/J93-2003.pdf) · 节选对读：从翻译方向、隐含对齐到模型 1–5 与训练结果。选录 4 幅图、1 个表和式（5），完整推导与附录见原文。

</div>

## 1　要把法语译成英语，为什么先算反方向？

<div class="cl-parallel-pair" id="ibm-mt-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=2">原文节选 · §2 · PDF 第 2 页</a></p>

Given a French string $f$, the job of our translation system is to find the string $e$ that the native speaker had in mind when he produced $f$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

给定一个法语串 $f$，翻译系统的任务是找出说话者说出 $f$ 时心中所想的那个英语串 $e$。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先把作者的设想当作一个猜谜游戏。你只听到法语，想反推说话者心中的英语。设两个候选的流畅程度不同，与眼前法语的对应程度也不同。该信哪一个？

$$
P(e\mid f)=\frac{P(e)P(f\mid e)}{P(f)}.
$$

这是原文式（1）。$P(e)$ 问英语本身有多常见，$P(f\mid e)$ 问假如英语是这句，出现眼前法语的概率有多大。对同一个 $f$，分母不随候选改变，比较分子即可。下面是教学假数：

| 英语候选 | $P(e)$ | $P(f\mid e)$ | 乘积 |
| --- | ---: | ---: | ---: |
| 甲 | 0.1 | 0.8 | 0.08 |
| 乙 | 0.4 | 0.3 | 0.12 |

只按第二个因子选甲，合起来却选乙。本文花最多笔墨估计的是第二个因子。记住这个方向，下面的图才不会看反。

</div>

## 2　句子配成对了，词却没有

<div class="cl-parallel-pair" id="ibm-mt-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=4">原文节选 · §3 · PDF 第 4 页</a></p>

In Figure 1 each French word is connected to exactly one English word, but more general alignments are possible and may be appropriate for some translations.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 1 中，每个法语词都恰好连到一个英语词。不过，对齐还可以有更一般的形式，有些译文用这些形式来表示或许更恰当。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=5">论文原件 · 图 1 · PDF 第 5 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 1原件" markdown="block">

![英语 implemented 同时连到法语 mis、en、application](../../assets/images/paper-originals/ibm-mt/fig1.webp)

</div>

<figcaption>从下往上读，每个法语词只有一条线；从上往下读，一个英语词可以有多条线，也可以没有。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=5">论文原件 · 图 3 · PDF 第 5 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 3原件" markdown="block">

![英语四个词与法语两个词以词组为单位相连](../../assets/images/paper-originals/ibm-mt/fig3.webp)

</div>

<figcaption>把没有钱译成贫困潦倒时，整组对应自然，硬把每个词拆开配对反而困难。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

图 1 的 *implemented* 对应三个词，而 *And* 没有法语对应词。这不妨碍我们给第 $j$ 个法语词记一个整数 $a_j$，表示它连到英语第几个词。图 3 的交汇线却提醒我们：一个整数不够描述所有真实翻译关系。

两句话是语料库给的，线是模型猜的。用 $a$ 记整套连线。要算这句法语出现的概率，不能只认最像的那张图，得把所有能生成它的连线方案都算进去：

$$
P(f\mid e)=\sum_a P(f,a\mid e).
$$

“求和”用于算整句概率；“选最高的一项”用于画出一张最可能的对齐图。两种任务不能混用。

</div>

## 3　模型 1：把一次出现拆成几份证据

<div class="cl-parallel-pair" id="ibm-mt-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=8">原文节选 · §4.1 · PDF 第 8 页</a></p>

The joint likelihood of a French string and an alignment given an English string is

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

给定英语串时，法语串与一种对齐方案的联合似然为：

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=8">论文原件 · 式（5） · PDF 第 8 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="式（5）原件" markdown="block">

![联合似然等于长度因子乘均匀对齐概率，再乘各词的翻译概率](../../assets/images/paper-originals/ibm-mt/eq5.webp)

</div>

<figcaption>式中的小写 l 是英语词数，m 是法语词数。多出来的 1 留给空词。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把原式分成三笔：

$$
P(f,a\mid e)=\epsilon\,\frac{1}{(l+1)^m}
\prod_{j=1}^m t(f_j\mid e_{a_j}).
$$

先处理长度（$\epsilon$），再给每种连法相同的先验权重，最后把每条线上查到的词典概率相乘。英语端还设了一个空词 $e_0$，接住那些不容易找到英语对应物的法语词。两个英语实词、两个法语词，就有 $3^2=9$ 种连法。

**自己算一轮 EM。** 用 *the cat* 和 *le chat*，为便于手算，假定法语词表只有这两个词。下表每一行是一份法语分布，横向加起来是 1。

| 英语来源 | 生成 le | 生成 chat |
| --- | ---: | ---: |
| 空词 | 0.9 | 0.1 |
| the | 0.9 | 0.1 |
| cat | 0.2 | 0.8 |

**E 步：已看到 chat，反过来问它更可能来自哪一行。** 三个位置的先验相同，按列把 $0.1,0.1,0.8$ 除以它们的和 1。于是 *chat* 给 *cat* 记 0.8 次，给另外两行各记 0.1 次。再看 *le*，这一列和是 2，分成 $0.45,0.45,0.10$ 次。两个法语词合计仍是两次，没凭空增加数据。

**M 步：只收集 cat 这一行。** 它分到了 0.1 次 *le*、0.8 次 *chat*。若训练集只有这一个句对，新词典给出的 $t(\mathrm{chat}\mid\mathrm{cat})=0.8/(0.1+0.8)\approx0.889$。刚才按列分功劳，现在按行重估词典，分母换了方向。

如果一开始把 *the* 和 *cat* 两行设得完全一样，只反复看这一对句子，两个词始终分不出高下。需要更多句对，让 *cat* 和别的词搭配出现。

</div>

## 4　模型 2–5：连到哪里、产生几个词、怎么排列

<div class="cl-parallel-pair" id="ibm-mt-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=11">原文节选 · §4.2 · PDF 第 11 页</a></p>

In Model 1, we take no cognizance of where words appear in either string. The first word in the French string is just as likely to be connected to a word at the end of the English string as to one at the beginning.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

模型 1 不考虑词在两个串中出现的位置。法语串的头一个词，连向英语串末尾的词与连向开头的词，先验机会相同。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

模型 2 把 $1/(l+1)$ 换成 $a(i\mid j,m,l)$：已知两个句长、法语位置 $j$，英语位置 $i$ 有多可能？此时两次出现的同一个词不一定平分证据。

模型 3 调转了画线顺序。先让每个英语词决定要生出几个法语词，称为**繁衍数**（fertility），再选词、排位置。看图 4：两边的 *cheap* 都生成两个词，排列前的顺序却不同。

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=14">论文原件 · 图 4 · PDF 第 14 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 4原件" markdown="block">

![cheap 派生 bon 和 marché，两个中间顺序得到同一对齐](../../assets/images/paper-originals/ibm-mt/fig4.webp)

</div>

<figcaption>只看最上层和最下层，你分不出走的是哪条生成路径。因此给对齐算概率时，还要合并得到它的不同中间过程。</figcaption>
</figure>

<div class="cl-parallel-pair" id="ibm-mt-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=17">原文节选 · §4.5 · PDF 第 17 页</a></p>

Because the distortion probabilities for assigning positions to later words do not depend on the positions assigned to earlier words, Model 3 wastes some of its probability on what we might call generalized strings, i.e., strings that have some positions with several words and others with none.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

给后面的词分配位置时，模型 3 的调序概率不考虑前面的词已占了哪些位置。因此，部分概率浪费在了可称为“广义串”的对象上：有些位置堆着好几个词，另一些位置却空着。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

假设两个词各自独立地在两个位置中抛硬币选一个。四种结果是（1,1）、（1,2）、（2,1）、（2,2）。头尾两种都撞车，合法词串只能分到一半概率。这是为解释 *deficiency* 自设的例子，不是论文测出的比例。

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=18">原文节选 · §4.6 · PDF 第 18 页</a></p>

The distortion probabilities of Model 3 do not account well for this tendency of phrases to move around as units. Movement of a long phrase will be much less likely than movement of a short phrase because each word must be moved independently.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

短语往往作为一个整体移动，模型 3 的调序概率没有很好地反映这一点。每个词都得独立移动，因而移动长短语的概率会比移动短短语小得多。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

模型 4 利用相对位置。一个词组开头的词先找参照点，组内其余词再相对前面的词定位。长距离移动的代价不必由组内每个词各付一次。然而，知道该往哪儿走，还不代表落脚处是空的。

</div>

<div class="cl-parallel-pair" id="ibm-mt-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=19">原文节选 · §4.7 · PDF 第 19 页</a></p>

Models 3 and 4 are both deficient. In Model 4, not only can several words lie on top of one another, but words can be placed before the first position or beyond the last position in the French string. We remove this deficiency in Model 5.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

模型 3 和模型 4 都存在概率缺损。模型 4 中，几个词不但可能叠在一起，甚至可能排在法语串首位以前或末位以后。我们在模型 5 中消除了这种缺损。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

模型 5 排下一个词时要数还剩哪些空位。回到两词两格：第一词一旦落在 1，第二词就只能落在 2。“消除缺损”保证了落位合法，不能保证选中的译词正确。

</div>

## 5　表 1 的困惑度突然升高，训练失败了吗？

<div class="cl-parallel-pair" id="ibm-mt-pair-8" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2003.pdf#page=21">原文节选 · 训练迭代 · PDF 第 21 页</a></p>

At each iteration, we compute the probabilities of the various alignments of each translation using one model, and collect counts using a second (possibly different) model.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

每轮迭代都用一个模型计算各个句对的不同对齐方案的概率，再按第二个模型所需的方式收集计数。这两个模型可以不同。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=21">论文原件 · 表 1 · PDF 第 21 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 1原件" markdown="block">

![第七轮的困惑度为 45.15，第八轮为 124.28，输入模型从 2 变为 3](../../assets/images/paper-originals/ibm-mt/table1.webp)

</div>

<figcaption>沿着 In 一列往下读：第 7 轮和第 8 轮所用的概率模型并不相同。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

作者在[表后说明](https://aclanthology.org/J93-2003.pdf#page=22)，模型 3 给不少非法对象分配了概率，留给合法语句的自然变少。第 7、8 轮的数值不能当成同一模型连续训练时损失突然恶化的证据。再换一种检查办法：追踪同一个句对上的线。

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/J93-2003.pdf#page=23">论文原件 · 图 5 · PDF 第 23 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 5原件" markdown="block">

![同一法英句对在第 1、6、7、12 轮后的最优对齐](../../assets/images/paper-originals/ibm-mt/fig5.webp)

</div>

<figcaption>每组先列带编号的法语词，再列四次英语对齐结果。英语词后的括号写它连到的法语编号。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

第一组末行，*nodding* 后面从（5,7）扩成（4,5,6,7），终于覆盖整个 *faire signe que oui*。但远距离的 *Il* 与 *he* 却从第一行的连对变成后来错连到 *It*。位置偏好能帮助一处，也能损害另一处。论文自己的反例比“模型越来越好”更能说明新增假设付出的代价。

</div>

<details><summary>自测：英语有 3 个词，法语有 2 个词。模型 1 允许几种对齐？两个法语词能否都指向空词？</summary><p>加上空词，每个法语词各有 4 个可选位置，合计 16 种。两词都指向空词也是其中一种。不要把给定对齐的先验权重 1/16 当成看过词以后它的后验概率。</p></details>

**来源与许可**　Peter F. Brown, Stephen A. Della Pietra, Vincent J. Della Pietra & Robert L. Mercer (1993). *Computational Linguistics*, 19(2), 263–311. [*The Mathematics of Statistical Machine Translation: Parameter Estimation*](https://aclanthology.org/J93-2003/). [论文原件](https://aclanthology.org/J93-2003.pdf) © 1993 Association for Computational Linguistics。依 [ACL 许可说明](https://aclanthology.org/faq/copyright/)，本页所选英文、原图表、公式及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业性使用、相同方式共享，不适用仓库的 MIT 许可。英文按原版校正扫描识别及断行，图表裁自原页，中文为课程译注，并非作者或 ACL 的官方译本。

[返回 20 篇经典论文](../index.md)
