---
hide:
  - navigation
search:
  boost: 0.22
---

# Church：怎样为一句话选出最可能的词性序列？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*A Stochastic Parts Program and Noun Phrase Parser for Unrestricted Text*

Kenneth Ward Church · ANLP 1988 · 136–143 · [原文 PDF](https://aclanthology.org/A88-1019.pdf) · [出版记录](https://aclanthology.org/A88-1019/) · [论文索引](../../paper-library.md)

[先看 I see a bird 的八条路径](#paths){ .paper-jump }

<span class="paper-scope">引言至第 6 节正文对读 · 含脚注、逐步搜索分数与原表。参考文献、附录新闻样本见原刊第 142–143 页。</span>

</div>

## 引言：table 是名词，还是动词？ { #tagging }

[原文定位 · 原刊第 136 页 · PDF 第 1 页](https://aclanthology.org/A88-1019.pdf#page=1)

<div class="cl-parallel-pair" id="pair-1">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>It is well-known that part of speech depends on context. The word “table,” for example, can be a verb in some contexts (e.g., “He will table the motion”) and a noun in others (e.g., “The table is ready”). A program has been written which tags each word in an input sentence with the most likely part of speech. The program produces the following output for the two “table” sentences just mentioned:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>众所周知，词性取决于上下文。例如，table 在某些语境中是动词（如 He will table the motion），在另一些语境中则是名词（如 The table is ready）。我们编写了一个程序，为输入句子里的每个词标出最可能的词性。对刚才这两个含有 table 的句子，程序的输出如下：</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-2">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>He/PPS will/MD table/VB the/AT motion/NN ./.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>他／主语代词　将／情态动词　搁置／动词原形　该／冠词　动议／名词　。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-3">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>The/AT table/NN is/BEZ ready/JJ ./.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>这张／冠词　桌子／名词　已是／系动词　备妥的／形容词　。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-18">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>(PPS = subject pronoun; MD = modal; VB = verb (no inflection); AT = article; NN = noun; BEZ = present 3rd sg form of “to be”; JJ = adjective; notation is borrowed from [Francis and Kucera, pp. 6-8])</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>（PPS＝主语代词；MD＝情态动词；VB＝动词原形；AT＝冠词；NN＝名词；BEZ＝be 的现在时第三人称单数形式；JJ＝形容词。记号借自 Francis 和 Kucera，第 6–8 页。）</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

标记跟在英文词后面，中文栏是逐词释义，不把英语标签硬套作汉语词类。第一句按美式用法译作“他将搁置该动议”，第二句可通顺地译作“桌子已经摆好了”。如果词典只给 table 留一个固定标签，二者必错其一。

</div>

<div class="cl-parallel-pair" id="pair-19">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>Part of speech tagging is an important practical problem with potential applications in many areas including speech synthesis, speech recognition, spelling correction, proof-reading, query answering, machine translation and searching large text data bases (e.g., patents, newspapers). The author is particularly interested in speech synthesis applications, where it is clear that pronunciation sometimes depends on part of speech. Consider the following three examples where pronunciation depends on part of speech. First, there are words like “wind” where the noun has a different vowel than the verb. That is, the noun “wind” has a short vowel as in “the wind is strong,” whereas the verb “wind” has a long vowel as in “Don’t forget to wind your watch.” Secondly, the pronoun “that” is stressed as in “Did you see THAT?” unlike the complementizer “that,” as in “It is a shame that he’s leaving.” Thirdly, note the difference between “oily FLUID” and “TRANSMISSION fluid”; as a general rule, an adjective-noun sequence such as “oily FLUID” is typically stressed on the right whereas a noun-noun sequence such as “TRANSMISSION fluid” is typically stressed on the left. These are but three of the many constructions which would sound more natural if the synthesizer had access to accurate part of speech information.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>词性标注是个重要的实际问题，可能应用于语音合成、语音识别、拼写纠错、校对、问答、机器翻译以及大型文本数据库（例如专利和报纸）的检索等诸多领域。作者特别关注语音合成，因为发音有时显然取决于词性。请看三个例子。第一，像 wind 这样的词，作名词和动词时元音不同。作名词时是短元音，如 the wind is strong（风很大）；作动词时是长元音，如 Don’t forget to wind your watch（别忘了给表上弦）。第二，作代词的 that 要重读，如 Did you see THAT?（你看见那个了吗？）；作补语标记的 that 则不同，如 It is a shame that he’s leaving（他要走了，真可惜）。第三，请注意 oily FLUID（油状液体）与 TRANSMISSION fluid（变速箱油）的区别。一般说来，前者这样的形容词加名词组合重音往往在右，后者这样的名词加名词组合重音往往在左。能用上准确的词性信息，合成器读许多结构都会更自然，以上只是三例。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-20">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>Perhaps the most important application of tagging programs is as a tool for future research. A number of large projects such as [Cobuild] have recently been collecting large corpora (10-1000 million words) in order to better describe how language is actually used in practice:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>标注程序最重要的用途或许是充当今后研究的工具。近来，COBUILD 等若干大型项目一直在搜集大规模语料，规模从一千万到十亿词不等，以便更好地描述语言在实践中的实际用法：</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-21">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>“For the first time, a dictionary has been compiled by the thorough examination of representative group of English texts, spoken and written, running to many millions of words. This means that in addition to all the tools of the conventional dictionary makers... the dictionary is based on hard, measureable evidence.” [Cobuild, p. xv]</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>“这一次，词典的编纂首次建立在对数百万词、有代表性的英语口语和书面语文本的全面考察之上。这意味着，除了传统词典编纂者使用的全部工具之外……这部词典还以确凿、可度量的证据为基础。”［COBUILD，第 xv 页］</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-22">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>It is likely that there will be more and more research projects collecting larger and larger corpora. A reliable parts program might greatly enhance the value of these corpora to many of these researchers.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>今后很可能有越来越多的研究项目搜集规模越来越大的语料。对其中许多研究者而言，一个可靠的词性标注程序或许能大大提高这些语料的价值。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-4">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-23">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>Program performance is encouraging (95-99% “correct”, depending on the definition of “correct”). A small 400 word sample is presented in the Appendix, and is judged to be 99.5% correct. It is surprising that a local “bottom-up” approach can perform so well. Most errors are attributable to defects in the lexicon; remarkably few errors are related to the inadequacies of the extremely over-simplified grammar (a trigram model). Apparently, “long distance” dependences are not very important, at least most of the time.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>程序的表现令人鼓舞（“正确率”为 95%–99%，取决于怎样界定“正确”）。附录给出了一份 400 词的小样本，经评判正确率为 99.5%。局部的“自下而上”方法竟能表现得如此好，令人意外。大多数错误可归因于词库的缺陷；这个极度简化的语法（三元模型）虽有不足，由此引起的错误却少得出奇。看来“长距离”依存并不十分重要，至少大多数时候如此。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-24">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>One might have thought that ngram models weren’t adequate for the task since it is well-known that they are inadequate for determining grammaticality:<br>“We find that no finite-state Markov process that produces symbols with transition from state to state can serve as an English grammar. Furthermore, the particular subclass of such processes that produce n-order statistical approximations to English do not come closer, with increasing n, to matching the output of an English grammar.” [Chomsky, p. 113]</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>人们本会以为 n 元模型不能胜任，因为众所周知，它不足以判定句子是否合乎语法：<br>“我们的发现是，任何在状态转换时生成符号的有限状态马尔可夫过程，都无法充当英语语法。进一步说，其中生成英语 n 阶统计近似的那一类特殊过程，也不会随着 n 增大而更接近英语语法生成的结果。”［Chomsky，第 113 页］</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-25">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>Chomsky’s conclusion was based on the observation that constructions such as:<br>If S₁ then S₂.<br>Either S₃, or S₄.<br>The man who said that S₅, is arriving today.<br>have long distance dependencies that span across any fixed length window n. Thus, ngram models are clearly inadequate for many natural language applications. However, for the tagging application, the ngram approximation may be acceptable since long distance dependencies do not seem to be very important.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>乔姆斯基的结论基于这样的观察：下列结构中存在跨越任意固定长度窗口 n 的长距离依存。<br>如果 S₁，那么 S₂。<br>要么 S₃，要么 S₄。<br>那位说过 S₅ 的男子今天到达。<br>因此，n 元模型显然不能胜任许多自然语言应用。但对词性标注而言，长距离依存似乎并不十分要紧，所以这种近似或许可行。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

在 If 后面塞进一个很长的从句，固定窗口就可能看不见 If，却仍能根据紧挨着 table 的 will 给 table 标动词。两段讨论的问题不同：一个模型能否刻画所有合法句子，与它能否在常见文本上标对多数词，并不等价。附录的小样本也不能替所有体裁作保证。

</div>

<div class="cl-parallel-pair" id="pair-26">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>Statistical ngram models were quite popular in the 1950s, and have been regaining popularity over the past few years. The IBM speech group is perhaps the strongest advocate of ngram methods, especially in other applications such as speech recognition. Robert Mercer (private communication, 1982) has experimented with the tagging application, using a restricted corpus (laser patents) and small vocabulary (1000 words). Another group of researchers working in Lancaster around the same time, Leech, Garside and Atwell, also found ngram models highly effective; they report 96.7% success in automatically tagging the LOB Corpus, using a bigram model modified with heuristics to cope with more important trigrams. The present work developed independently from the LOB project.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>统计 n 元模型在 20 世纪 50 年代很流行，近几年又逐渐流行起来。IBM 语音小组或许是这种方法最有力的倡导者，尤其是在语音识别等其他应用中。Robert Mercer（1982 年私人通信）曾用限定领域的语料（激光专利）和小词表（1,000 词）做标注实验。大约同时在兰开斯特工作的另一组研究者 Leech、Garside 和 Atwell 也发现这种模型十分有效。他们用启发式规则改进二元模型，以处理较重要的三元组合，报告在 LOB 语料库上自动标注的成功率为 96.7%。本研究独立于 LOB 项目开展。</p>
</div>
</div>

## §1 词汇歧义到底有多难？ { #rules }

<div class="cl-parallel-pair" id="pair-27">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>Many people who have not worked in computational linguistics have a strong intuition that lexical ambiguity is usually not much of a problem. It is commonly believed that most words have just one part of speech, and that the few exceptions such as “table” are easily disambiguated by context in most cases. In contrast, most experts in computational linguists have found lexical ambiguity to be a major issue; it is said that practically any content word can be used as a noun, verb or adjective,¹ and that local context is not always adequate to disambiguate. Introductory texts are full of ambiguous sentences such as<br>Time flies like an arrow.<br>Flying planes can be dangerous.<br>where no amount of syntactic parsing will help. These examples are generally taken to indicate that the parser must allow for multiple possibilities and that grammar formalisms such as LR(k) are inadequate for natural language since these formalisms cannot cope with ambiguity. This argument was behind a large set of objections to Marcus’ “LR(k)-like” Deterministic Parser.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>不少没做过计算语言学的人直觉上很确信，词汇歧义通常不是什么大问题。人们普遍相信，大多数词只有一种词性，少数例外如 table 通常也很容易靠上下文消歧。相反，大多数计算语言学专家都发现，词汇歧义是个大问题；据说，几乎任何实词都能用作名词、动词或形容词，¹ 局部语境又并不总是足以消歧。入门教材中充满了这样的歧义句：<br>Time flies like an arrow.（如：时光如箭飞逝。）<br>Flying planes can be dangerous.（驾驶飞机可能很危险；飞行中的飞机可能很危险。）<br>再多的句法分析也无济于事。人们通常据此认为，分析器必须容纳多种可能，而 LR(k) 等语法形式体系无法处理歧义，因而不足以处理自然语言。许多反对 Marcus 的“类 LR(k)”确定性分析器的意见，就源自这一论证。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-28">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>1. From an information theory point of view, one can quantify ambiguity in bits. In the case of the Brown Tagged Corpus, the lexical entropy, the conditional entropy of the part of speech given the word is about 0.25 bits per part of speech. This is considerably smaller than the contextual entropy, the conditional entropy of the part of speech given the next two parts of speech. This entropy is estimated to be about 2 bits per part of speech.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 1：从信息论的角度，可以用比特量化歧义。在带标注的 Brown 语料库中，词汇熵，也就是给定一个词时其词性的条件熵，约为每个词性 0.25 比特。这远低于上下文熵，即给定后两个词性时当前词性的条件熵。后者估计约为每个词性 2 比特。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-29">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>Although it is clear that an expert in computational linguistics can dream up arbitrarily hard sentences, it may be, as Marcus suggested, that most texts are not very hard in practice. Recall that Marcus hypothesized most decisions can be resolved by the parser within a small window (i.e., three buffer cells), and there are only a few problematic cases where the parser becomes confused. He called these confusing cases “garden paths,” by analogy with the famous example:<br>The horse raced past the barn fell.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>计算语言学专家显然可以想出任意难的句子，可正如 Marcus 所说，实际中大多数文本或许并不很难。回想一下，Marcus 假设，分析器用一个很小的窗口（即三个缓冲单元）就能作出大多数决定，只有少数棘手情形会使它迷惑。他把这些令人迷惑的情形称作“花园路径”，类比的是这个著名例子：<br>那匹被人驱赶着跑过谷仓的马倒下了。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

读到 raced，容易以为“马跑过了谷仓”，于是句末的 fell 就没有位置了。试着补回 The horse **that was** raced past the barn fell：raced 引出的部分修饰 horse，真正的谓语是 fell。词性和句法分析正确与否，会直接影响我们读到的故事。

</div>

<div class="cl-parallel-pair" id="pair-30">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>With just a few exceptions such as these “garden paths,” Marcus assumes, there is almost always a unique “best” interpretation which can be found with very limited resources. The proposed stochastic approach is largely compatible with this; the proposed approach assumes that it is almost always sufficient to assign each word a unique “best” part of speech (and this can be accomplished with a very efficient linear time dynamic programming algorithm). After reading introductory discussions of “Flying planes can be dangerous,” one might have expected that lexical ambiguity was so pervasive that it would be hopeless to try to assign just one part of speech to each word and in just one linear time pass over the input words.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>Marcus 假定，除了少数这类“花园路径”以外，几乎总有唯一的“最佳”解释，用很有限的资源便能找到。本文提出的概率方法与此基本相容：它假定，几乎总是只需给每个词分配一个唯一的“最佳”词性，而这可以用非常高效的线性时间动态规划算法来完成。看过入门教材对 Flying planes can be dangerous 的讨论，人们或许原以为词汇歧义如此普遍，想要只用线性时间扫描一遍输入，给每个词仅指定一种词性，是毫无指望的。</p>
</div>
</div>

## §2 词汇消歧规则：不常见就能排除吗？ { #lexical-rules }

<div class="cl-parallel-pair" id="pair-31">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>However, the proposed stochastic method is considerably simpler than what Marcus had in mind. His thesis parser used considerably more syntax than the proposed stochastic method. Consider the following pair described in [Marcus]:<br>Have/VB [the students who missed the exam] TAKE the exam today. (imperative)<br>Have/AUX [the students who missed the exam] TAKEN the exam today? (question)</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>不过，本文提出的概率方法比 Marcus 设想的简单得多。他学位论文中的分析器所用的句法知识要多得多。来看 Marcus 描述的下面一对句子：<br>让［那些错过考试的学生］今天参加考试。（祈使句）<br>［那些错过考试的学生］今天参加过考试了吗？（疑问句）</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-32">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>where it appears that the parser needs to look past an arbitrarily long noun phrase in order to correctly analyze “have,” which could be either a tenseless main verb (imperative) or a tensed auxiliary verb (question). Marcus’ rather unusual example can no longer be handled by Fidditch, a more recent Marcus-style parser with very large coverage. In order to obtain such large coverage, Fidditch has had to take a more robust/modest view of lexical disambiguation. Whereas Marcus’ Parsifal program distinguished patterns such as “have NP tenseless” and “have NP past-participle,” most of Fidditch’s diagnostic rules are less ambitious and look only for the start of a noun phrase and do not attempt to look past an arbitrarily long noun phrase. For example, Fidditch has the following lexical disambiguation rule:<br>(defrule n+prep!<br>" &gt; [**n+prep] != n [npstarters]")</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>这里的 have 可能是不带时态的主要动词（祈使句），也可能是带时态的助动词（疑问句）。要分析正确，分析器似乎得越过任意长的名词短语，看到后面的词。Fidditch 是较新、覆盖面很广的 Marcus 式分析器，却已经处理不了 Marcus 这个颇不寻常的例子了。为了取得这样广的覆盖面，Fidditch 不得不以更稳健、更有限的方式处理词汇消歧。Marcus 的 Parsifal 程序会区分“have＋名词短语＋无时态形式”和“have＋名词短语＋过去分词”等模式，Fidditch 的多数判别规则却只寻找名词短语的开头，不试图越过任意长的名词短语。例如，它有如下消歧规则：<br>规则 n+prep!：在能开启名词短语的词之前，名词与介词两可的词排除名词分析。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-33">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>which says that a preposition is more likely than a noun before a noun phrase. More precisely, the rule says that if a noun/preposition ambiguous word (e.g., “out”) is followed by something that starts a noun phrase (e.g., a determiner), then rule out the noun possibility. This type of lexical diagnostic rule can be captured with bigram and trigram statistics; it turns out that the sequence ...preposition determiner... is much more common in the Brown Corpus (43924 observations) than the sequence ...noun determiner... (1135 observations). Most lexical disambiguation rules in Fidditch can be reformulated in terms of bigram and trigram statistics in this way. Moreover, it is worth doing so, because bigram and trigram statistics are much easier to obtain than Fidditch-type disambiguation rules, which are extremely tedious to program, test and debug.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>意思是说，在名词短语前面，介词比名词更可能出现。确切地说，一个名词、介词两可的词（如 out）后面如果跟着能开启名词短语的成分（如限定词），就排除名词这一可能。这类词汇判别规则可用二元、三元统计来表达。Brown 语料库中，“……介词 限定词……”（43,924 次）确实远比“……名词 限定词……”（1,135 次）常见。Fidditch 的多数词汇消歧规则都可以这样改写，而且值得这样做，因为统计二元组、三元组比获取这类规则容易得多。给这些规则编程、测试、调试极为繁琐。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-5">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-34">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>If every possibility in the dictionary must be given equal weight, parsing is very difficult. Dictionaries tend to focus on what is possible, not on what is likely. Consider the trivial sentence, “I see a bird.” For all practical purposes, every word in the sentence is unambiguous. According to [Francis and Kucera], the word “I” appears as a pronoun (PPLS) in 5837 out of 5838 observations (∼100%), “see” appears as a verb in 771 out of 772 observations (∼100%), “a” appears as an article in 23013 out of 23019 observations (∼100%) and “bird” appears as a noun in 26 out of 26 observations (100%). However, according to Webster’s Seventh New Collegiate Dictionary, every word is ambiguous. In addition to the desired assignments of tags, the first three words are listed as nouns and the last as an intransitive verb. One might hope that these spurious assignments could be ruled out by the parser as syntactically ill-formed. Unfortunately, this is unlikely to work. If the parser is going to accept noun phrases of the form:<br>[NP [N city] [N school] [N committee] [N meeting]]<br>then it can’t rule out<br>[NP [N I] [N see] [N a] [N bird]]</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>如果必须给词典里的每一种可能相同的权重，句法分析就很困难。词典往往关注什么是可能的，而非什么更有可能。举个极简单的例子：“我看见一只鸟。”在实际使用中，这句话每个词都可以说没有歧义。据 Francis 和 Kucera 统计，I 在 5,838 次中有 5,837 次作代词（PPLS，约 100%），see 在 772 次中有 771 次作动词（约 100%），a 在 23,019 次中有 23,013 次作冠词（约 100%），bird 则 26 次全作名词（100%）。然而据《韦氏新大学词典》第七版，每个词都有歧义。除了我们期望的标签，前三个词都列有名词用法，最后一个则可作不及物动词。人们或许希望分析器以不合句法为由排除这些虚假的指派。可惜这不大可能奏效。分析器若接受如下形式的名词短语：<br>［名词短语［名词 市］［名词 学校］［名词 委员会］［名词 会议］］<br>那它就不能排除<br>［名词短语［名词 I］［名词 see］［名词 a］［名词 bird］］</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-35">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>Similarly, the parser probably also has to accept “bird” as an intransitive verb, since there is nothing syntactically wrong with:<br>[S [NP [N I] [N see] [N a]] [VP [V bird]]]<br>These part of speech assignments aren’t wrong; they are just extremely improbable.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>同样，分析器大概也得接受 bird 作不及物动词，因为下面的结构在句法上没有什么不对：<br>［句［名词短语［名词 I］［名词 see］［名词 a］］［动词短语［动词 bird］］］<br>这些词性指派并不错，只是极不可能。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

原刊第 138 页把 I 作代词的标签印为 PPLS；第 139 页表格和实际路径都用 PPSS。后面的计算以表格为准。别把这里表示短语的 NP，和表里表示专名的 NP 混为一谈。

</div>

## §3：给定词，和给定上下文，分别怎么算？ { #lexical }

[原文定位 · 原刊第 139 页左栏 · PDF 第 4 页](https://aclanthology.org/A88-1019.pdf#page=4)

<div class="cl-parallel-pair" id="pair-6">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-36">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>(PPSS = pronoun; NP = proper noun; VB = verb; UH = interjection; IN = preposition; AT = article; NN = noun)</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>（PPSS＝代词；NP＝专有名词；VB＝动词；UH＝感叹词；IN＝介词；AT＝冠词；NN＝名词。）</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-7">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>The lexical probabilities are estimated in the obvious way. For example, the probability that “I” is a pronoun, Prob(PPSS|“I”), is estimated as the freq(PPSS | “I”)/freq(“I”) or 5837/5838. The probability that “see” is a verb is estimated to be 771/772. The other lexical probability estimates follow the same pattern.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>词汇概率的估计方法很直接。比如 I 是代词的概率 Prob(PPSS | “I”)，用 I 被标作 PPSS 的次数除以 I 出现的次数，即 5837/5838。see 是动词的概率估计为 771/772。其他词汇概率同理。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-8">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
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
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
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
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>Each of the eight sequences are then scored by the product of the lexical probabilities and the contextual probabilities, and the best sequence is selected. In this case, the first sequence is by far the best.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>然后用词汇概率与上下文概率的乘积给八条序列分别计分，选出最优序列。在这个例子中，第一条显著优于其他序列。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-11">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-37">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>Find all assignments of parts of speech to “bird” and score the partial sequence. Henceforth, all scores are to be interpreted as log probabilities.<br>(-4.848072 "NN")</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>找出 bird 的所有词性指派，给这段尚未完成的序列计分。下文的所有分数都解释为对数概率。<br>(-4.848072 "NN")</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-38">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>Find all assignments of parts of speech to “a” and score. At this point, there are two paths:<br>(-7.4453945 "AT" "NN")<br>(-15.01957 "IN" "NN")</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>找出 a 的所有词性指派并计分。这时有两条路径：<br>(-7.4453945 "AT" "NN")<br>(-15.01957 "IN" "NN")</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-39">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>Now, find assignments of “see” and score. At this point, the number of paths seem to be growing exponentially.<br>(-10.1914 "VB" "AT" "NN")<br>(-18.54318 "VB" "IN" "NN")<br>(-29.974142 "UH" "AT" "NN")<br>(-36.53299 "UH" "IN" "NN")</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>现在找出 see 的词性指派并计分。此时路径数看起来正按指数增长。<br>(-10.1914 "VB" "AT" "NN")<br>(-18.54318 "VB" "IN" "NN")<br>(-29.974142 "UH" "AT" "NN")<br>(-36.53299 "UH" "IN" "NN")</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-40">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>Now, find assignments of “I” and score. Note, however, that it is no longer necessary to hypothesize that “a” might be a French preposition IN because all four paths, PPSS VB IN NN, NN VB IN NN, PPSS UH IN NN and NP UH AT NN score less well than some other path and there is no way that any additional input could make any difference. In particular, the path, PPSS VB IN NN scores less well than the path PPSS VB AT NN, and additional input will not help PPSS VB IN NN because the contextual scoring function has a limited window of three parts of speech, and that is not enough to see past the existing PPSS and VB.<br>(-12.927581 "PPSS" "VB" "AT" "NN")<br>(-24.177242 "NP" "VB" "AT" "NN")<br>(-35.667458 "PPSS" "UH" "AT" "NN")<br>(-44.33943 "NP" "UH" "AT" "NN")</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>现在找出 I 的词性指派并计分。但请注意，不必再假设 a 可能是法语介词 IN 了，因为 PPSS VB IN NN、NN VB IN NN、PPSS UH IN NN 和 NP UH AT NN 这四条路径各自都比某条别的路径得分低，增加任何输入也改变不了这一点。特别是，PPSS VB IN NN 的分数低于 PPSS VB AT NN；增加输入也帮不了前者，因为上下文计分函数只有三个词性的窗口，不足以越过已有的 PPSS 和 VB。<br>(-12.927581 "PPSS" "VB" "AT" "NN")<br>(-24.177242 "NP" "VB" "AT" "NN")<br>(-35.667458 "PPSS" "UH" "AT" "NN")<br>(-44.33943 "NP" "UH" "AT" "NN")</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

这里要对照上一张八行表读。原刊第 140 页正文列出的第二条以 NN 起头、第四条含 AT，与表和保留结果不一致。按作者“排除 IN”的推理，被淘汰的应是原表第 2、4、6、8 行，即每一对中第三位为 IN 的那条。上方译文照录原刊，纠读仅在这里说明。

</div>

<div class="cl-parallel-pair" id="pair-41">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>The search continues two more iterations, assuming blank parts of speech for words out of range.<br>(-13.262333 "" "PPSS" "VB" "AT" "NN")<br>(-26.5196 "" "NP" "VB" "AT" "NN")</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>搜索再迭代两次，假设超出范围的词具有空白词性。<br>(-13.262333 "" "PPSS" "VB" "AT" "NN")<br>(-26.5196 "" "NP" "VB" "AT" "NN")</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-42">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>Finally, the result is: PPSS VB AT NN.<br>(-12.262333 "" "" "PPSS" "VB" "AT" "NN")<br>The final result is: I/PPSS see/VB a/AT bird/NN.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>最后得到 PPSS VB AT NN。<br>(-12.262333 "" "" "PPSS" "VB" "AT" "NN")<br>最终结果为：I／代词 see／动词 a／冠词 bird／名词。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-43">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>A slightly more interesting example is: “Can they can cans.”<br>cans<br>(-5.456845 "NNS")<br>can<br>(-12.603266 "NN" "NNS")<br>(-15.935471 "VB" "NNS")<br>(-15.946739 "MD" "NNS")<br>they<br>(-18.02618 "PPSS" "MD" "NNS")<br>(-18.779934 "PPSS" "VB" "NNS")<br>(-21.411636 "PPSS" "NN" "NNS")<br>can<br>(-21.766554 "MD" "PPSS" "VB" "NNS")<br>(-26.45485 "NN" "PPSS" "MD" "NNS")<br>(-28.306572 "VB" "PPSS" "MD" "NNS")<br>(-21.932137 "" "MD" "PPSS" "VB" "NNS")<br>(-30.170452 "" "VB" "PPSS" "MD" "NNS")<br>(-31.453785 "" "NN" "PPSS" "MD" "NNS")<br>And the result is: Can/MD they/PPSS can/VB cans/NNS<br>(-20.932137 "" "" "MD" "PPSS" "VB" "NNS")</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>再看一个略有趣些的例子：“他们能把罐子装罐吗？”<br>cans<br>(-5.456845 "NNS")<br>can<br>(-12.603266 "NN" "NNS")<br>(-15.935471 "VB" "NNS")<br>(-15.946739 "MD" "NNS")<br>they<br>(-18.02618 "PPSS" "MD" "NNS")<br>(-18.779934 "PPSS" "VB" "NNS")<br>(-21.411636 "PPSS" "NN" "NNS")<br>can<br>(-21.766554 "MD" "PPSS" "VB" "NNS")<br>(-26.45485 "NN" "PPSS" "MD" "NNS")<br>(-28.306572 "VB" "PPSS" "MD" "NNS")<br>(-21.932137 "" "MD" "PPSS" "VB" "NNS")<br>(-30.170452 "" "VB" "PPSS" "MD" "NNS")<br>(-31.453785 "" "NN" "PPSS" "MD" "NNS")<br>结果为：Can／情态动词 they／代词 can／动词 cans／复数名词。<br>(-20.932137 "" "" "MD" "PPSS" "VB" "NNS")</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

只读到句尾的 can cans，得分最高的是 NN NNS（−12.603266）；读完整句，第二个 can 却取 VB。若在第一步只留当时最高分，正确答案就没机会出现了。两组末轮分数均照原刊抄录，最后一步比前一步高 1，文中未交代这一边界计分细节；不能据此把这个增量解释为一个普通概率的对数。

</div>

## §4：有了词性，哪里应该加括号？ { #boundaries }

[原文定位 · 原刊第 140–141 页 · PDF 第 5 页](https://aclanthology.org/A88-1019.pdf#page=5)

<div class="cl-parallel-pair" id="pair-12">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>Similar stochastic methods have been applied to locate simple noun phrases with very high accuracy. The program inserts brackets into a sequence of parts of speech, producing output such as:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>我们将类似的统计方法用于定位简单名词短语，取得了很高的准确度。程序在词性序列中插入括号，输出示例如下：</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-44">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>[A/AT former/AP top/NN aide/NN] to/IN [Attorney/NP General/NP Edwin/NP Meese/NP] interceded/VBD to/TO extend/VB [an/AT aircraft/NN company/NN [business/NN] with/IN [a/AT lobbyist/NN] [who/WPS] worked/VBD for/IN [the/AT defense/NN contractor/NN] ,/, according/IN to/IN [a/AT published/VBN report/NN] ./.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>据［一篇已发表的报道］，［司法部长埃德温·米斯］的［一位前高级助理］出面斡旋，以延长［一家飞机公司……［业务］，与［一名游说者］……［此人］为［这家国防承包商］工作。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

第 140 页这条例句印到 company/NN 后直接接 [business/NN]，留下一个未闭合的括号。上面用省略号标出语义断裂，不擅自补写原文。核对[附录第 142 页](https://aclanthology.org/A88-1019.pdf#page=7)能读到完整新闻句：延长的是政府合同，后来又与游说者合伙经商。先用短例 VB [AT NN] 看任务：要为短语找左边界和右边界，不能只把每个名词分别圈起来。

</div>

<div class="cl-parallel-pair" id="pair-13">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>The proposed method is a stochastic analog of precedence parsing. Recall that precedence parsing makes use of a table that says whether to insert an open or close bracket between any two categories (terminal or nonterminal). The proposed method makes use of a table that gives the probabilities of an open and close bracket between all pairs of parts of speech.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>所提方法可以看作优先分析法的统计版本。回想一下，优先分析要查表决定是否在任意两个类别（终结符或非终结符）之间插入左括号或右括号。这里也用表，但表中给出的是在各对词性之间出现左右括号的概率。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-45">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>A sample is shown below for the five parts of speech: AT (article), NN (singular noun), NNS (non-singular noun), VB (uninflected verb), IN (preposition). The table says, for example, that there is no chance of starting a noun phrases after an article (all five entries on the AT row are 0) and that there is a large probability of starting a noun phrase between a verb and an noun (the entry in (VB, AT) is 1.0).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>下表举出五种词性的样例：AT（冠词）、NN（单数名词）、NNS（非单数名词）、VB（无屈折变化的动词）、IN（介词）。例如，表中显示冠词之后不可能开始一个名词短语（AT 行五项全是 0），而动词与名词之间开始一个名词短语的概率很大（VB、AT 这一格为 1.0）。</p>
</div>
</div>

<figure class="paper-original" id="original-start-end">
<div class="source-label"><strong>论文原件 · 名词短语起点与终点概率表</strong><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="名词短语起点与终点概率表，宽图可横滑">
<img src="../../../assets/images/paper-originals/church/start-end.webp" width="618" height="663" alt="名词短语起点与终点概率表。上表看起点，下表看终点。以左标签为行、右标签为列，VB → AT 的起点概率给为 1.0；AT → NN 则为 0。">
</div>
<figcaption><b>中文阅读提示：</b>上表看起点，下表看终点。以左标签为行、右标签为列，VB → AT 的起点概率给为 1.0；AT → NN 则为 0。</figcaption>
</figure>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

原文写的是“动词与名词之间”，括号中的列标却是 AT（冠词）。查上表 VB 行，AT 与 NN 两列恰好都是 1.0。读例句 extend [an aircraft company …] 时，对应的是 VB → AT，而不是 VB → NN。

</div>

<div class="cl-parallel-pair" id="pair-14">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>These probabilities were estimated from about 40,000 words (11,000 noun phrases) of training material selected from the Brown Corpus. The training material was parsed into noun phrases by laborious semi-automatic means (with considerable help from Eva Ejerhed). It took about a man-week to prepare the training material.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>这些概率从 Brown 语料库选取的约 4 万词（1.1 万个名词短语）训练材料中估计。材料经由费力的半自动方法完成了名词短语分析（Eva Ejerhed 提供了很大帮助）。准备这些训练材料耗费了约一人周。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-46">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>The stochastic parser is given a sequence of parts of speech as input and is asked to insert brackets corresponding to the beginning and end of noun phrases. Conceptually, the parser enumerates all possible parsings of the input and scores each of them by the precedence probabilities. Consider, for example, the input sequence: NN VB. There are 5 possible ways to bracket this sequence (assuming no recursion):<br>NN VB<br>[NN] VB<br>[NN VB]<br>[NN] [VB]<br>NN [VB]</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>概率分析器的输入是一个词性序列，任务是插入标志名词短语开头和结尾的括号。从概念上说，分析器列举输入的所有可能分析，并用优先关系概率分别打分。例如，对输入 NN VB，假设没有递归，有五种可能的加括号方式：<br>NN VB<br>[NN] VB<br>[NN VB]<br>[NN] [VB]<br>NN [VB]</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-47">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>Each of these parsings is scored by multiplying 6 precedence probabilities, the probability of an open/close bracket appearing (or not appearing) in any one of the three positions (before the NN, after the NN or after the VB). The parsing with the highest score is returned as output.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>每一种分析的得分都是六个优先关系概率的乘积：三个位置（NN 前、NN 后、VB 后）各自出现或不出现左括号、右括号的概率。得分最高的分析作为输出返回。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

在 [NN] [VB] 中，两个词之间要同时作出“结束前一个短语”和“开始后一个短语”两个决定。在 [NN VB] 中，同一个位置则两个括号都不要。正因为两个决定分开计分，才有 3 × 2＝6 个因子。列为候选不代表它有非零得分。

</div>

<div class="cl-parallel-pair" id="pair-48">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>A small sample of the output is given in the appendix. The method works remarkably well considering how simple it is. There is some tendency to underestimate the number of brackets and run two noun phrases together as in [NP the time Fairchild].</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>附录给出了一小段输出。考虑到方法这样简单，它的表现相当不错。它有时倾向于少放括号，把两个名词短语连在一起，例如 [NP the time Fairchild]。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-15">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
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

## §5 平滑：没见过的用法应该得零分吗？ { #smoothing }

<div class="cl-parallel-pair" id="pair-49">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>Some of the probabilities are very hard to estimate by direct counting because of Zipf’s Law (frequency is roughly proportional to inverse rank). Consider, for example, the lexical probabilities. We need to estimate how often each word appears with each part of speech. Unfortunately, because of Zipf’s Law, no matter how much text we look at, there will always be a large tail of words that appear only a few times. In the Brown Corpus, for example, 40,000 words appear five times or less. If a word such as “yawn” appears once as a noun and once as a verb, what is the probability that it can be an adjective? It is impossible to say without more information. Fortunately, conventional dictionaries can help alleviate this problem to some extent. We add one to the frequency count of possibilities in the dictionary.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>有些概率很难直接靠计数估计，原因是齐普夫定律（频次大致与排名成反比）。以词汇概率为例，我们要估计每个词以每种词性出现的频率。遗憾的是，由于齐普夫定律，无论看多少文本，总会有一条由众多只出现过几次的词组成的长尾。例如，Brown 语料库有四万个词出现次数不超过五次。假如 yawn 只作过一次名词、一次动词，那么它作形容词的概率是多少？没有更多信息就无法判断。幸好传统词典可以在一定程度上缓解这一问题。我们给词典列出的各种可能的频数都加一。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-50">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>For example, “yawn” happens to be listed in our dictionary as noun/verb ambiguous. Thus, we smooth the frequency counts obtained from the Brown Corpus by adding one to both possibilities. In this case, the probabilities remain unchanged. Both before and after smoothing, we estimate “yawn” to be a noun 50% of the time, and a verb the rest. There is no chance that “yawn” is an adjective.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>例如，我们的词典恰好把 yawn 列为名词、动词两可。因此，我们给两种可能各加一次，对从 Brown 语料库得到的频数做平滑。这一次，概率没有变化。无论平滑前还是平滑后，我们估计 yawn 有一半的机会是名词，其余是动词。它没有机会成为形容词。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-16">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-51">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>Proper nouns and capitalized words are particularly problematic; some capitalized words are proper nouns and some are not. Estimates from the Brown Corpus can be misleading. For example, the capitalized word “Acts” is found twice in the Brown Corpus, both times as a proper noun (in a title). It would be a mistake to infer from this evidence that the word “Acts” is always a proper noun. For this reason, capitalized words with small frequency counts (&lt; 20) were thrown out of the lexicon.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>专名和首字母大写的词特别棘手。有些首字母大写的词是专名，有些不是。用 Brown 语料库所得的估计可能误导我们。例如 Acts 在语料库出现两次，两次都用作专名（在标题里）。据此推断 Acts 永远是专名就错了。因此，我们把频次低于 20 的首字母大写词从词库里剔除了。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-52">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>There are other problems with capitalized words. Consider, for example, a sentence beginning with the capitalized word “Fall”; what is the probability that it is a proper noun (ie. a surname)? Estimates from the Brown Corpus are of little help here since “Fall” never appears as a capitalized word and it never appears as a proper noun. Two steps were taken to alleviate this problem. First, the frequency estimates for “Fall” are computed from the estimates for “fall” plus 1 for the proper noun possibility. Thus, “Fall” has frequency estimates of: ((1 . "NP") (1 . "JJ") (65 . "VB") (72 . "NN")) because “fall” has the estimates of: ((1 . "JJ") (65 . "VB") (72 . "NN")). Secondly, a prepass was introduced which labels words as proper nouns if they are “adjacent to” other capitalized words (e.g., “White House,” “State of the Union”) or if they appear several times in a discourse and are always capitalized.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>首字母大写的词还有其他问题。比如句子以 Fall 开头，它是专名（即姓氏）的概率多大？Brown 语料库几乎无助于估计，因为其中 fall 从没有首字母大写过，也没有作过专名。为缓解这个问题，我们采取了两步。第一，在 fall 的估计频数上给专名这一可能加 1，从而得到 Fall 的频数估计。由于 fall 为 JJ 1、VB 65、NN 72，所以 Fall 为 NP 1、JJ 1、VB 65、NN 72。第二，引入一轮预处理：如果一个词与其他首字母大写的词“相邻”（例如 White House、State of the Union），或在一篇话语中多次出现且首字母总是大写，就标作专名。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-53">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>The lexical probabilities are not the only probabilities that require smoothing. Contextual frequencies also seem to follow Zipf’s Law. That is, for the set of all sequences of three parts of speech, we have plotted the frequency of the sequence against its rank on log log paper and observed the classic (approximately) linear relationship and slope of (almost) -1. It is clear that the contextual frequencies require smoothing. Zeros should be avoided.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>需要平滑的不只有词汇概率。上下文的频数似乎也服从齐普夫定律。也就是说，我们把所有三个词性组成的序列按频次排名，在双对数坐标纸上以排名为横轴、频次为纵轴作图，观察到了经典的近似线性关系，斜率接近 −1。显然，上下文频数也需要平滑。应避免出现零。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

给 fall 增加专名候选，得到的分母是 1＋1＋65＋72＝139。若只用这一步，Fall 作专名的估计为 1/139；若它在篇中每次都大写，第二步又可能改写判断。最后一段只说上下文也要平滑，并没有指定上下文一定也用加一法。

</div>

## §6 结论 { #conclusion }

<div class="cl-parallel-pair" id="pair-17">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/A88-1019.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>A stochastic part of speech program and noun phrase parser has been presented. Performance is very encouraging as can be seen from the Appendix.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>本文介绍了统计词性标注程序和名词短语分析器。从附录可以看出，其表现很令人鼓舞。</p>
</div>
</div>

<details><summary>自测：若词典允许三种分析，语料次数是 5、0、0，沿用文中加一法会得到什么？</summary><p>6/8、1/8、1/8。分母加的是候选种类数 3；若仍除以 7，三个概率就无法合成 1。</p></details>

## 出处与范围 { #credits }

Kenneth Ward Church（1988），[A Stochastic Parts Program and Noun Phrase Parser for Unrestricted Text](https://aclanthology.org/A88-1019/)，ANLP，136–143 页。正文按原刊顺序对读，长段按论证和例句拆分。原表保留原貌。参考文献及带标记的附录新闻样本不另翻译，见[原文 PDF 第 7–8 页](https://aclanthology.org/A88-1019.pdf#page=7)。

论文原文和标明的论文原件 © 1988 Association for Computational Linguistics。依照 [ACL 版权政策](https://aclanthology.org/faq/copyright/)，本页论文正文、图表及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业、相同方式共享，不适用仓库代码的 MIT 许可。正文按原文顺序重排、合并印刷断行、调整标点和脚注排版，图片从正式版裁出；中译为非官方译稿。讲解和算例由课程编写。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
