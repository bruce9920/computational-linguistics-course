---
hide:
  - navigation
---

# Church：怎样为一句话选出最可能的词性序列？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*A Stochastic Parts Program and Noun Phrase Parser for Unrestricted Text*

Kenneth Ward Church · ANLP 1988 · 136–143 · [原文 PDF](https://aclanthology.org/A88-1019.pdf) · [出版记录](https://aclanthology.org/A88-1019/) · [论文索引](../../paper-library.md)

[先看 I see a bird 的八条路径](#paths){ .paper-jump }

<span class="paper-scope">重点选段中英对读 · 从歧义、动态规划到名词短语与平滑。保留原文词频、候选路径和两张短语边界概率表。非全文翻译。</span>

</div>

## 引言：table 是名词，还是动词？ { #tagging }

[原文定位 · 原刊第 136 页 · PDF 第 1 页](https://aclanthology.org/A88-1019.pdf#page=1)

<div class="cl-parallel-pair" id="pair-1">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文节选</p>
<p>It is well-known that part of speech depends on context. The word “table,” for example, can be a verb in some contexts (e.g., “He will table the motion”) and a noun in others (e.g., “The table is ready”). A program has been written which tags each word in an input sentence with the most likely part of speech. The program produces the following output for the two “table” sentences just mentioned:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>众所周知，词性取决于上下文。例如，table 在某些语境中是动词（如 He will table the motion），在另一些语境中则是名词（如 The table is ready）。我们编写了一个程序，为输入句子里的每个词标出最可能的词性。对刚才这两个含有 table 的句子，程序的输出如下：</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-2">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文节选</p>
<p>He/PPS will/MD table/VB the/AT motion/NN ./.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>他／主语代词　将／情态动词　搁置／动词原形　该／冠词　动议／名词　。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-3">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文节选</p>
<p>The/AT table/NN is/BEZ ready/JJ ./.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>这张／冠词　桌子／名词　已是／系动词　备妥的／形容词　。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

标记跟在英文词后面，中文栏是逐词释义，不把英语标签硬套作汉语词类。第一句按美式用法译作“他将搁置该动议”，第二句可通顺地译作“桌子已经摆好了”。如果词典只给 table 留一个固定标签，二者必错其一。

</div>

<div class="cl-parallel-pair" id="pair-4">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文节选</p>
<p>The program uses a linear time dynamic programming algorithm to find an assignment of parts of speech to words that optimizes the product of (a) lexical probabilities (probability of observing part of speech i given word j), and (b) contextual probabilities (probability of observing part of speech i given k previous parts of speech). Probability estimates were obtained by training on the Tagged Brown Corpus [Francis and Kucera], a corpus of approximately 1,000,000 words with part of speech tags assigned laboriously by hand over many years.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>程序采用线性时间的动态规划算法，寻找一套词性指派，使两类概率的乘积最大：（a）词汇概率，即给定词 j 时观察到词性 i 的概率；（b）上下文概率，即给定前面 k 个词性时观察到词性 i 的概率。概率估计来自带标注的 Brown 语料库［Francis 和 Kucera］。这个语料库约有一百万词，由人们花费多年心血人工标注。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

记下这里的 previous。到 §3，作者从句尾往句首搜索，例子计算的是给定右侧两个标签的条件概率。读下面的数表时要跟随实际计数方向，不能把“之前处理过的标签”一律理解为“印在左边的标签”。

</div>

## §1–2：低概率，不等于句法上被禁止 { #rules }

[原文定位 · 原刊第 138 页 · PDF 第 3 页](https://aclanthology.org/A88-1019.pdf#page=3)

<div class="cl-parallel-pair" id="pair-5">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=3">PDF 第 3 页</a> · 英文原文节选</p>
<p>In addition, the proposed stochastic approach can naturally take advantage of lexical probabilities in a way that is not easy to capture with parsers that do not make use of frequency information. Consider, for example, the word “see,” which is almost always a verb, but does have an archaic nominal usage as in “the Holy See.” For practical purposes, “see” should not be considered noun/verb ambiguous in the same sense as truly ambiguous words like “program,” “house” and “wind”; the nominal usage of “see” is possible, but not likely.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>此外，本文的统计方法可以很自然地利用词汇概率，不用频次信息的分析器则很难做到这一点。以 see 为例，它几乎总是动词，但也确有古老的名词用法，如 the Holy See。就实际处理而言，不宜把 see 与 program、house、wind 这些真正有歧义的词同等地视为名动两可；把 see 当作名词是可能的，只是概率不大。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

此处是词典层面的可能性。下一节小写 see 的语料表却只有 VB（动词）和 UH（感叹词）。不要为了让例子看起来顺口，把表中的 UH 偷换成 NN（名词）。理论上可有的词性和一份有限语料实际见到的词性不同。

</div>

## §3：给定词，和给定上下文，分别怎么算？ { #lexical }

[原文定位 · 原刊第 139 页左栏 · PDF 第 4 页](https://aclanthology.org/A88-1019.pdf#page=4)

<div class="cl-parallel-pair" id="pair-6">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文节选</p>
<p>Consider once again the sentence, “I see a bird.” The problem is to find an assignment of parts of speech to words that optimizes both lexical and contextual probabilities, both of which are estimated from the Tagged Brown Corpus. The lexical probabilities are estimated from the following frequencies:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>再看 I see a bird（我看见一只鸟）。问题是给这些词指派词性，让词汇概率与上下文概率共同达到最优。两者都从带标注的 Brown 语料库估计。词汇概率依据以下频数估计：</p>
</div>
</div>

<figure class="paper-original" id="original-words">
<div class="source-label"><strong>论文原件 · 四个词的词性计数</strong><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="四个词的词性计数，宽图可横滑">
<img src="../../../assets/images/paper-originals/church/words.webp" width="654" height="249" alt="四个词的词性计数。I 作代词 5,837 次，作专名 1 次。这里 NP 是专名标签，并不表示名词短语。">
</div>
<figcaption><b>中文阅读提示：</b>I 作代词 5,837 次，作专名 1 次。这里 NP 是专名标签，并不表示名词短语。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-7">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文节选</p>
<p>The lexical probabilities are estimated in the obvious way. For example, the probability that “I” is a pronoun, Prob(PPSS|“I”), is estimated as the freq(PPSS | “I”)/freq(“I”) or 5837/5838. The probability that “see” is a verb is estimated to be 771/772. The other lexical probability estimates follow the same pattern.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>词汇概率的估计方法很直接。比如 I 是代词的概率 Prob(PPSS | “I”)，用 I 被标作 PPSS 的次数除以 I 出现的次数，即 5837/5838。see 是动词的概率估计为 771/772。其他词汇概率同理。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-8">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文节选</p>
<p>The contextual probability, the probability of observing part of speech X given the following two parts of speech Y and Z, is estimated by dividing the trigram frequency XYZ by the bigram frequency YZ. Thus, for example, the probability of observing a verb before an article and a noun is estimated to be the ratio of the freq(VB, AT, NN) over the freq(AT, NN) or 3412/53091 = 0.064. The probability of observing a noun in the same context is estimated as the ratio of freq(NN, AT, NN) over 53091 or 629/53091 = 0.01. The other contextual probability estimates follow the same pattern.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>上下文概率，指已知后面两个词性为 Y、Z 时观察到词性 X 的概率。用三元组 XYZ 的频数除以二元组 YZ 的频数来估计。例如，冠词和名词之前出现动词的概率，估为 freq(VB, AT, NN) 与 freq(AT, NN) 之比，即 3412/53091 = 0.064。同样语境下出现名词的概率估为 freq(NN, AT, NN) 除以 53091，即 629/53091 = 0.01。其他上下文概率同理。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先捂住原表右半边，单看当前词，得到 $P(\mathrm{VB}\mid\text{see})=771/772$。再看右侧词性的组合，不看当前词是谁，得到：

$$
P(\mathrm{VB}\mid\mathrm{AT},\mathrm{NN})=\frac{3412}{53091}\approx0.0643
$$

两项相乘约为 0.0642，只是这一位置的局部分数。原文把 $629/53091$ 粗略写作 0.01，保留四位小数是 0.0118。两项词性概率不会加成 1，因为这一语境不只允许 VB 和 NN。

</div>

## §3：八条路径，为什么不用一直保留八条？ { #paths }

[原文定位 · 原刊第 139 页右栏至第 140 页 · PDF 第 4 页](https://aclanthology.org/A88-1019.pdf#page=4)

<div class="cl-parallel-pair" id="pair-9">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文节选</p>
<p>A search is performed in order to find the assignment of part of speech tags to words that optimizes the product of the lexical and contextual probabilities. Conceptually, the search enumerates all possible assignments of parts of speech to input words. In this case, there are four input words, three of which are two ways ambiguous, producing a set of 2*2*2*1=8 possible assignments of parts of speech to input words:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>为了找到使词汇概率与上下文概率的乘积最大的词性指派，我们进行搜索。从概念上讲，搜索会列举输入词所有可能的词性指派。这里有四个词，其中三个各有两种可能，因此共有 2 × 2 × 2 × 1 = 8 种指派：</p>
</div>
</div>

<figure class="paper-original" id="original-paths">
<div class="source-label"><strong>论文原件 · 八条候选词性路径</strong><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="八条候选词性路径，宽图可横滑">
<img src="../../../assets/images/paper-originals/church/paths.webp" width="417" height="399" alt="八条候选词性路径。先比较第 1、2 行：二者以 PPSS、VB 开头，只有第三个位置的 AT 与 IN 不同。">
</div>
<figcaption><b>中文阅读提示：</b>先比较第 1、2 行：二者以 PPSS、VB 开头，只有第三个位置的 AT 与 IN 不同。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-10">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文节选</p>
<p>Each of the eight sequences are then scored by the product of the lexical probabilities and the contextual probabilities, and the best sequence is selected. In this case, the first sequence is by far the best.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>然后用词汇概率与上下文概率的乘积给八条序列分别计分，选出最优序列。在这个例子中，第一条显著优于其他序列。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-11">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文节选</p>
<p>In fact, it is not necessary to enumerate all possible assignments because the scoring function cannot see more than two words away. In other words, in the process of enumerating part of speech sequences, it is possible in some cases to know that some sequence cannot possibly compete with another and can therefore be abandoned. Because of this fact, only O(n) paths will be enumerated. Let us illustrate this optimization with an example:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>实际上不必穷举所有指派，因为计分函数看不到两个词以外的位置。换言之，在列举词性序列的过程中，我们有时已能确定某条序列无论如何也不可能胜过另一条，因此可以舍弃它。正因为如此，需枚举的路径数量只有 O(n)。下面举例说明这种优化：</p>
</div>
</div>

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 从右往左算，看左边界的两个标签</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">路径甲</span><span>PPSS · VB ｜ AT · NN</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">路径乙</span><span>PPSS · VB ｜ IN · NN</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">再往左扩展</span><span>下一个新标签只能看见共同的 PPSS、VB。后续增加的分数相同。</span></div></div>
<figcaption>甲乙到目前为止的得分不同。只有在未来可见的状态相同时，才能把低分路径丢掉。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

这是动态规划的关键。若两条路径得分分别为 0.06 和 0.02，向左加入相同标签时乘上的因子都为 0.5，则新分数为 0.03 和 0.01。无论再加多少个相同的非负因子，第二条都不会反超。若只保留全局分数最高的一条而不区分边界状态，就失去了这个保证。

论文在 [第 140 页](https://aclanthology.org/A88-1019.pdf#page=5) 用对数分数显示搜索过程。对数把连乘变成连加，负数中更接近零的分数更高。这里“线性”指固定标签集与窗口时，相对于句长 $n$ 而言。

</div>

## §4：有了词性，哪里应该加括号？ { #boundaries }

[原文定位 · 原刊第 140–141 页 · PDF 第 5 页](https://aclanthology.org/A88-1019.pdf#page=5)

<div class="cl-parallel-pair" id="pair-12">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文节选</p>
<p>Similar stochastic methods have been applied to locate simple noun phrases with very high accuracy. The program inserts brackets into a sequence of parts of speech, producing output such as:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>我们将类似的统计方法用于定位简单名词短语，取得了很高的准确度。程序在词性序列中插入括号，输出示例如下：</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

原文在这一句之后列出一则新闻分析，见 [PDF 第 5 页右栏](https://aclanthology.org/A88-1019.pdf#page=5)。先用短例看同一种任务：把动词、冠词、名词这三个标签 VB AT NN 划成 VB [AT NN]。要为短语找左边界和右边界，不能只把每个名词分别圈起来。

</div>

<div class="cl-parallel-pair" id="pair-13">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文节选</p>
<p>The proposed method is a stochastic analog of precedence parsing. Recall that precedence parsing makes use of a table that says whether to insert an open or close bracket between any two categories (terminal or nonterminal). The proposed method makes use of a table that gives the probabilities of an open and close bracket between all pairs of parts of speech.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>所提方法可以看作优先分析法的统计版本。回想一下，优先分析要查表决定是否在任意两个类别（终结符或非终结符）之间插入左括号或右括号。这里也用表，但表中给出的是在各对词性之间出现左右括号的概率。</p>
</div>
</div>

<figure class="paper-original" id="original-start-end">
<div class="source-label"><strong>论文原件 · 名词短语起点与终点概率表</strong><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="名词短语起点与终点概率表，宽图可横滑">
<img src="../../../assets/images/paper-originals/church/start-end.webp" width="618" height="663" alt="名词短语起点与终点概率表。上表看起点，下表看终点。以左标签为行、右标签为列，VB → AT 的起点概率给为 1.0；AT → NN 则为 0。">
</div>
<figcaption><b>中文阅读提示：</b>上表看起点，下表看终点。以左标签为行、右标签为列，VB → AT 的起点概率给为 1.0；AT → NN 则为 0。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-14">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文节选</p>
<p>These probabilities were estimated from about 40,000 words (11,000 noun phrases) of training material selected from the Brown Corpus. The training material was parsed into noun phrases by laborious semi-automatic means (with considerable help from Eva Ejerhed). It took about a man-week to prepare the training material.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>这些概率从 Brown 语料库选取的约 4 万词（1.1 万个名词短语）训练材料中估计。材料经由费力的半自动方法完成了名词短语分析（Eva Ejerhed 提供了很大帮助）。准备这些训练材料耗费了约一人周。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-15">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文节选</p>
<p>The proposed method omitted only 5 of 243 noun phrase brackets in the appendix.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>在附录的 243 个名词短语括号中，所提方法只漏掉了 5 个。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

原文数的是括号，不是完整名词短语，更不是所有句子的完整句法树。即使算出 $238/243$，也不能据此报告短语 F1：还要知道误加了多少括号，以及左右边界能否配成正确的短语。

</div>

## §5–6：没见过的用法应该得零分吗？ { #smoothing }

[原文定位 · 原刊第 141–142 页 · PDF 第 6 页](https://aclanthology.org/A88-1019.pdf#page=6)

<div class="cl-parallel-pair" id="pair-16">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文节选</p>
<p>In some other cases, smoothing makes a big difference. Consider the word “cans.” This word appears 5 times as a plural noun and never as a verb in the Brown Corpus. The lexicon (and its morphological routines), fortunately, give both possibilities. Thus, the revised estimate is that “cans” appears 6/7 times as a plural noun and 1/7 times as a verb.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>有些情况下，平滑会带来很大差别。例如 cans 在 Brown 语料库里有 5 次用作复数名词，却从未用作动词。幸好词典及其形态处理程序给出了两种可能。因此修正后的估计是：cans 为复数名词的概率是 6/7，为动词的概率是 1/7。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

两个候选都加一，分子从 (5, 0) 变成 (6, 1)，分母也要从 5 变成 7。这里加一的范围是词典许可的两种用法，不是所有英语词性。这一修补让动词路径仍能参与上下文竞争，并不保证它会赢。

</div>

<div class="cl-parallel-pair" id="pair-17">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=7">PDF 第 7 页</a> · 英文原文节选</p>
<p>A stochastic part of speech program and noun phrase parser has been presented. Performance is very encouraging as can be seen from the Appendix.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>本文介绍了统计词性标注程序和名词短语分析器。从附录可以看出，其表现很令人鼓舞。</p>
</div>
</div>

<details><summary>自测：若词典允许三种分析，语料次数是 5、0、0，沿用文中加一法会得到什么？</summary><p>6/8、1/8、1/8。分母加的是候选种类数 3；若仍除以 7，三个概率就无法合成 1。</p></details>

## 出处与范围 { #credits }

Kenneth Ward Church（1988），[A Stochastic Parts Program and Noun Phrase Parser for Unrestricted Text](https://aclanthology.org/A88-1019/)，ANLP，136–143 页。[原文 PDF](https://aclanthology.org/A88-1019.pdf)。本页对读引言、§2–6 选段。原文多处路径打分、附录新闻样例及其他段落请对照 PDF。原文的词汇和上下文计算以文字给出，页内数学排版与简化路径演算为课程说明。

论文原文和标明的论文原件 © 1988 Association for Computational Linguistics。依照 [ACL 版权政策](https://aclanthology.org/faq/copyright/)，本页论文选段、图表及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业、相同方式共享，不适用仓库代码的 MIT 许可。选段按原文顺序重排、合并印刷断行、调整标点和脚注排版，图片从正式版裁出；中译为非官方译稿。讲解和算例由课程编写。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
