---
hide:
  - navigation
search:
  boost: 0.22
---

# BLEU：只译对两个词，也能拿满分吗？

<span class="classic-study-marker" hidden></span>

**把一整句只译成 of the，两个词都能命中参考译文。这种高精确率，应该相信吗？**

<div class="paper-intro" markdown="block">

Kishore Papineni, Salim Roukos, Todd Ward & Wei-Jing Zhu (2002). *ACL 2002*, 311–318. [*BLEU: a Method for Automatic Evaluation of Machine Translation*](https://aclanthology.org/P02-1040/).

[阅读英文原文 PDF](https://aclanthology.org/P02-1040.pdf) · 对读范围：摘要至致谢，含正文、脚注、公式和原图表。参考文献见[原文末页](https://aclanthology.org/P02-1040.pdf#page=8)。图表内的英文保留原貌，中文读图提示和课程笔记与译文分开。

</div>

## 摘要　Abstract

<div class="cl-parallel-pair" id="bleu-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=1">英文原文 · 摘要 · PDF 第 1 页</a></p>

Human evaluations of machine translation are extensive but expensive. Human evaluations can take months to finish and involve human labor that can not be reused. We propose a method of automatic machine translation evaluation that is quick, inexpensive, and language-independent, that correlates highly with human evaluation, and that has little marginal cost per run. We present this method as an automated understudy to skilled human judges which substitutes for them when there is need for quick or frequent evaluations.¹

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

由人评判机器翻译，考察得全面，却代价高昂。人工评估可能要几个月才能完成，投入的人力也不能重复利用。我们提出一种自动评估机器翻译的方法：速度快、成本低、不受语言限制，与人工评价高度相关，而且每多运行一次几乎不增加成本。我们把它看作熟练评委的自动替补，在需要迅速或频繁评估时替他们上场。¹

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=1">英文原文 · 摘要 · PDF 第 1 页</a></p>

**1** So we call our method the bilingual evaluation understudy, BLEU.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 1** 因此我们把这个方法称为“双语评价替补”，简称 BLEU。

</div>

</div>

## 1　引言 · Introduction

### 1.1　为什么要做 · Rationale

<div class="cl-parallel-pair" id="bleu-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=1">英文原文 · 1.1 · PDF 第 1 页</a></p>

Human evaluations of machine translation (MT) weigh many aspects of translation, including adequacy, fidelity, and fluency of the translation (Hovy, 1999; White and O’Connell, 1994). A comprehensive catalog of MT evaluation techniques and their rich literature is given by Reeder (2001). For the most part, these various human evaluation approaches are quite expensive (Hovy, 1999). Moreover, they can take weeks or months to finish. This is a big problem because developers of machine translation systems need to monitor the effect of daily changes to their systems in order to weed out bad ideas from good ideas. We believe that MT progress stems from evaluation and that there is a logjam of fruitful research ideas waiting to be released from the evaluation bottleneck. Developers would benefit from an inexpensive automatic evaluation that is quick, language-independent, and correlates highly with human evaluation. We propose such an evaluation method in this paper.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

人工评价机器翻译（MT）会权衡多个方面，包括译文是否充分、忠实、流畅（Hovy, 1999；White 和 O’Connell, 1994）。Reeder（2001）全面编目了机器翻译评估技术及大量相关文献。各种人工评估方法大多相当昂贵（Hovy, 1999），而且需要数周乃至数月才能完成。这是个大问题，因为开发人员必须跟踪系统每天改动的效果，才能分辨哪些想法该留、哪些该丢。我们相信，机器翻译的进步源于评估，有大量富有潜力的研究想法正等着从评估这个瓶颈中释放出来。开发人员需要一种低成本、快速、不依赖特定语言且与人工评价高度相关的自动评估方法。本文提出的正是这样一种方法。

</div>

</div>

### 1.2　出发点 · Viewpoint

<div class="cl-parallel-pair" id="bleu-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=1">英文原文 · 1.2 · PDF 第 1 页</a></p>

How does one measure translation performance? The closer a machine translation is to a professional human translation, the better it is. This is the central idea behind our proposal. To judge the quality of a machine translation, one measures its closeness to one or more reference human translations according to a numerical metric. Thus, our MT evaluation system requires two ingredients:

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

如何衡量翻译表现？机器译文越接近专业译者的译文，就越好。这就是我们方案的核心思想。判断机器译文的质量，就是用一个数值指标衡量它与一份或多份人工参考译文的接近程度。因此，我们的机器翻译评估系统需要两样东西：

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=1">英文原文 · 1.2 · PDF 第 1 页</a></p>

1. a numerical “translation closeness” metric<br>2. a corpus of good quality human reference translations

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

① 量化“译文接近程度”的指标；② 由高质量人工参考译文组成的语料库。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=1">英文原文 · 1.2 · PDF 第 1 页</a></p>

We fashion our closeness metric after the highly successful word error rate metric used by the speech recognition community, appropriately modified for multiple reference translations and allowing for legitimate differences in word choice and word order. The main idea is to use a weighted average of variable length phrase matches against the reference translations. This view gives rise to a family of metrics using various weighting schemes. We have selected a promising baseline metric from this family.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们借鉴了语音识别界很成功的词错误率指标，经过适当修改，让接近程度指标能使用多份参考译文，也允许选词和语序存在合理差异。主要思路是：拿长度不同的短语与参考译文匹配，对匹配结果加权平均。采用不同的权重方案，就会得到一族指标。我们从中选了一个有前景的基线指标。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=1">英文原文 · 1.2 · PDF 第 1 页</a></p>

In Section 2, we describe the baseline metric in detail. In Section 3, we evaluate the performance of BLEU. In Section 4, we describe a human evaluation experiment. In Section 5, we compare our baseline metric performance with human evaluations.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

第 2 节详述基线指标，第 3 节评估 BLEU 的表现，第 4 节介绍人工评估实验，第 5 节把基线指标的表现与人工评价作比较。

</div>

</div>

## 2　基线 BLEU 指标 · The Baseline BLEU Metric

<div class="cl-parallel-pair" id="bleu-pair-8" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Typically, there are many “perfect” translations of a given source sentence. These translations may vary in word choice or in word order even when they use the same words. And yet humans can clearly distinguish a good translation from a bad one. For example, consider these two candidate translations of a Chinese source sentence:

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

通常，同一个源句可以有许多种“完美”的译法。它们可能用词不同，即使用词相同，语序也可能不同。尽管如此，人仍能清楚地区分好译文和坏译文。例如，看看下面这个中文源句的两种候选译文：

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-9" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Example 1. Candidate 1: It is a guide to action which ensures that the military always obeys the commands of the party.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**例 1，候选 1：** 这是一份行动指南，确保军队始终服从党的命令。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-10" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Candidate 2: It is to insure the troops forever hearing the activity guidebook that party direct.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**候选 2：** 这是要保证部队永远听着党指挥的活动指南手册。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-11" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Although they appear to be on the same subject, they differ markedly in quality. For comparison, we provide three reference human translations of the same sentence below.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

两者看似在谈同一件事，质量却相差悬殊。为了便于比较，下面给出同一句话的三份人工参考译文。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-12" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Reference 1: It is a guide to action that ensures that the military will forever heed Party commands.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 1：** 这是一份行动指南，确保军队永远听从党的命令。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-13" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Reference 2: It is the guiding principle which guarantees the military forces always being under the command of the Party.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 2：** 这是保证军队始终处于党指挥之下的指导原则。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-14" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

Reference 3: It is the practical guide for the army always to heed the directions of the party.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 3：** 这是供军队始终听从党指示的实用指南。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-15" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

It is clear that the good translation, Candidate 1, shares many words and phrases with these three reference translations, while Candidate 2 does not. We will shortly quantify this notion of sharing in Section 2.1. But first observe that Candidate 1 shares "It is a guide to action" with Reference 1, "which" with Reference 2, "ensures that the military" with Reference 1, "always" with References 2 and 3, "commands" with Reference 1, and finally "of the party" with Reference 2 (all ignoring capitalization). In contrast, Candidate 2 exhibits far fewer matches, and their extent is less.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

显然，较好的候选 1 与三份参考译文有许多相同的词和短语，候选 2 则不然。第 2.1 节将量化这种重合。先看候选 1：“It is a guide to action”和参考 1 相同，“which”和参考 2 相同，“ensures that the military”和参考 1 相同，“always”同时见于参考 2 和 3，“commands”见于参考 1，最后的“of the party”见于参考 2（均不区分大小写）。相比之下，候选 2 的匹配既少得多，匹配的片段也更短。

</div>

</div>

> **对读笔记**　上面的中文是对两条英文候选的回译，不是论文未列出的中文源句。看候选 2 的 *hearing the activity guidebook*：“听见指南手册”虽然凑齐了部分词，却没有表达“听从命令”。下面的匹配计数都要在左栏英文上做。

<div class="cl-parallel-pair" id="bleu-pair-16" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

It is clear that a program can rank Candidate 1 higher than Candidate 2 simply by comparing n-gram matches between each candidate translation and the reference translations. Experiments over large collections of translations presented in Section 5 show that this ranking ability is a general phenomenon, and not an artifact of a few toy examples.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

显然，程序只要比较各候选译文与参考译文的连续 $n$ 词片段（$n$-gram）匹配情况，就能把候选 1 排在候选 2 前面。第 5 节的大规模译文实验表明，这种排序能力是普遍现象，不是少数玩具示例碰巧产生的结果。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-17" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2 · PDF 第 2 页</a></p>

The primary programming task for a BLEU implementor is to compare n-grams of the candidate with the n-grams of the reference translation and count the number of matches. These matches are position-independent. The more the matches, the better the candidate translation is. For simplicity, we first focus on computing unigram matches.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

实现 BLEU 的主要编程任务，就是比较候选和参考译文的 $n$ 元片段，统计匹配次数。匹配不要求片段出现在相同位置。匹配越多，候选译文越好。为简单起见，我们先计算单个词的一元匹配。

</div>

</div>

### 2.1　修正的 n 元精确率 · Modified n-gram precision

<div class="cl-parallel-pair" id="bleu-pair-18" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2.1 · PDF 第 2 页</a></p>

The cornerstone of our metric is the familiar precision measure. To compute precision, one simply counts up the number of candidate translation words (unigrams) which occur in any reference translation and then divides by the total number of words in the candidate translation. Unfortunately, MT systems can overgenerate “reasonable” words, resulting in improbable, but high-precision, translations like that of example 2 below. Intuitively the problem is clear: a reference word should be considered exhausted after a matching candidate word is identified. We formalize this intuition as the modified unigram precision. To compute this, one first counts the maximum number of times a word occurs in any single reference translation. Next, one clips the total count of each candidate word by its maximum reference count,² adds these clipped counts up, and divides by the total (unclipped) number of candidate words.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们指标的基石，是大家熟悉的精确率。只要数出候选译文中有多少词（一元片段）出现在任一参考译文里，再除以候选总词数，就得到了精确率。可惜，机器翻译系统能过量生成“合理”的词，产出像例 2 那样不合常理却精确率极高的译文。直觉上问题很清楚：参考译文中的一个词一旦和候选中的一个词配对，这个词就该算用完了。我们把这一直觉形式化为修正的一元精确率。先找出一个词在任意单份参考译文里出现次数的最大值，再以此为上限截断候选中该词的总次数²，把截断后的次数相加，除以候选词的总数（不截断）。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-19" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2.1 · PDF 第 2 页</a></p>

**2** $\mathrm{Count}_{\mathrm{clip}}=\min(\mathrm{Count},\mathrm{Max\ Ref\ Count})$. In other words, one truncates each word’s count, if necessary, to not exceed the largest count observed in any single reference for that word.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 2** 截断计数 = min（候选计数，最大参考计数）。换言之，必要时削减每个词的计数，使之不超过在任一单份参考译文里观察到的最高次数。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-20" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2.1 · PDF 第 2 页</a></p>

Example 2. Candidate: the the the the the the the.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**例 2，候选：** 定冠词 the 连写七次：the the the the the the the。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-21" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2.1 · PDF 第 2 页</a></p>

Reference 1: <u>The</u> cat is on <u>the</u> mat.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 1：** 猫在垫子上。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-22" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2.1 · PDF 第 2 页</a></p>

Reference 2: There is a cat on <u>the</u> mat.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 2：** 垫子上有一只猫。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-23" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2.1 · PDF 第 2 页</a></p>

Modified Unigram Precision = 2/7.³

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

修正一元精确率 = 2/7。³

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-24" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2.1 · PDF 第 2 页</a></p>

**3** As a guide to the eye, we have underlined the important words for computing modified precision.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 3** 为便于看清，我们在计算修正精确率时的关键单词下画了线。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把例 2 的候选译文写在纸上：*the the the the the the the*。忽略大小写，第一份参考中 *the* 出现两次，第二份只出现一次。

| 候选词 | 参考 1 | 参考 2 | 允许匹配 | 候选中实际出现 |
| --- | ---: | ---: | ---: | ---: |
| the | 2 | 1 | 2 | 7 |

为什么上限不是 3？两份参考是**同一句话的两种译法**，不是要接起来的两段文字。取最多的那一份，再对候选计数截断。记 $g$ 为连续的 $n$ 个词，$C$ 为候选、$R_j$ 为第 $j$ 份参考：

$$
m(g)=\min\left(\mathrm{count}_C(g),\max_j\mathrm{count}_{R_j}(g)\right).
$$

所以分子计 2，分母仍计 7，一元修正精确率是 $2/7$。继续检查相邻两个词：七个词形成六个 *the the*，参考里一次也没有，二元精确率是 $0/6$。分母没有截短，否则重复的词反而不用付代价。

</div>

<div class="cl-parallel-pair" id="bleu-pair-25" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=2">英文原文 · 2.1 · PDF 第 2 页</a></p>

In Example 1, Candidate 1 achieves a modified unigram precision of 17/18; whereas Candidate 2 achieves a modified unigram precision of 8/14. Similarly, the modified unigram precision in Example 2 is 2/7, even though its standard unigram precision is 7/7.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

例 1 中，候选 1 的修正一元精确率为 17/18，候选 2 为 8/14。同样，例 2 的普通一元精确率虽为 7/7，修正后却只有 2/7。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-26" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1 · PDF 第 3 页</a></p>

Modified n-gram precision is computed similarly for any n: all candidate n-gram counts and their corresponding maximum reference counts are collected. The candidate counts are clipped by their corresponding reference maximum value, summed, and divided by the total number of candidate n-grams. In Example 1, Candidate 1 achieves a modified bigram precision of 10/17, whereas the lower quality Candidate 2 achieves a modified bigram precision of 1/13. In Example 2, the (implausible) candidate achieves a modified bigram precision of 0.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

对任意 $n$，修正精确率的计算方法类似：统计候选中所有 $n$ 元片段的次数和相应的最大参考次数。把候选计数按各自的参考上限截断，求和后除以候选 $n$ 元片段总数。例 1 中，候选 1 的修正二元精确率为 10/17，质量较差的候选 2 为 1/13。例 2 中，那个不合情理的候选的修正二元精确率为 0。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-27" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1 · PDF 第 3 页</a></p>

This sort of modified n-gram precision scoring captures two aspects of translation: adequacy and fluency. A translation using the same words (1-grams) as in the references tends to satisfy adequacy. The longer n-gram matches account for fluency.⁴

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这种修正的 $n$ 元精确率评分捕捉了翻译的两个方面：充分性和流畅性。使用与参考译文相同的词（一元片段），往往有助于满足充分性要求；较长片段的匹配则反映流畅性。⁴

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-28" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1 · PDF 第 3 页</a></p>

**4** BLEU only needs to match human judgment when averaged over a test corpus; scores on individual sentences will often vary from human judgments. For example, a system which produces the fluent phrase “East Asian economy” is penalized heavily on the longer n-gram precisions if all the references happen to read “economy of East Asia.” The key to BLEU’s success is that all systems are treated similarly and multiple human translators with different styles are used, so this effect cancels out in comparisons between systems.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 4** BLEU 只需在测试语料整体平均的意义上符合人的判断，单句分数常与人工评价不同。例如，系统生成了很流畅的“East Asian economy”，但所有参考恰巧都写成“economy of East Asia”，那么长片段精确率就会受到重罚。BLEU 成功的关键在于各系统一视同仁，且使用了风格不同的多位译者，因此比较系统时这种影响会互相抵消。

</div>

</div>

### 2.1.1　成段文本的修正精确率 · Modified n-gram precision on blocks of text

<div class="cl-parallel-pair" id="bleu-pair-29" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1.1 · PDF 第 3 页</a></p>

How do we compute modified n-gram precision on a multi-sentence test set? Although one typically evaluates MT systems on a corpus of entire documents, our basic unit of evaluation is the sentence. A source sentence may translate to many target sentences, in which case we abuse terminology and refer to the corresponding target sentences as a “sentence.” We first compute the n-gram matches sentence by sentence. Next, we add the clipped n-gram counts for all the candidate sentences and divide by the number of candidate n-grams in the test corpus to compute a modified precision score, $p_n$, for the entire test corpus.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

测试集包含多句话时，怎样算修正的 $n$ 元精确率？虽然通常用整篇文档组成的语料库评估机器翻译系统，我们的基本评估单位却是句子。一个源句可能译为好几个目标句；这时我们不妨宽泛地把对应的几个目标句统称为一个“句子”。首先逐句计算 $n$ 元片段的匹配情况。再把所有候选句截断后的 $n$ 元片段计数相加，除以测试语料中候选 $n$ 元片段的总数，算出整份测试语料的修正精确率 $p_n$。

</div>

</div>

$$
p_n=\frac{\sum_{C\in\{\mathrm{Candidates}\}}\sum_{g\in C}\mathrm{Count}_{\mathrm{clip}}(g)}{\sum_{C'\in\{\mathrm{Candidates}\}}\sum_{g'\in C'}\mathrm{Count}(g')}.
$$

上式以 $g$ 和 $g'$ 简记原式中的 $n$-gram 与 $n$-gram′，每句内的内层求和遍历不同的片段类型。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

自设两句已经分好词的译文：

| 句号 | 候选 | 参考 | 一元匹配 | 二元匹配 |
| --- | --- | --- | ---: | ---: |
| 甲 | 请 入场 | 请 依次 入场 | 2/2 | 0/1 |
| 乙 | 明天 上午 九点 准时 到 教室 | 明天 上午 八点 准时 到 会场 | 4/6 | 2/5 |

乙的相邻词中只有“明天 上午”和“准时 到”连着命中。合起来 $p_1=(2+4)/(2+6)=0.75$，$p_2=(0+2)/(1+5)=1/3$。如果直接平均两个一元精确率，会得到约 0.833；那等于让两词短句和六词长句各占一半。也不能跨句把“入场 明天”拼成一个二元片段。

</div>

### 2.1.2　只用修正精确率排序 · Ranking systems using only modified n-gram precision

<div class="cl-parallel-pair" id="bleu-pair-30" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1.2 · PDF 第 3 页</a></p>

To verify that modified n-gram precision distinguishes between very good translations and bad translations, we computed the modified precision numbers on the output of a (good) human translator and a standard (poor) machine translation system using 4 reference translations for each of 127 source sentences. The average precision results are shown in Figure 1.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

为验证修正精确率能否区分极好与很差的译文，我们选了 127 个源句，每句配四份参考译文，分别计算一位（优秀）人工译者和一个常规（较差）机器翻译系统输出的修正精确率。平均精确率如图 1 所示。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=3">论文原件 · 图 1 · PDF 第 3 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 1原件" markdown="block">

![人译与机译从一元到四元的修正精确率对照](../../assets/images/paper-originals/bleu/fig1.webp)

</div>

<figcaption>先看同一组柱子的高度差，再沿横轴看较长片段有多难匹配。</figcaption>
</figure>

<div class="cl-parallel-pair" id="bleu-pair-31" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1.2 · PDF 第 3 页</a></p>

The strong signal differentiating human (high precision) from machine (low precision) is striking. The difference becomes stronger as we go from unigram precision to 4-gram precision. It appears that any single n-gram precision score can distinguish between a good translation and a bad translation.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

区分人译（高精确率）与机译（低精确率）的信号强得惊人。从一元到四元，差异变得更明显。似乎单独用任何一阶的精确率都能把好译文和坏译文区分开来。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-32" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1.2 · PDF 第 3 页</a></p>

To be useful, however, the metric must also reliably distinguish between translations that do not differ so greatly in quality. Furthermore, it must distinguish between two human translations of differing quality. This latter requirement ensures the continued validity of the metric as MT approaches human translation quality.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

然而，指标要有用，还必须能可靠地区分质量差距不那么大的译文。它还得能分辨质量不同的两份人工译文。这后一项要求，保证了当机器翻译接近人译质量时，这一指标仍然有效。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-33" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1.2 · PDF 第 3 页</a></p>

To this end, we obtained a human translation by someone lacking native proficiency in both the source (Chinese) and the target language (English). For comparison, we acquired human translations of the same documents by a native English speaker. We also obtained machine translations by three commercial systems. These five “systems” — two humans and three machines — are scored against two reference professional human translations. The average modified n-gram precision results are shown in Figure 2.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

为此，我们请了一位在源语言（中文）和目标语言（英文）两方面均未达到母语水平的译者提供译文。为了比较，又请一位英语母语者翻译同样的文档。我们也获得了三个商业系统的机器译文。我们用两份专业人工参考译文给这五个“系统”（两人、三机）打分。各阶修正精确率的平均结果见图 2。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=4">论文原件 · 图 2 · PDF 第 4 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 2原件" markdown="block">

![两个人工译本和三个机器系统在不同长度片段上的表现](../../assets/images/paper-originals/bleu/fig2.webp)

</div>

<figcaption>H1、H2 是人译，S1–S3 是机器系统。注意右边的四元精确率整体比一元小得多。</figcaption>
</figure>

<div class="cl-parallel-pair" id="bleu-pair-34" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=3">英文原文 · 2.1.2 · PDF 第 3–4 页</a></p>

Each of these n-gram statistics implies the same ranking: H2 (Human-2) is better than H1 (Human1), and there is a big drop in quality between H1 and S3 (Machine/System-3). S3 appears better than S2 which in turn appears better than S1. Remarkably, this is the same rank order assigned to these “systems” by human judges, as we discuss later. While there seems to be ample signal in any single n-gram precision, it is more robust to combine all these signals into a single number metric.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

各阶统计量都给出同一排序：H2（人译 2）优于 H1（人译 1），从 H1 到 S3（机器系统 3）质量大幅下降。S3 似乎好于 S2，S2 又好于 S1。值得注意的是，正如下文所述，评委给这些“系统”的排序也相同。尽管任何单阶精确率似乎都含有充足的信号，把它们合并成一个数值指标仍更稳健。

</div>

</div>

### 2.1.3　怎样合并各阶精确率 · Combining the modified n-gram precisions

<div class="cl-parallel-pair" id="bleu-pair-35" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.1.3 · PDF 第 4 页</a></p>

How should we combine the modified precisions for the various n-gram sizes? A weighted linear average of the modified precisions resulted in encouraging results for the 5 systems. However, as can be seen in Figure 2, the modified n-gram precision decays roughly exponentially with n: the modified unigram precision is much larger than the modified bigram precision which in turn is much bigger than the modified trigram precision. A reasonable averaging scheme must take this exponential decay into account; a weighted average of the logarithm of modified precisions satisfies this requirement.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

怎样合并长度各异的 $n$ 元片段的修正精确率？加权算术平均在这五个系统上取得了令人鼓舞的结果。不过，从图 2 可以看出，修正精确率随 $n$ 增大而大致按指数衰减：一元远大于二元，二元又远大于三元。合理的平均方案必须考虑这种指数衰减；对修正精确率的对数作加权平均满足这一要求。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-36" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.1.3 · PDF 第 4 页</a></p>

BLEU uses the average logarithm with uniform weights, which is equivalent to using the geometric mean of the modified n-gram precisions.⁵˒⁶ Experimentally, we obtain the best correlation with monolingual human judgments using a maximum n-gram order of 4, although 3-grams and 5-grams give comparable results.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

BLEU 对各阶精确率的对数等权平均，等价于对修正精确率取几何平均。⁵˒⁶ 实验中，最高阶数取 4 时与单语评委的判断相关性最好，取 3 或 5 也得到相近的结果。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-37" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.1.3 · PDF 第 4 页</a></p>

**5** The geometric average is harsh if any of the modified precisions vanish, but this should be an extremely rare event in test corpora of reasonable size (for $N_{max} \leq 4$).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 5** 任何一阶修正精确率为零，几何平均就会很严苛。不过，当测试语料规模合理、最高阶不超过 4 时，这种情况应当极少发生。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-38" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.1.3 · PDF 第 4 页</a></p>

**6** Using the geometric average also yields slightly stronger correlation with human judgments than our best results using an arithmetic average.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 6** 用几何平均，与人工判断的相关性也比我们用算术平均得到的最好结果略强。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

如果把四组高度直接相加，数值较大的一元项容易支配结果。作者改为对各阶精确率取对数后加权平均。一个直观差别是：从 0.4 降至 0.2 和从 0.04 降至 0.02，绝对差相差十倍，但两次都是减半，给对数带来的变化相同。

</div>

### 2.2　句长 · Sentence length

<div class="cl-parallel-pair" id="bleu-pair-39" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.2 · PDF 第 4 页</a></p>

A candidate translation should be neither too long nor too short, and an evaluation metric should enforce this. To some extent, the n-gram precision already accomplishes this. N-gram precision penalizes spurious words in the candidate that do not appear in any of the reference translations. Additionally, modified precision is penalized if a word occurs more frequently in a candidate translation than its maximum reference count. This rewards using a word as many times as warranted and penalizes using a word more times than it occurs in any of the references. However, modified n-gram precision alone fails to enforce the proper translation length, as is illustrated in the short, absurd example below.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

候选译文既不能太长也不能太短，评估指标应该施加这种约束。$n$ 元精确率已经在一定程度上做到了：它会惩罚候选中那些所有参考译文都没有的多余词。如果某个词在候选中出现的次数超过最大参考计数，修正精确率也会下降。这就奖励了适量用词，惩罚了使用次数比任何一份参考译文都多的情况。然而，只靠修正精确率不能保证译文长度合适。下面这条短得荒唐的例子就说明了这一点。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-40" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.2 · PDF 第 4 页</a></p>

Example 3: Candidate: of the

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**例 3，候选：** of the（只剩介词和定冠词）。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-41" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.2 · PDF 第 4 页</a></p>

Reference 1: It is a guide to action that ensures that the military will forever heed Party commands.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 1：** 这是一份行动指南，确保军队永远听从党的命令。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-42" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.2 · PDF 第 4 页</a></p>

Reference 2: It is the guiding principle which guarantees the military forces always being under the command of the Party.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 2：** 这是保证军队始终处于党指挥之下的指导原则。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-43" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.2 · PDF 第 4 页</a></p>

Reference 3: It is the practical guide for the army always to heed the directions of the party.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 3：** 这是供军队始终听从党指示的实用指南。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-44" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.2 · PDF 第 4 页</a></p>

Because this candidate is so short compared to the proper length, one expects to find inflated precisions: the modified unigram precision is 2/2, and the modified bigram precision is 1/1.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

与应有的长度相比，这个候选实在太短，精确率自然会虚高：修正后的一元精确率为 2/2，二元精确率为 1/1。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

这正是开头那句 *of the*。两个词和一个词对都能找到，漏掉的其余内容没有进入精确率的分母。这里两个满分只指一元和二元，不能据此说标准四阶 BLEU 已经满分。

</div>

### 2.2.1　召回率的麻烦 · The trouble with recall

<div class="cl-parallel-pair" id="bleu-pair-45" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=4">英文原文 · 2.2.1 · PDF 第 4 页</a></p>

Traditionally, precision has been paired with recall to overcome such length-related problems. However, BLEU considers multiple reference translations, each of which may use a different word choice to translate the same source word. Furthermore, a good candidate translation will only use (recall) one of these possible choices, but not all. Indeed, recalling all choices leads to a bad translation. Here is an example.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

传统做法是把精确率和召回率配合使用，克服这类长度问题。但 BLEU 考虑多份参考译文，同一个源词在各份参考中可能用不同的词来翻译。好的候选译文只会用到（召回）其中一个选项，而不会全部用上。实际上，召回所有选项反而译得差。例如：

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-46" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.1 · PDF 第 5 页</a></p>

Example 4: Candidate 1: I always invariably perpetually do.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**例 4，候选 1：** 我总是、一贯、永远这样做。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-47" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.1 · PDF 第 5 页</a></p>

Candidate 2: I always do.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**候选 2：** 我总是这样做。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-48" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.1 · PDF 第 5 页</a></p>

Reference 1: I always do.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 1：** 我总是这样做。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-49" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.1 · PDF 第 5 页</a></p>

Reference 2: I invariably do.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 2：** 我一贯这样做。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-50" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.1 · PDF 第 5 页</a></p>

Reference 3: I perpetually do.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**参考 3：** 我永远这样做。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-51" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.1 · PDF 第 5 页</a></p>

The first candidate recalls more words from the references, but is obviously a poorer translation than the second candidate. Thus, naïve recall computed over the set of all reference words is not a good measure. Admittedly, one could align the reference translations to discover synonymous words and compute recall on concepts rather than words. But, given that reference translations vary in length and differ in word order and syntax, such a computation is complicated.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

第一个候选从参考译文召回了更多的词，但显然不如第二个候选。因此，在所有参考词的集合上直接计算召回率并不是好办法。诚然，可以通过对齐参考译文发现同义词，再按概念而不是按词计算召回率。但各参考译文长短不一，语序与句法也不同，这样计算很复杂。

</div>

</div>

### 2.2.2　短译惩罚 · Sentence brevity penalty

<div class="cl-parallel-pair" id="bleu-pair-52" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.2 · PDF 第 5 页</a></p>

Candidate translations longer than their references are already penalized by the modified n-gram precision measure: there is no need to penalize them again. Consequently, we introduce a multiplicative brevity penalty factor. With this brevity penalty in place, a high-scoring candidate translation must now match the reference translations in length, in word choice, and in word order. Note that neither this brevity penalty nor the modified n-gram precision length effect directly considers the source length; instead, they consider the range of reference translation lengths in the target language.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

过长的候选译文已受到修正精确率的惩罚，无须再罚。因此，我们引入一个乘法形式的短译惩罚因子。有了这一惩罚，要获得高分，候选译文在长度、用词、语序上都必须与参考译文匹配。请注意，无论短译惩罚还是修正精确率中的长度效应，都不直接考虑源句长度，而是考察目标语言各参考译文的长度范围。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-53" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.2 · PDF 第 5 页</a></p>

We wish to make the brevity penalty 1.0 when the candidate’s length is the same as any reference translation’s length. For example, if there are three references with lengths 12, 15, and 17 words and the candidate translation is a terse 12 words, we want the brevity penalty to be 1. We call the closest reference sentence length the “best match length.”

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

当候选长度和任一参考译文相同时，我们希望短译惩罚等于 1.0。例如三份参考译文分别为 12、15、17 词，候选译文很精练，只有 12 词，我们希望惩罚因子为 1。我们把与候选长度最接近的参考句长度称为“最佳匹配长度”。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-54" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.2.2 · PDF 第 5 页</a></p>

One consideration remains: if we computed the brevity penalty sentence by sentence and averaged the penalties, then length deviations on short sentences would be punished harshly. Instead, we compute the brevity penalty over the entire corpus to allow some freedom at the sentence level. We first compute the test corpus’ effective reference length, r, by summing the best match lengths for each candidate sentence in the corpus. We choose the brevity penalty to be a decaying exponential in r/c, where c is the total length of the candidate translation corpus.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

还有一点要考虑：若逐句计算短译惩罚再平均，短句上的长度偏差就会受重罚。因此，我们改在整个语料库上计算短译惩罚，给单句留出一些余地。先把语料中各候选句的最佳匹配长度相加，得到测试语料的有效参考长度 $r$。短译惩罚选为随 $r/c$ 指数衰减的函数，其中 $c$ 是候选译文语料的总长度。

</div>

</div>

### 2.3　BLEU 的计算细节 · BLEU details

<div class="cl-parallel-pair" id="bleu-pair-55" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.3 · PDF 第 5 页</a></p>

We take the geometric mean of the test corpus’ modified precision scores and then multiply the result by an exponential brevity penalty factor. Currently, case folding is the only text normalization performed before computing the precision.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们对测试语料各阶修正精确率取几何平均，再乘以一个指数形式的短译惩罚因子。目前计算精确率前所做的文本规范化只有统一大小写。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-56" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.3 · PDF 第 5 页</a></p>

We first compute the geometric average of the modified n-gram precisions, $p_n$, using n-grams up to length N and positive weights $w_n$ summing to one. Next, let c be the length of the candidate translation and r be the effective reference corpus length. We compute the brevity penalty BP,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

首先取长度不超过 $N$ 的 $n$ 元片段，计算各阶修正精确率 $p_n$ 的几何平均，正权重 $w_n$ 之和为 1。然后令 $c$ 为候选译文长度，$r$ 为有效参考语料长度。我们计算短译惩罚 BP：

</div>

</div>

$$
\mathrm{BP}=\begin{cases}1&c>r,\\e^{1-r/c}&c\leq r.\end{cases}
$$

<div class="cl-parallel-pair" id="bleu-pair-57" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.3 · PDF 第 5 页</a></p>

Then,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

然后，

</div>

</div>

$$
\mathrm{BLEU}=\mathrm{BP}\cdot\exp\left(\sum_{n=1}^{N}w_n\log p_n\right).
$$

<div class="cl-parallel-pair" id="bleu-pair-58" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.3 · PDF 第 5 页</a></p>

The ranking behavior is more immediately apparent in the log domain,

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

在对数域中，其排序表现更一目了然：

</div>

</div>

$$
\log\mathrm{BLEU}=\min(1-r/c,0)+\sum_{n=1}^N w_n\log p_n.
$$

<div class="cl-parallel-pair" id="bleu-pair-59" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 2.3 · PDF 第 5 页</a></p>

In our baseline, we use $N=4$ and uniform weights $w_n=1/N$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

在基线设置中，我们取 $N=4$，使用均匀权重 $w_n=1/N$。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=5">论文原件 · 长度惩罚与 BLEU 公式 · PDF 第 5 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="长度惩罚与 BLEU 公式原件" markdown="block">

![原文给出的 BP 分段函数、BLEU 乘积形式和对数形式](../../assets/images/paper-originals/bleu/eq.webp)

</div>

<figcaption>c 是候选总长度；每句挑长度最接近候选句的参考，再把这些参考长度相加，得到 r。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

当 $c>0$ 且各阶精确率都为正，可以把原式写成：

$$
\mathrm{BP}=\exp\left(\min(0,1-r/c)\right),\qquad
\mathrm{BLEU}=\mathrm{BP}\exp\left(\sum_{n=1}^N w_n\log p_n\right).
$$

**把上面两句接着算完。** 原文基线用四阶等权；这里先做二阶等权，便于手算。候选共 $2+6=8$ 词，参考共 $3+6=9$ 词，所以 $\mathrm{BP}=e^{-1/8}\approx0.8825$。几何平均为 $\sqrt{0.75\times(1/3)}=0.5$，二阶 BLEU 约为 **0.4412**，换成百分制记作 44.12。长度惩罚在汇总后算一次，不是给每个短句各打一次折。

如果改回四阶，这个自设例子的三元匹配数已经是 0。未平滑的几何平均因此为 0；实现时要在取对数前处理零值。如果某一阶连候选片段都没有，分母也会是 0，不能把这种情况和“有片段但无匹配”混成一个算式。

</div>

## 3　评估 BLEU · The BLEU Evaluation

<div class="cl-parallel-pair" id="bleu-pair-60" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 3 · PDF 第 5 页</a></p>

The BLEU metric ranges from 0 to 1. Few translations will attain a score of 1 unless they are identical to a reference translation. For this reason, even a human translator will not necessarily score 1. It is important to note that the more reference translations per sentence there are, the higher the score is. Thus, one must be cautious making even “rough” comparisons on evaluations with different numbers of reference translations: on a test corpus of about 500 sentences (40 general news stories), a human translator scored 0.3468 against four references and scored 0.2571 against two references. Table 1 shows the BLEU scores of the 5 systems against two references on this test corpus.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

BLEU 的取值范围为 0 到 1。除非和某份参考译文完全一样，否则很少有译文能得 1 分。正因如此，即使是人工译者也未必得 1 分。要注意，每句话的参考译文越多，分数就越高。因此，对于参考译文数量不同的评估，即使只想做“粗略”比较也要谨慎。在一份约 500 句（40 篇综合新闻）的测试语料上，一位人工译者用四份参考得到 0.3468，用两份得到 0.2571。表 1 给出五个系统在这份测试语料上用两份参考得到的 BLEU 分数。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=6">论文原件 · 表 1 · PDF 第 6 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 1原件" markdown="block">

![500 句汇总，系统 S2 为 0.0829，S3 为 0.0930](../../assets/images/paper-originals/bleu/table1.webp)

</div>

<figcaption>在两份参考的条件下，S3 比 S2 高 0.0101。</figcaption>
</figure>

<div class="cl-parallel-pair" id="bleu-pair-61" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=5">英文原文 · 3 · PDF 第 5 页</a></p>

The MT systems S2 and S3 are very close in this metric. Hence, several questions arise:

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

机器翻译系统 S2 与 S3 在这一指标上非常接近，因此产生了几个问题：

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-62" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 3 · PDF 第 6 页</a></p>

• Is the difference in BLEU metric reliable?

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

• BLEU 指标的差异可靠吗？

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-63" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 3 · PDF 第 6 页</a></p>

• What is the variance of the BLEU score?

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

• BLEU 分数的方差是多少？

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-64" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 3 · PDF 第 6 页</a></p>

• If we were to pick another random set of 500 sentences, would we still judge S3 to be better than S2?

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

• 如果另外随机选取 500 句，我们还会认为 S3 好于 S2 吗？

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-65" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 3 · PDF 第 6 页</a></p>

To answer these questions, we divided the test corpus into 20 blocks of 25 sentences each, and computed the BLEU metric on these blocks individually. We thus have 20 samples of the BLEU metric for each system. We computed the means, variances, and paired t-statistics which are displayed in Table 2. The t-statistic compares each system with its left neighbor in the table. For example, t = 6 for the pair S1 and S2.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

为了回答这些问题，我们把测试语料分成 20 块，每块 25 句，逐块计算 BLEU。这样每个系统都有 20 个 BLEU 样本。我们计算了均值、方差和配对 $t$ 统计量，列于表 2。$t$ 统计量比较每个系统和表中紧靠它左边的系统。比如，S1 和 S2 这一对的 $t=6$。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=6">论文原件 · 表 2 · PDF 第 6 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="表 2原件" markdown="block">

![分成二十块后 S2 均值 0.081，S3 均值 0.090，配对 t 为 3.4](../../assets/images/paper-originals/bleu/table2.webp)

</div>

<figcaption>读 t 行要与左侧相邻系统配对。例如 3.4 比较的是 S3 与 S2。</figcaption>
</figure>

<div class="cl-parallel-pair" id="bleu-pair-66" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 3 · PDF 第 6 页</a></p>

Note that the numbers in Table 1 are the BLEU metric on an aggregate of 500 sentences, but the means in Table 2 are averages of the BLEU metric on aggregates of 25 sentences. As expected, these two sets of results are close for each system and differ only by small finite block size effects. Since a paired t-statistic of 1.7 or above is 95% significant, the differences between the systems’ scores are statistically very significant. The reported variance on 25-sentence blocks serves as an upper bound to the variance of sizeable test sets like the 500 sentence corpus.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

请注意，表 1 的数值是把 500 句合起来算出的 BLEU；表 2 的均值则是每 25 句合起来算一个 BLEU，再把这些分数平均。与预期相符，对每个系统而言，两套结果都很接近，只有分块大小有限造成的细微差异。由于配对 $t$ 统计量达到 1.7 或以上就有 95% 的显著性，各系统分数之差在统计上都很显著。报告的 25 句分块方差，可以作为 500 句语料这种较大测试集的方差上界。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

先汇总再做除法、取对数和长度惩罚，与先算二十个分数再平均，结果一般不相等。分块还有一个用途：把同一批句子交给两个系统，逐块计算分差，检查优势是否稳定。这里的 20 个观察单位是语料块，不是评委，更不是 500 次独立的整套测试。

</div>

> **读表校注**　原文说计算方差，表 2 实际列出的却是标准差（StdDev），平方才是方差。1.7 也不是所有检验通用的临界值。20 个配对差给出 19 个自由度，显著性水平为 0.05 时，单侧临界值约 1.729，双侧约 2.093；表中最小的 3.4 仍超过两者。

<div class="cl-parallel-pair" id="bleu-pair-67" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 3 · PDF 第 6 页</a></p>

How many reference translations do we need? We simulated a single-reference test corpus by randomly selecting one of the 4 reference translations as the single reference for each of the 40 stories. In this way, we ensured a degree of stylistic variation. The systems maintain the same rank order as with multiple references. This outcome suggests that we may use a big test corpus with a single reference translation, provided that the translations are not all from the same translator.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们需要多少份参考译文？我们对 40 篇新闻逐篇从四份参考中随机选择一份作为唯一参考，模拟出一套单参考测试语料。这样就保证了一定程度的风格变化。各系统的排序与多参考条件相同。这一结果提示我们，只要不是所有译文都出自同一位译者，就可能使用规模较大、每篇只配一份参考译文的测试语料。

</div>

</div>

## 4　人工评估 · The Human Evaluation

<div class="cl-parallel-pair" id="bleu-pair-68" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 4 · PDF 第 6 页</a></p>

We had two groups of human judges. The first group, called the monolingual group, consisted of 10 native speakers of English. The second group, called the bilingual group, consisted of 10 native speakers of Chinese who had lived in the United States for the past several years. None of the human judges was a professional translator. The humans judged our 5 standard systems on a Chinese sentence subset extracted at random from our 500 sentence test corpus. We paired each source sentence with each of its 5 translations, for a total of 250 pairs of Chinese source and English translations. We prepared a web page with these translation pairs randomly ordered to disperse the five translations of each source sentence. All judges used this same webpage and saw the sentence pairs in the same order. They rated each translation from 1 (very bad) to 5 (very good). The monolingual group made their judgments based only on the translations’ readability and fluency.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们有两组评委。第一组称为单语组，由 10 位英语母语者组成。第二组称为双语组，由 10 位过去几年一直在美国生活的中文母语者组成。评委中没有专业译者。他们评判五个标准系统对一组中文句子的翻译，这些句子从 500 句测试语料中随机抽出。每个源句分别与它的五个译本配对，共得到 250 对中文源句与英文译文。我们制作了一个网页，随机排列句对，把同一源句的五份译文打散。所有评委使用同一网页，以相同次序看到句对，并为每份译文打 1 分（很差）至 5 分（很好）。单语组仅根据译文的可读性和流畅性判断。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

反过来一除：250 ÷ 5 = **50 个源句**，只抽取了前面 500 句的一部分。英语单语组和中英双语组各 10 人。单语组仅凭英文的可读性和流畅性判断。比较两组的结果时，先看两个人类译本 H2 与 H1。

</div>

<div class="cl-parallel-pair" id="bleu-pair-69" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 4 · PDF 第 6 页</a></p>

As must be expected, some judges were more liberal than others. And some sentences were easier to translate than others. To account for the intrinsic difference between judges and the sentences, we compared each judge’s rating for a sentence across systems. We performed four pairwise t-test comparisons between adjacent systems as ordered by their aggregate average score.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

不出所料，有的评委打分较宽松，有的句子也较容易翻译。为了照顾评委和句子之间原有的差异，我们把每位评委对同一句子在各系统下的评分作比较。按总体平均分排列系统后，我们对相邻系统做了四次两两比较的 $t$ 检验。

</div>

</div>

### 4.1　单语组的两两判断 · Monolingual group pairwise judgments

<div class="cl-parallel-pair" id="bleu-pair-70" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 4.1 · PDF 第 6–7 页</a></p>

Figure 3 shows the mean difference between the scores of two consecutive systems and the 95% confidence interval about the mean. We see that S2 is quite a bit better than S1 (by a mean opinion score difference of 0.326 on the 5-point scale), while S3 is judged a little better (by 0.114). Both differences are significant at the 95% level.⁷ The human H1 is much better than the best system, though a bit worse than human H2. This is not surprising given that H1 is not a native speaker of either Chinese or English, whereas H2 is a native English speaker. Again, the difference between the human translators is significant beyond the 95% level.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 3 给出相邻两个系统之间的平均分差，以及均值的 95% 置信区间。可以看到，S2 比 S1 好不少（五分量表上的平均主观评分相差 0.326），而 S3 则被评为再好一点（相差 0.114）。两项差异在 95% 水平上均显著。⁷ 人译 H1 远好于最好的机器系统，但略逊于人译 H2。考虑到 H1 的母语既不是中文也不是英文，而 H2 的母语是英文，这并不令人意外。两位人工译者的差异同样超过 95% 显著性水平。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-71" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=6">英文原文 · 4.1 · PDF 第 6 页</a></p>

**7** The 95% confidence interval comes from t-test, assuming that the data comes from a T-distribution with N degrees of freedom. N varied from 350 to 470 as some judges have skipped some sentences in their evaluation. Thus, the distribution is close to Gaussian.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 7** 95% 置信区间来自 $t$ 检验，假定数据服从自由度为 $N$ 的 $t$ 分布。由于一些评委在评估中跳过了一些句子，$N$ 从 350 到 470 不等。因此该分布接近高斯分布。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=7">论文原件 · 图 3 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 3原件" markdown="block">

![单语组 H2 减 H1 平均分差 0.535，区间为 0.400 至 0.670](../../assets/images/paper-originals/bleu/fig3.webp)

</div>

<figcaption>单语组的最后一组区间完全在零以上。</figcaption>
</figure>

### 4.2　双语组的两两判断 · Bilingual group pairwise judgments

<div class="cl-parallel-pair" id="bleu-pair-72" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=7">英文原文 · 4.2 · PDF 第 7 页</a></p>

Figure 4 shows the same results for the bilingual group. They also find that S3 is slightly better than S2 (at 95% confidence) though they judge that the human translations are much closer (indistinguishable at 95% confidence), suggesting that the bilinguals tended to focus more on adequacy than on fluency.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 4 给出双语组的对应结果。他们也认为 S3 略优于 S2（置信水平 95%），却认为两份人译接近得多（在 95% 置信水平上无法区分）。这提示双语者可能更看重充分性，而不是流畅性。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=7">论文原件 · 图 4 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 4原件" markdown="block">

![双语组 H2 减 H1 平均分差 0.038，区间为负 0.069 至 0.145](../../assets/images/paper-originals/bleu/fig4.webp)

</div>

<figcaption>双语组的区间跨过零。这不证明两个译本完全等好，只是这次比较不足以清楚地区分它们。</figcaption>
</figure>

## 5　BLEU 与人工评估 · BLEU vs The Human Evaluation

<div class="cl-parallel-pair" id="bleu-pair-73" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=7">英文原文 · 5 · PDF 第 7 页</a></p>

Figure 5 shows a linear regression of the monolingual group scores as a function of the BLEU score over two reference translations for the 5 systems. The high correlation coefficient of 0.99 indicates that BLEU tracks human judgment well. Particularly interesting is how well BLEU distinguishes between S2 and S3 which are quite close. Figure 6 shows the comparable regression results for the bilingual group. The correlation coefficient is 0.96.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

图 5 给出五个系统的线性回归：用基于两份参考译文算出的 BLEU 分数解释单语组的评分。高达 0.99 的相关系数说明 BLEU 很好地反映出人工判断。尤其有意思的是，它能很好地区分相当接近的 S2 和 S3。图 6 展示双语组相应的回归结果，相关系数为 0.96。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=7">论文原件 · 图 5 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 5原件" markdown="block">

![单语组系统分数与 BLEU 的回归，相关系数为 0.99](../../assets/images/paper-originals/bleu/fig5.webp)

</div>

<figcaption>红菱形是实际组评分，蓝点是拟合值。一个系统一个点，并非一句话一个点。</figcaption>
</figure>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=7">论文原件 · 图 6 · PDF 第 7 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 6原件" markdown="block">

![双语组系统分数与 BLEU 的回归，相关系数为 0.96](../../assets/images/paper-originals/bleu/fig6.webp)

</div>

<figcaption>对照图 5，双语组对两个人译系统的评分更接近。</figcaption>
</figure>

<div class="cl-parallel-pair" id="bleu-pair-74" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=7">英文原文 · 5 · PDF 第 7–8 页</a></p>

We now take the worst system as a reference point and compare the BLEU scores with the human judgment scores of the remaining systems relative to the worst system. We took the BLEU, monolingual group, and bilingual group scores for the 5 systems and linearly normalized them by their corresponding range (the maximum and minimum score across the 5 systems). The normalized scores are shown in Figure 7. This figure illustrates the high correlation between the BLEU score and the monolingual group. Of particular interest is the accuracy of BLEU’s estimate of the small difference between S2 and S3 and the larger difference between S3 and H1. The figure also highlights the relatively large gap between MT systems and human translators.⁸ In addition, we surmise that the bilingual group was very forgiving in judging H1 relative to H2 because the monolingual group found a rather large difference in the fluency of their translations.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

现在以表现最差的系统为参照，考察其余系统相对于它的 BLEU 分数和人工评分。对五个系统的 BLEU、单语组和双语组得分，我们分别按各自的取值范围（五个系统中的最高分和最低分）做线性归一化。图 7 给出归一化后的分数，展示 BLEU 与单语组评分的高度相关。尤其引人注意的是，BLEU 对 S2 和 S3 之间的小差距、S3 和 H1 之间的大差距都估得很准。图中还突出了机器翻译系统与人工译者之间较大的鸿沟。⁸ 此外，由于单语组认为两份人译在流畅性上差别相当大，我们推测双语组在拿 H1 与 H2 比较时，对 H1 很宽容。

</div>

</div>

<figure class="paper-original" markdown="block">

<div class="source-label"><a href="https://aclanthology.org/P02-1040.pdf#page=8">论文原件 · 图 7 · PDF 第 8 页</a></div>

<div class="source-viewport" tabindex="0" role="region" aria-label="图 7原件" markdown="block">

![三种评分分别按各自范围归一化后，以 S1 为 0、H2 为 1 比较](../../assets/images/paper-originals/bleu/fig7.webp)

</div>

<figcaption>看 H1 的高度：同样的五个系统，即便总排序相近，对差距的判断也不一样。</figcaption>
</figure>

<div class="cl-parallel-pair" id="bleu-pair-75" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=8">英文原文 · 5 · PDF 第 8 页</a></p>

**8** Crossing this chasm for Chinese-English translation appears to be a significant challenge for the current state-of-the-art systems.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

**注 8** 在中译英上跨过这道鸿沟，对当时最先进的系统似乎是一项重大挑战。

</div>

</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

论文报告的 0.99 和 0.96 是五个系统汇总分的相关系数。它们不能告诉你一句话译对了百分之多少。回看“明天上午九点”那句，哪怕把地点改对了、字面重合再升高，迟到一小时的风险仍然存在。研究时间、人物、否定这类关键信息时，应把这些错误单独标出来，再和 BLEU 一起报告。

</div>

## 6　结论 · Conclusion

<div class="cl-parallel-pair" id="bleu-pair-76" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=8">英文原文 · 6 · PDF 第 8 页</a></p>

We believe that BLEU will accelerate the MT R&D cycle by allowing researchers to rapidly home in on effective modeling ideas. Our belief is reinforced by a recent statistical analysis of BLEU’s correlation with human judgment for translation into English from four quite different languages (Arabic, Chinese, French, Spanish) representing 3 different language families (Papineni et al., 2002)! BLEU’s strength is that it correlates highly with human judgments by averaging out individual sentence judgment errors over a test corpus rather than attempting to divine the exact human judgment for every sentence: quantity leads to quality.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们相信，BLEU 能让研究者迅速锁定有效的建模思路，从而缩短机器翻译研发周期。最近，有研究统计分析了将四种差别很大、分属三个语系的语言（阿拉伯语、汉语、法语、西班牙语）译为英语时 BLEU 与人工判断的相关性，进一步增强了我们的信心（Papineni 等，2002）！BLEU 的长处在于，它并不试图逐句猜中人的确切判断，而是在测试语料上把单句判断误差平均掉，从而与人工判断高度相关：量带来了质。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-77" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=8">英文原文 · 6 · PDF 第 8 页</a></p>

Finally, since MT and summarization can both be viewed as natural language generation from a textual context, we believe BLEU could be adapted to evaluating summarization or similar NLG tasks.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

最后，既然机器翻译和摘要都可以看成从文本语境生成自然语言，我们认为 BLEU 可以经过改造，用来评估摘要或类似的自然语言生成任务。

</div>

</div>

## 致谢　Acknowledgments

<div class="cl-parallel-pair" id="bleu-pair-78" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=8">英文原文 · 致谢 · PDF 第 8 页</a></p>

Acknowledgments This work was partially supported by the Defense Advanced Research Projects Agency and monitored by SPAWAR under contract No. N66001-99-2-8916. The views and findings contained in this material are those of the authors and do not necessarily reflect the position of policy of the Government and no official endorsement should be inferred.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本研究得到美国国防高级研究计划局的部分资助，由 SPAWAR 依据合同 N66001-99-2-8916 监督。文中观点和发现属于作者，未必反映政府的立场或政策，也不应据此推断得到任何官方认可。

</div>

</div>

<div class="cl-parallel-pair" id="bleu-pair-79" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/P02-1040.pdf#page=8">英文原文 · 致谢 · PDF 第 8 页</a></p>

We gratefully acknowledge comments about the geometric mean by John Makhoul of BBN and discussions with George Doddington of NIST. We especially wish to thank our colleagues who served in the monolingual and bilingual judge pools for their perseverance in judging the output of Chinese-English MT systems.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

感谢 BBN 的 John Makhoul 就几何平均提出意见，感谢与 NIST 的 George Doddington 的讨论。我们尤其感谢担任单语组和双语组评委的同事，感谢他们坚持不懈地评判中英机器翻译系统的输出。

</div>

</div>

<details><summary>自测：给同一份候选增加一份长度完全相同、措辞不同的参考，BLEU 一定提高吗？</summary><p>不一定。各片段的匹配上限不会降低；若新参考与原参考同长，长度惩罚不变。但若它没提供新的有效匹配，分数仍可原地不动。比较不同系统时要固定参考集合、分词、大小写、阶数和平滑规则。</p></details>

**来源与许可**　Kishore Papineni, Salim Roukos, Todd Ward & Wei-Jing Zhu (2002). *ACL 2002*, 311–318. [*BLEU: a Method for Automatic Evaluation of Machine Translation*](https://aclanthology.org/P02-1040/). [论文原件](https://aclanthology.org/P02-1040.pdf) © 2002 Association for Computational Linguistics。依 [ACL 许可说明](https://aclanthology.org/faq/copyright/)，本页英文、原图表、公式及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业性使用、相同方式共享，不适用仓库的 MIT 许可。英文按原版校正扫描识别及断行，图表裁自原页，中文为课程译注，并非作者或 ACL 的官方译本。

[返回 20 篇经典论文](../index.md)
