---
hide:
  - navigation
---

# Penn Treebank：谁来给标注者的答案判分？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Building a Large Annotated Corpus of English: The Penn Treebank*

Mitchell P. Marcus、Beatrice Santorini、Mary Ann Marcinkiewicz · Computational Linguistics · 1993 · 313–330 页 · [原文 PDF](https://aclanthology.org/J93-2004.pdf) · [出版记录](https://aclanthology.org/J93-2004/) · [论文索引](../../paper-library.md)

[先看实验：标得一样，就一定标得对吗？](#agreement){ .paper-jump }

<span class="paper-scope">中英选段对读 · 收录原文 5 幅图和 4 张表。重点读第一期的标注决策和对照实验，非全文译本。</span>

</div>

## §1：有词性标签，就一定有句法树吗？ { #scope }

[原文定位 · 第 313 页 · PDF 第 1 页](https://aclanthology.org/J93-2004.pdf#page=1)

<div class="cl-parallel-pair" id="pair-1">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=1">PDF 第 1 页</a> · 英文原文节选</p>
<p>In this paper, we review our experience with constructing one such large annotated corpus—the Penn Treebank, a corpus consisting of over 4.5 million words of American English. During the first three-year phase of the Penn Treebank Project (1989–1992), this corpus has been annotated for part-of-speech (POS) information. In addition, over half of it has been annotated for skeletal syntactic structure.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>本文回顾我们建设这样一座大型标注语料库的经验。这就是宾州树库，它收录了超过 450 万词的美国英语材料。在项目最初三年的第一期（1989–1992 年），我们对这批语料做了词性（POS）标注。此外，其中过半还标注了句法骨架。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

给“我看书”三个词分别标上代词、动词、名词，读者还不知道哪两个词先组成短语。再标一层“[我] [看 书]”，才多了一种关于结构的判断。作者说的“过半”只限定第二项工作。读到表 4 时，请把两列数字分别对回这里的两个任务。

</div>

## §2.1：哪些区别值得单列一个标签？ { #tags }

[原文定位 · 第 314–316 页 · PDF 第 2 页](https://aclanthology.org/J93-2004.pdf#page=2)

<div class="cl-parallel-pair" id="pair-2">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=2">PDF 第 2 页</a> · 英文原文节选</p>
<p>Like the tagsets just mentioned, the Penn Treebank tagset is based on that of the Brown Corpus. However, the stochastic orientation of the Penn Treebank and the resulting concern with sparse data led us to modify the Brown Corpus tagset by paring it down considerably. A key strategy in reducing the tagset was to eliminate redundancy by taking into account both lexical and syntactic information.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>与刚才提到的标签集一样，宾州树库的标签集以 Brown 语料库的标签集为基础。但由于树库面向统计建模，需要考虑数据稀疏问题，我们大幅精简了 Brown 的标签集。一条关键策略，是同时考虑词汇信息和句法信息，从而消除冗余。</p>
</div>
</div>

<figure class="paper-original" id="original-table-1">
<div class="source-label"><strong>论文原件 · 表 1 · 从词形就能恢复的区别</strong><a href="https://aclanthology.org/J93-2004.pdf#page=3">PDF 第 3 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="表 1 · 从词形就能恢复的区别，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/table-1.webp" width="831" height="369" alt="表 1 · 从词形就能恢复的区别。沿第二行看，sings、is、does、has 都标为 VBZ；再沿最后一列向下看，同一个 had 分别出现在 VBD 和 VBN 两行。">
</div>
<figcaption><b>中文阅读提示：</b>沿第二行看，sings、is、does、has 都标为 VBZ；再沿最后一列向下看，同一个 had 分别出现在 VBD 和 VBN 两行。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把 is 单列成一类，用途之一是告诉读者“这是 be 的形式”。可是原词 is 还留在语料中，这条信息能从词形取回。把它和 sings 放进同一类，就能合并统计第三人称单数现在时的分布。反过来，She had lunch 和 She has had lunch 中的 had 拼写相同，前者是过去式，后者是过去分词。只看拼写找不回的区别，表里仍然保留。

</div>

<div class="cl-parallel-pair" id="pair-3">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文节选</p>
<p>However, even given explicit criteria for assigning POS tags to potentially ambiguous words, it is not always possible to assign a unique tag to a word with confidence. Since a major concern of the Treebank is to avoid requiring annotators to make arbitrary decisions, we allow words to be associated with more than one POS tag. Such multiple tagging indicates either that the word’s part of speech simply cannot be decided or that the annotator is unsure which of the alternative tags is the correct one.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>尽管为可能有歧义的词规定了明确的词性判据，我们也并不总有把握为一个词指定唯一标签。树库特别希望避免迫使标注者随意裁决，所以我们允许一个词带有多个词性标签。这种标注可能表示词性确实无法判定，也可能表示标注者拿不准几个备选标签中哪个才对。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-4">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文节选</p>
<p>The Penn Treebank tagset is given in Table 2. It contains 36 POS tags and 12 other tags (for punctuation and currency symbols).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>表 2 列出了宾州树库的标签集。其中有 36 个词性标签，另有 12 个标签用于标点和货币符号。</p>
</div>
</div>

<figure class="paper-original wide-source" id="original-table-2">
<div class="source-label"><strong>论文原件 · 表 2 · 词性标签集</strong><a href="https://aclanthology.org/J93-2004.pdf#page=5">PDF 第 5 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="表 2 · 词性标签集，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/table-2.webp" width="1206" height="945" alt="表 2 · 词性标签集。先找 VB、VBP、VBZ：原形、非第三人称单数的现在时、第三人称单数的现在时。只数词性时不要把其余 12 个符号标签算进去。">
</div>
<figcaption><b>中文阅读提示：</b>先找 VB、VBP、VBZ：原形、非第三人称单数的现在时、第三人称单数的现在时。只数词性时不要把其余 12 个符号标签算进去。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

假设拿到一条 JJ|NN。它把形容词和名词两种分析留了下来，却没另设一位记录“语言本身有歧义”还是“这位标注者没把握”。所以统计复合标签的频率，不能直接得到语料中真正的语言歧义率。

</div>

## §2.3：把旧标签换个名字，为什么反而多出错误？ { #correction }

[原文定位 · 第 317–318 页 · PDF 第 5 页](https://aclanthology.org/J93-2004.pdf#page=5)

<div class="cl-parallel-pair" id="pair-5">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=5">PDF 第 5 页</a> · 英文原文节选</p>
<p>During the early stages of the Penn Treebank project, the initial automatic POS assignment was provided by PARTS (Church 1988), a stochastic algorithm developed at AT&amp;T Bell Labs. PARTS uses a modified version of the Brown Corpus tagset close to our own and assigns POS tags with an error rate of 3–5%. The output of PARTS was automatically tokenized and the tags assigned by PARTS were automatically mapped onto the Penn Treebank tagset. This mapping introduces about 4% error, since the Penn Treebank tagset makes certain distinctions that the PARTS tagset does not. A sample of the resulting tagged text, which has an error rate of 7–9%, is shown in Figure 1.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>项目早期，初步自动词性标注由 AT&amp;T 贝尔实验室开发的统计算法 PARTS（Church 1988）承担。PARTS 使用的 Brown 标签集修订版与我们的标签集接近，赋予词性标签的错误率为 3%–5%。我们自动切分 PARTS 的输出，并把它给出的标签自动映射到宾州树库标签集。这一步引入约 4% 的错误，因为宾州树库会区分一些 PARTS 没有区分的情况。这样得到的标注文本错误率为 7%–9%，图 1 给出一个样例。</p>
</div>
</div>

<figure class="paper-original wide-source" id="original-figure-1">
<div class="source-label"><strong>论文原件 · 图 1 · 人工校订前</strong><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="图 1 · 人工校订前，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/figure-1.webp" width="1194" height="474" alt="图 1 · 人工校订前。第二行找 buck/VB up/IN。把主语 managers 一并读进去，试着判断 buck 是原形还是有限动词，up 与谁构成一组。">
</div>
<figcaption><b>中文阅读提示：</b>第二行找 buck/VB up/IN。把主语 managers 一并读进去，试着判断 buck 是原形还是有限动词，up 与谁构成一组。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-6">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a> · 英文原文节选</p>
<p>The annotators’ input is automatically checked against the list of legal tags in Table 2 and, if valid, appended to the original word-tag pair separated by an asterisk. Appending the new tag rather than replacing the old tag allows us to easily identify recurring errors at the automatic POS assignment stage.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>系统根据表 2 的合法标签清单自动检查标注者的输入。若输入有效，就在原来的词和标签组合后添上星号，再追加新标签。保留旧标签并追加新标签，使我们很容易找到自动词性标注阶段反复出现的错误。</p>
</div>
</div>

<figure class="paper-original wide-source" id="original-figure-2">
<div class="source-label"><strong>论文原件 · 图 2 · 人工校订后</strong><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="图 2 · 人工校订后，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/figure-2.webp" width="1194" height="507" alt="图 2 · 人工校订后。与上图逐词比：buck/VB*/VBP 和 up/IN*/RP 中，星号右边才是校订结果。首词 Battle-tested 也从 NNP 改成了 JJ。">
</div>
<figcaption><b>中文阅读提示：</b>与上图逐词比：buck/VB*/VBP 和 up/IN*/RP 中，星号右边才是校订结果。首词 Battle-tested 也从 NNP 改成了 JJ。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-7">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a> · 英文原文节选</p>
<p>Finally, in the distribution version of the tagged corpus, any incorrect tags assigned at the first, automatic stage are removed.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>最后，在对外分发的标注语料版本中，第一阶段自动标错的标签都会被删除。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

这里的 managers 是复数主语，buck 作现在时谓语；buck up 意为“给……打气”，up 是动词小品词。若旧体系对 to buck 和 managers buck 一律给 VB，映射表光凭 VB 无法决定新体系该填 VB 还是 VBP。检查程序能保证 VBP 是合法标签，却不能保证判断正确。第 317 页的下一段还报告，后来直接使用树库标签集的系统错误率为 2%–6%，不能把旧系统的数字当作项目全过程的水平。

</div>

## §3：四位标注者，为什么能算出六个分歧率？ { #agreement }

[原文定位 · 第 319 页 · PDF 第 7 页](https://aclanthology.org/J93-2004.pdf#page=7)

<div class="cl-parallel-pair" id="pair-8">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文节选</p>
<p>Four annotators, all with graduate training in linguistics, participated in the experiment. All completed a training sequence consisting of 15 hours of correcting followed by 6 hours of tagging.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>四位接受过语言学研究生阶段训练的标注者参加了实验。每个人都完成了同一系列培训：先练习校订 15 小时，再练习从头标注 6 小时。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-9">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文节选</p>
<p>Eight 2,000-word samples were selected from the Brown Corpus, two each from four different genres (two fiction, two nonfiction), none of which any of the annotators had encountered in training. The texts for the correction task were automatically tagged as described in Section 2.3. Each annotator first manually tagged four texts and then corrected four automatically tagged texts. Each annotator completed the four genres in a different permutation.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>研究者从 Brown 语料库中选出八份各 2,000 词的样本，取自四种体裁（两种虚构类、两种非虚构类），每种两份。标注者培训时都没见过这些样本。校订任务的文本先按第 2.3 节所述自动标注。每位标注者先手工标四篇，再校订四篇自动标注过的文本。四个人处理四种体裁的次序各不相同。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-10">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文节选</p>
<p>The average speed for correcting was more than twice as fast as the average speed for tagging: 20 minutes vs. 44 minutes per 1,000 words. (Median speeds per 1,000 words were 22 vs. 42 minutes.)</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>按平均速度算，校订比从头标注快一倍多：每 1,000 词分别耗时 20 分钟和 44 分钟。（两者每 1,000 词的用时中位数分别为 22 分钟和 42 分钟。）</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

同样一千词，省下 24 分钟。若按每小时完成多少词来算，速度之比为 44 ÷ 20 = 2.2。留意实验中被打乱的是体裁顺序；所有人都先从头标，后校订。如果越做越熟，练习效应也可能影响时间差。

</div>

<div class="cl-parallel-pair" id="pair-11">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文节选</p>
<p>Mean inter-annotator disagreement was 7.2% for the tagging task and 4.1% for the correcting task (with medians 7.2% and 3.6%, respectively).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>标注者之间的平均分歧率，从头标注为 7.2%，校订为 4.1%（中位数分别为 7.2% 和 3.6%）。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

还原原文的组合数：若有 $n$ 个人，每人有 $n-1$ 位比较对象，但甲与乙、乙与甲是同一对。因此：

$$
\binom{n}{2}=\frac{n(n-1)}{2},\qquad \binom{4}{2}=6.
$$

每一对都在同一文本上数有几个词标得不同，除以总词数。六对共用四个人，并非六组独立招募的受试者。论文再剔除一篇反复出现公式替代符、标注规范又未明确规定其词性的文本，校订的平均分歧率才降到 3.5%。报告这个数字时不能忘记排除条件。

</div>

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 只标一个词，先比较人，再比较答案</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">甲乙丙丁都填 NN</span><span>六对都一致。两两分歧率 0%。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">基准答案是 VB</span><span>四个人都没答对。对基准的错误率 100%。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">丁一人改填 VB</span><span>甲丁、乙丁、丙丁有分歧。分歧率升到 3/6，错误率反而降到 3/4。</span></div></div>
<figcaption>课程假设样例。假如所有人看到相同的机器建议，他们可能一同接受同一处错标。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-12">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文节选</p>
<p>Consistency, while desirable, tells us nothing about the validity of the annotators’ corrections. We therefore compared each annotator’s output not only with the output of each of the others, but also with a benchmark version of the eight texts. This benchmark version was derived from the tagged Brown Corpus by (1) mapping the original Brown Corpus tags onto the Penn Treebank tagset and (2) carefully hand-correcting the revised version in accordance with the tagging conventions in force at the time of the experiment.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>一致性固然可取，却不能告诉我们标注者所作的校订是否正确。因此，除了让标注者的结果彼此比较，我们还将每个人的结果与这八份文本的基准版比较。基准版由已经标注的 Brown 语料库制成：先把原标签映射到宾州树库标签集，再依据实验当时采用的标注规范，仔细手工校订转换后的版本。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-13">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文节选</p>
<p>Accuracy was then computed as the rate of disagreement between each annotator’s results and the benchmark version. The mean accuracy was 5.4% for the tagging task (median 5.7%) and 4.0% for the correcting task (median 3.4%).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>随后，我们以每位标注者的结果与基准版不一致的比例来计算“准确性”。这一数值在从头标注任务中平均为 5.4%（中位数 5.7%），在校订任务中平均为 4.0%（中位数 3.4%）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-14">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文节选</p>
<p>9.6%, while the corrected version had a mean disagreement rate of 5.4%, as noted above. The annotators were thus reducing the error rate by about 4.2%.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>……9.6%，而如上所述，校订版的平均分歧率是 5.4%。因此，标注者使错误率降低了约 4.2%。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

**这里有两处容易读反。** 第一，作者写 accuracy，实际计算的是“与基准不一致”的比例，越低越好。第二，[第 320 页开头](https://aclanthology.org/J93-2004.pdf#page=8)承接上页，9.6% 指经过标签映射的 PARTS 与基准的分歧率（脚注 10 明确提醒不能归因于 PARTS 一项）。这一段把 5.4% 给了校订版，而第 319 页把它给了从头标注，校订写的是 4.0%。9.6 减 5.4 确实是 4.2 个百分点，但两个段落对 5.4% 所指不一致。引用时应列出页码和口径，不能悄悄替作者改数。

</div>

## §4：一串残树怎样拼成一棵树？ { #trees }

[原文定位 · 第 320–326 页 · PDF 第 8 页](https://aclanthology.org/J93-2004.pdf#page=8)

<div class="cl-parallel-pair" id="pair-15">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文节选</p>
<p>Fidditch never attaches any constituent whose role in the larger structure it cannot determine with certainty. In cases of uncertainty, Fidditch chunks the input into a string of trees, providing only a partial structure for each sentence.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>如果不能确定一个成分在更大结构中充当的角色，Fidditch 就不把它挂接上去。遇到不确定的情况，Fidditch 把输入切分成一串树，只为每个句子提供部分结构。</p>
</div>
</div>

<figure class="paper-original wide-source" id="original-table-3">
<div class="source-label"><strong>论文原件 · 表 3 · 句法标签与空成分</strong><a href="https://aclanthology.org/J93-2004.pdf#page=9">PDF 第 9 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="表 3 · 句法标签与空成分，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/table-3.webp" width="1209" height="840" alt="表 3 · 句法标签与空成分。上半部 14 类是结构标签，下半部 4 类是空成分。区分 NP（名词短语）与表 2 的 NN（普通名词单数或不可数名词）。">
</div>
<figcaption><b>中文阅读提示：</b>上半部 14 类是结构标签，下半部 4 类是空成分。区分 NP（名词短语）与表 2 的 NN（普通名词单数或不可数名词）。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-16">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=9">PDF 第 9 页</a> · 英文原文节选</p>
<p>As Figure 3 shows, Fidditch leaves very many constituents unattached, labeling them as “?”, and its output is perhaps better thought of as a string of tree fragments than as a single tree structure.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>如图 3 所示，Fidditch 让很多成分暂不挂接，用“?”标出。与其把输出看成一棵树，不如把它看作一串树的片段。</p>
</div>
</div>

<figure class="paper-original" id="original-figure-3">
<div class="source-label"><strong>论文原件 · 图 3 · Fidditch 提供的详细结构</strong><a href="https://aclanthology.org/J93-2004.pdf#page=10">PDF 第 10 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="图 3 · Fidditch 提供的详细结构，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/figure-3.webp" width="975" height="1449" alt="图 3 · Fidditch 提供的详细结构。从顶端沿左括号往下看，here 和 always 外层都带问号。先圈出这两个词，跟到后两张图，不必一次读懂整棵树。">
</div>
<figcaption><b>中文阅读提示：</b>从顶端沿左括号往下看，here 和 always 外层都带问号。先圈出这两个词，跟到后两张图，不必一次读懂整棵树。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-17">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=12">PDF 第 12 页</a> · 英文原文节选</p>
<p>The process that creates the skeletal representations to be corrected by the annotators simplifies and flattens the structures shown in Figure 3 by removing POS tags, nonbranching lexical nodes, and certain phrasal nodes, notably NBAR. The output of the first automated stage of the bracketing task is shown in Figure 4.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>为了产生供标注者校订的句法骨架，程序删掉图 3 中的词性标签、不分支的词汇节点和某些短语节点（尤其是 NBAR），使结构更简单、更扁平。图 4 是这一自动加括号阶段的输出。</p>
</div>
</div>

<figure class="paper-original" id="original-figure-4">
<div class="source-label"><strong>论文原件 · 图 4 · 简化后，人工校订前</strong><a href="https://aclanthology.org/J93-2004.pdf#page=12">PDF 第 12 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="图 4 · 简化后，人工校订前，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/figure-4.webp" width="816" height="1161" alt="图 4 · 简化后，人工校订前。这里的 (? here) 和 (? always) 仍未明确挂接。删去细节只是简化表示，还没有解决修饰关系。">
</div>
<figcaption><b>中文阅读提示：</b>这里的 (? here) 和 (? always) 仍未明确挂接。删去细节只是简化表示，还没有解决修饰关系。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-18">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=13">PDF 第 13 页</a> · 英文原文节选</p>
<p>The bracketed text after correction is shown in Figure 5. The fragments are now connected together into one rooted tree structure. The result is a skeletal analysis in that much syntactic detail is left unannotated.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>校订后的加括号文本见图 5。片段现在连接成了一棵有根树。之所以称为骨架分析，是因为还有不少句法细节没有标注。</p>
</div>
</div>

<figure class="paper-original" id="original-figure-5">
<div class="source-label"><strong>论文原件 · 图 5 · 人工校订后的骨架树</strong><a href="https://aclanthology.org/J93-2004.pdf#page=13">PDF 第 13 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="图 5 · 人工校订后的骨架树，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/figure-5.webp" width="1047" height="1140" alt="图 5 · 人工校订后的骨架树。here 在主语 NP 的右括号之内，always 在括号之外。再找下部重复的 VP-1：它把一个分词短语与另一可能的挂接点联系起来。">
</div>
<figcaption><b>中文阅读提示：</b>here 在主语 NP 的右括号之内，always 在括号之外。再找下部重复的 VP-1：它把一个分词短语与另一可能的挂接点联系起来。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-19">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=14">PDF 第 14 页</a> · 英文原文节选</p>
<p>An example of this use of pseudo-attachment is shown in Figure 5, where the participial phrase blown ashore 375 years ago modifies either warriors or boatload, but there is no way of settling the question—both attachments mean exactly the same thing. In the case at hand, the pseudo-attachment notation indicates that the annotator of the sentence thought that VP-1 is most likely a modifier of warriors, but that it is also possible that it is a modifier of boatload.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>图 5 展示了这种虚拟挂接。分词短语“375 年前被风吹上岸的”既可以修饰“武士”，也可以修饰“一船人”。两种挂接在这里意思完全相同，无法裁定。虚拟挂接的记法表示，标注者认为 VP-1 最可能修饰“武士”，但也可能修饰“一船人”。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

三个记号回答三个问题。图 3 的 **?**：机器还没把这个片段接好。表 3 的 **X**：标注者确信这串词组成一个成分，拿不准它属于哪一类。图 5 的 **pseudo-attach**：这里有另一个也说得通的挂接点。最后一种记法保留了备选分析，句子里并没有发生两次“被风吹上岸”。

</div>

## §5：为什么两列总数差了二百万？ { #size }

[原文定位 · 第 327–328 页 · PDF 第 15 页](https://aclanthology.org/J93-2004.pdf#page=15)

<div class="cl-parallel-pair" id="pair-20">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=14">PDF 第 14 页</a> · 英文原文节选</p>
<p>Table 4 shows the output of the Penn Treebank project at the end of its first phase.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>表 4 给出了宾州树库项目第一期结束时的成果。</p>
</div>
</div>

<figure class="paper-original" id="original-table-4">
<div class="source-label"><strong>论文原件 · 表 4 · 截至 1992 年 11 月的树库组成</strong><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="表 4 · 截至 1992 年 11 月的树库组成，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/table-4.webp" width="897" height="648" alt="表 4 · 截至 1992 年 11 月的树库组成。先比两列总数，再逐行相减。Dow Jones 新闻这一行恰好解释总差额。数值均为词元次数，不是不同词形的数目。">
</div>
<figcaption><b>中文阅读提示：</b>先比两列总数，再逐行相减。Dow Jones 新闻这一行恰好解释总差额。数值均为词元次数，不是不同词形的数目。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

这张表可以复核开头的“过半”。右列 2,881,188 个词元除以左列 4,885,798 个，约为 **58.97%**。按行追踪差额：

$$
4{,}885{,}798-2{,}881{,}188=2{,}004{,}610
$$

$$
3{,}065{,}776-1{,}061{,}166=2{,}004{,}610
$$

第二行只计算 Dow Jones 新闻，其他各行的左右列都相等。因此，若拿有句法树的子集比较词频变化，新闻所占比例本身就变了。研究者应先固定材料，再比较标注层次。

</div>

<div class="cl-parallel-pair" id="pair-21">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=16">PDF 第 16 页</a> · 英文原文节选</p>
<p>The POS-tagged version of the Library of America texts and the Department of Agriculture bulletins have been corrected twice (each by a different annotator), and the corrected files were then carefully adjudicated; we estimate the error rate of the adjudicated version at well under 1%.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>“美国文库”文本和农业部公报的词性标注版都由两名不同的标注者各校订一次，再对校订文件仔细仲裁。我们估计，经仲裁的版本错误率远低于 1%。</p>
</div>
</div>

<details><summary>自测：能据此写“整个树库的句法标注错误率低于 1%”吗？</summary><p>不能。这里说的是两类材料，标注层是词性，且经过两次校订和仲裁。原文对全部词性标注给出的估计约为 3%；两者都不是整个树库的句法错误率。</p></details>

## 出处与范围 { #credits }

Mitchell P. Marcus、Beatrice Santorini、Mary Ann Marcinkiewicz（1993），[Building a Large Annotated Corpus of English: The Penn Treebank](https://aclanthology.org/J93-2004/)，Computational Linguistics 19(2)，313–330 页。[出版版 PDF](https://aclanthology.org/J93-2004.pdf)。本页按 §1–5 选段，保留表 1–4、图 1–5；下标、脚注及未选段落以原刊为准。论文授权不等于树库原始数据的使用许可。

论文原文和标明的论文原件 © 1993 Association for Computational Linguistics。依照 [ACL 版权政策](https://aclanthology.org/faq/copyright/)，本页论文选段、图表及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业、相同方式共享，不适用仓库代码的 MIT 许可。选段按原文顺序重排、合并印刷断行、调整标点和脚注排版，图片从正式版裁出；中译为非官方译稿。讲解和算例由课程编写。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
