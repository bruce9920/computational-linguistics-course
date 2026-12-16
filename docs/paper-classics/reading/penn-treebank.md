---
hide:
  - navigation
search:
  boost: 0.22
---

# Penn Treebank：谁来给标注者的答案判分？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Building a Large Annotated Corpus of English: The Penn Treebank*

Mitchell P. Marcus、Beatrice Santorini、Mary Ann Marcinkiewicz · Computational Linguistics · 1993 · 313–330 页 · [原文 PDF](https://aclanthology.org/J93-2004.pdf) · [出版记录](https://aclanthology.org/J93-2004/) · [论文索引](../../paper-library.md)

[先看实验：标得一样，就一定标得对吗？](#agreement){ .paper-jump }

<span class="paper-scope">§1–5.2 正文对读 · 4 张原表、5 幅原图与逐段笔记。收录原注 1–11，历史联络信息、致谢及书目见原刊。</span>

</div>

## §1：有词性标签，就一定有句法树吗？ { #scope }

[原文定位 · 第 313 页 · PDF 第 1 页](https://aclanthology.org/J93-2004.pdf#page=1)

<div class="cl-parallel-pair" id="pair-22">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>There is a growing consensus that significant, rapid progress can be made in both text understanding and spoken language understanding by investigating those phenomena that occur most centrally in naturally occurring unconstrained materials and by attempting to automatically extract information about language from very large corpora. Such corpora are beginning to serve as important research tools for investigators in natural language processing, speech recognition, and integrated spoken language systems, as well as in theoretical linguistics. Annotated corpora promise to be valuable for enterprises as diverse as the automatic construction of statistical models for the grammar of the written and the colloquial spoken language, the development of explicit formal theories of the differing grammars of writing and speech, the investigation of prosodic phenomena in speech, and the evaluation and comparison of the adequacy of parsing models.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>一种共识正逐渐形成：研究自然产生、未受限制的材料中最核心的现象，并尝试从超大规模语料库中自动提取语言信息，可以使文本理解和口语理解迅速取得重要进展。这类语料库正开始成为自然语言处理、语音识别、集成口语系统以及理论语言学研究者的重要工具。经过标注的语料库有望为多种工作带来价值：自动建立书面语和日常口语的语法统计模型，为书面语与口语各有不同的语法建立明确的形式理论，考察口语韵律现象，以及评估、比较各种句法分析模型是否充分。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-1">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>In this paper, we review our experience with constructing one such large annotated corpus—the Penn Treebank, a corpus consisting of over 4.5 million words of American English. During the first three-year phase of the Penn Treebank Project (1989–1992), this corpus has been annotated for part-of-speech (POS) information. In addition, over half of it has been annotated for skeletal syntactic structure.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>本文回顾我们建设这样一座大型标注语料库的经验。这就是宾州树库，它收录了超过 450 万词的美国英语材料。在项目最初三年的第一期（1989–1992 年），我们对这批语料做了词性（POS）标注。此外，其中过半还标注了句法骨架。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-23">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>These materials are available to members of the Linguistic Data Consortium; for details, see Section 5.1.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>语言数据联盟的成员可以获取这些材料；详情见第 5.1 节。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-24">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>1 A distinction is sometimes made between a corpus as a carefully structured set of materials gathered together to jointly meet some design principles, and a collection, which may be much more opportunistic in construction. We acknowledge that from this point of view, the raw materials of the Penn Treebank form a collection.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 1：人们有时会区分语料库和材料集。前者是精心组织的材料，搜集在一起以共同满足一些设计原则；后者的构建可能更多取决于手头能得到什么。我们承认，从这个角度说，宾州树库的原材料属于材料集。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

给“我看书”三个词分别标上代词、动词、名词，读者还不知道哪两个词先组成短语。再标一层“[我] [看 书]”，才多了一种关于结构的判断。作者说的“过半”只限定第二项工作。读到表 4 时，请把两列数字分别对回这里的两个任务。

</div>

<div class="cl-parallel-pair" id="pair-25">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=1">PDF 第 1 页</a> · 英文原文</p>
<p>The paper is organized as follows. Section 2 discusses the POS tagging task. After outlining the considerations that informed the design of our POS tagset and presenting the tagset itself, we describe our two-stage tagging process, in which text is first assigned POS tags automatically and then corrected by human annotators. Section 3 briefly presents the results of a comparison between entirely manual and semi-automated tagging, with the latter being shown to be superior on three counts: speed, consistency, and accuracy. In Section 4, we turn to the bracketing task. Just as with the tagging task, we have partially automated the bracketing task: the output of the POS tagging phase is automatically parsed and simplified to yield a skeletal syntactic representation, which is then corrected by human annotators. After presenting the set of syntactic tags that we use, we illustrate and discuss the bracketing process. In particular, we will outline various factors that affect the speed with which annotators are able to correct bracketed structures, a task that—not surprisingly—is considerably more difficult than correcting POS-tagged text. Finally, Section 5 describes the composition and size of the current Treebank corpus, briefly reviews some of the research projects that have relied on it to date, and indicates the directions that the project is likely to take in the future.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>本文安排如下。第 2 节讨论词性标注任务。我们先概述设计词性标签集时的考虑，给出标签集，再描述分两阶段进行的标注：先自动给文本赋予词性标签，再由标注员校订。第 3 节简述全手工与半自动标注的比较结果，后者在速度、一致性和准确性三方面都占优。第 4 节转向加括号任务。与词性标注一样，我们也使加括号部分自动化：先对词性标注阶段的输出自动作句法分析并简化，得到骨架句法表示，再由标注员校订。列出句法标签集后，我们举例讨论加括号的过程，特别是影响校订速度的各种因素。不出所料，校订括号结构比校订词性标注难得多。最后，第 5 节描述树库当前的构成和规模，简要回顾迄今使用它的一些研究项目，并指出项目未来可能的方向。</p>
</div>
</div>

## §2.1：哪些区别值得单列一个标签？ { #tags }

[原文定位 · 第 314–316 页 · PDF 第 2 页](https://aclanthology.org/J93-2004.pdf#page=2)

<div class="cl-parallel-pair" id="pair-26">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>The POS tagsets used to annotate large corpora in the past have traditionally been fairly extensive. The pioneering Brown Corpus distinguishes 87 simple tags (Francis 1964; Francis and Kučera 1982) and allows the formation of compound tags; thus, the contraction I’m is tagged as PPSS+BEM (PPSS for “non-third person nominative personal pronoun” and BEM for “am, ’m”).² Subsequent projects have tended to elaborate the Brown Corpus tagset. For instance, the Lancaster-Oslo/Bergen (LOB) Corpus uses about 135 tags, the Lancaster UCREL group about 165 tags, and the London-Lund Corpus of Spoken English 197 tags.³ The rationale behind developing such large, richly articulated tagsets is to approach “the ideal of providing distinct codings for all classes of words having distinct grammatical behaviour” (Garside, Leech, and Sampson 1987, p. 167).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>过去标注大型语料库的词性标签集通常相当庞大。开创性的 Brown 语料库区分 87 种简单标签（Francis 1964；Francis 和 Kučera 1982），还允许合成复合标签。例如缩约式 I’m 标为 PPSS+BEM（PPSS 表示“非第三人称主格人称代词”，BEM 表示 am 或 ’m）。² 后来的项目常把这一标签集进一步细分。例如，兰开斯特－奥斯陆／卑尔根（LOB）语料库采用约 135 个标签，兰开斯特 UCREL 团队采用约 165 个，伦敦－隆德英语口语语料库则用 197 个。³ 设计这么庞大而细密的标签集，是为了接近“给一切语法行为不同的词类都赋予不同编码的理想”（Garside、Leech 和 Sampson 1987，第 167 页）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-27">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>2 Counting both simple and compound tags, the Brown Corpus tagset contains 187 tags.<br>3 A useful overview of the relation of these and other tagsets to each other and to the Brown Corpus tagset is given in Appendix B of Garside, Leech, and Sampson (1987).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 2：简单标签与复合标签合计，Brown 语料库共有 187 个标签。<br>原注 3：这些标签集与其他标签集之间，以及它们与 Brown 标签集之间的关系，参阅 Garside、Leech 和 Sampson（1987）附录 B。</p>
</div>
</div>

### §2.1.1 可恢复性：从词形或句法能看出的区别

<div class="cl-parallel-pair" id="pair-2">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>Like the tagsets just mentioned, the Penn Treebank tagset is based on that of the Brown Corpus. However, the stochastic orientation of the Penn Treebank and the resulting concern with sparse data led us to modify the Brown Corpus tagset by paring it down considerably. A key strategy in reducing the tagset was to eliminate redundancy by taking into account both lexical and syntactic information.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>与刚才提到的标签集一样，宾州树库的标签集以 Brown 语料库的标签集为基础。但由于树库面向统计建模，需要考虑数据稀疏问题，我们大幅精简了 Brown 的标签集。一条关键策略，是同时考虑词汇信息和句法信息，从而消除冗余。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-28">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>Thus, whereas many POS tags in the Brown Corpus tagset are unique to a particular lexical item, the Penn Treebank tagset strives to eliminate such instances of lexical redundancy. For instance, the Brown Corpus distinguishes five different forms for main verbs: the base form is tagged VB, and forms with overt endings are indicated by appending D for past tense, G for present participle/gerund, N for past participle, and Z for third person singular present. Exactly the same paradigm is recognized for have, but have (regardless of whether it is used as an auxiliary or a main verb) is assigned its own base tag HV. The Brown Corpus further distinguishes three forms of do—the base form (DO), the past tense (DOD), and the third person singular present (DOZ),⁴ and eight forms of be—the five forms distinguished for regular verbs as well as the irregular forms am (BEM), are (BER), and was (BEDZ). By contrast, since the distinctions between the forms of VB on the one hand and the forms of BE, DO, and HV on the other are lexically recoverable, they are eliminated in the Penn Treebank, as shown in Table 1.⁵</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>Brown 语料库的很多词性标签只给某个词项用，宾州树库则力求消除这种词汇冗余。例如，Brown 给主要动词区分五种形式：基本形式标为 VB，有显式词尾的形式则分别添 D 表过去时、G 表现在分词或动名词、N 表过去分词、Z 表第三人称单数现在时。have 也有完全相同的一套变化，却不论用作助动词还是主要动词，都有自己专用的基本标签 HV。Brown 还区分 do 的三种形式，即原形 DO、过去式 DOD、第三人称单数现在时 DOZ，⁴ 以及 be 的八种形式，即常规动词的五种加上 am（BEM）、are（BER）和 was（BEDZ）。相形之下，VB 的各种形式与 BE、DO、HV 的各种形式之间的区别可以从词本身恢复，所以宾州树库取消了这些区别，见表 1。⁵</p>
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

<div class="cl-parallel-pair" id="pair-29">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=2">PDF 第 2 页</a> · 英文原文</p>
<p>4 The gerund and the participle of do are tagged VBG and VBN in the Brown Corpus, respectively—presumably because they are never used as auxiliary verbs in American English.<br>5 The irregular present tense forms am and are are tagged as VBP in the Penn Treebank (see Section 2.1.3), just like any other non-third person singular present tense form.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 4：Brown 语料库分别将 do 的动名词和分词标为 VBG 和 VBN，大概因为在美式英语中，这些形式从不用作助动词。<br>原注 5：在宾州树库中，不规则现在时 am 和 are 与其他非第三人称单数的现在时形式一样，标为 VBP（见第 2.1.3 节）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-30">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>A second example of lexical recoverability concerns those words that can precede articles in noun phrases. The Brown Corpus assigns a separate tag to pre-qualifiers (quite, rather, such), pre-quantifiers (all, half, many, nary) and both. The Penn Treebank, on the other hand, assigns all of these words to a single category PDT (predeterminer). Further examples of lexically recoverable categories are the Brown Corpus categories PPL (singular reflexive pronoun) and PPLS (plural reflexive pronoun), which we collapse with PRP (personal pronoun), and the Brown Corpus category RN (nominal adverb), which we collapse with RB (adverb).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>词汇可恢复性的第二个例子涉及名词短语中可放在冠词前的词。Brown 分别给前置程度限定词（quite、rather、such）、前置量词（all、half、many、nary）和 both 设置了标签。宾州树库则全归入 PDT（前位限定词）。其他可以从词汇恢复的类别还有 Brown 的 PPL（单数反身代词）和 PPLS（复数反身代词），我们把它们并入 PRP（人称代词）；还有 RN（名词性副词），我们把它并入 RB（副词）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-31">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>Beyond reducing lexically recoverable distinctions, we also eliminated certain POS distinctions that are recoverable with reference to syntactic structure. For instance, the Penn Treebank tagset does not distinguish subject pronouns from object pronouns even in cases where the distinction is not recoverable from the pronoun’s form, as with you, since the distinction is recoverable on the basis of the pronoun’s position in the parse tree in the parsed version of the corpus. Similarly, the Penn Treebank tagset conflates subordinating conjunctions with prepositions, tagging both categories as IN. The distinction between the two categories is not lost, however, since subordinating conjunctions can be recovered as those instances of IN that precede clauses, whereas prepositions are those instances of IN that precede noun phrases or prepositional phrases. We would like to emphasize that the lexical and syntactic recoverability inherent in the POS-tagged version of the Penn Treebank corpus allows end users to employ a much richer tagset than the small one described in Section 2.2 if the need arises.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>除了削减可由词汇恢复的区别，我们还取消了一些参照句法结构就能恢复的词性区别。例如，宾州树库不区分主语代词和宾语代词，即使像 you 这样无法从词形看出差异的情况也是如此，因为在做过句法分析的版本中，可以根据代词在树上的位置恢复这一区别。同样，宾州树库把从属连词和介词都标为 IN。区别并未丢失：出现在分句前的 IN 可以还原为从属连词，出现在名词短语或介词短语前的 IN 则为介词。我们要强调，宾州树库词性标注版所具备的词汇和句法可恢复性，使最终用户在需要时能采用比第 2.2 节所述的小标签集丰富得多的标签集。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

试比较 after lunch 和 after we ate。两处 after 在表 2 都可以是 IN；看后接成分，前者接名词短语，后者接分句。作者说的“能恢复”有个条件：必须另有可靠的结构信息。只有一串词性标签时，不能保证能找回这种区别。

</div>

### §2.1.2 一致性

<div class="cl-parallel-pair" id="pair-32">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>As noted above, one reason for eliminating a POS tag such as RN (nominal adverb) is its lexical recoverability. Another important reason for doing so is consistency. For instance, in the Brown Corpus, the deictic adverbs there and now are always tagged RB (adverb), whereas their counterparts here and then are inconsistently tagged as RB (adverb) or RN (nominal adverb)—even in identical syntactic contexts, such as after a preposition. It is clear that reducing the size of the tagset reduces the chances of such tagging inconsistencies.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>如前所述，取消 RN（名词性副词）这类标签的一个理由是词汇可恢复性。另一个重要理由是一致性。例如，在 Brown 语料库中，指示副词 there 和 now 总标为 RB（副词），而与之相应的 here 和 then 却时而标 RB、时而标 RN，甚至在介词之后这样相同的句法环境中也是如此。显然，缩小标签集可以减少这类不一致。</p>
</div>
</div>

### §2.1.3 句法功能：同一个 both 可以有几个标签？

<div class="cl-parallel-pair" id="pair-33">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>A further difference between the Penn Treebank and the Brown Corpus concerns the significance accorded to syntactic context. In the Brown Corpus, words tend to be tagged independently of their syntactic function.⁶ For instance, in the phrase the one, one is always tagged as CD (cardinal number), whereas in the corresponding plural phrase the ones, ones is always tagged as NNS (plural common noun), despite the parallel function of one and ones as heads of the noun phrase. By contrast, since one of the main roles of the tagged version of the Penn Treebank corpus is to serve as the basis for a bracketed version of the corpus, we encode a word’s syntactic function in its POS tag whenever possible. Thus, one is tagged as NN (singular common noun) rather than as CD (cardinal number) when it is the head of a noun phrase. Similarly, while the Brown Corpus tags both as ABX (pre-quantifier, double conjunction), regardless of whether it functions as a prenominal modifier (both the boys), a postnominal modifier (the boys both), the head of a noun phrase (both of the boys) or part of a complex coordinating conjunction (both boys and girls), the Penn Treebank tags both differently in each of these syntactic contexts—as PDT (predeterminer), RB (adverb), NNS (plural common noun) and coordinating conjunction (CC), respectively.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>两套标签集的另一差别是赋予句法语境的重要性。Brown 往往不考虑词的句法功能来标注。⁶ 例如，the one 中的 one 总标 CD（基数词），而相应复数短语 the ones 中的 ones 总标 NNS（复数普通名词），尽管二者同样充当名词短语的中心语。相反，宾州树库词性标注版的一项主要任务是作为加括号版的基础，所以只要可能，我们就在词性标签中编码句法功能。因此，one 用作名词短语中心语时，标为 NN（单数普通名词），不标 CD。类似地，Brown 一律把 both 标为 ABX（前置量词、双联连词），不论是名词前的修饰语（both the boys）、名词后的修饰语（the boys both）、名词短语中心语（both of the boys），还是复合并列连词的一部分（both boys and girls）。宾州树库却按这四种语境分别标为 PDT（前位限定词）、RB（副词）、NNS（复数普通名词）和 CC（并列连词）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-34">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=3">PDF 第 3 页</a> · 英文原文</p>
<p>6 An important exception is there, which the Brown Corpus tags as EX (existential there) when it is used as a formal subject and as RB (adverb) when it is used as a locative adverb. In the case of there, we did not pursue our strategy of tagset reduction to its logical conclusion, which would have implied tagging existential there as NN (common noun).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 6：一个重要的例外是 there。Brown 在它作形式主语时标 EX（存在句 there），作处所副词时标 RB。对于 there，我们没有把压缩标签集的策略贯彻到底，否则就要把存在句 there 标为 NN（普通名词）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-35">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>There is one case in which our concern with tagging by syntactic function has led us to bifurcate Brown Corpus categories rather than to collapse them: namely, in the case of the uninflected form of verbs. Whereas the Brown Corpus tags the bare form of a verb as VB regardless of whether it occurs in a tensed clause, the Penn Treebank tagset distinguishes VB (infinitive or imperative) from VBP (non-third person singular present tense).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>有一种情况，重视按句法功能标注使我们把 Brown 的类别一分为二而非合并。这就是没有屈折变化的动词形式。Brown 不论动词裸形是否出现在带时态的分句中都标 VB，宾州树库则区分 VB（不定式或祈使式）和 VBP（非第三人称单数的现在时）。</p>
</div>
</div>

### §2.1.4 不确定性：一定要选出唯一答案吗？

<div class="cl-parallel-pair" id="pair-36">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>A final difference between the Penn Treebank tagset and all other tagsets we are aware of concerns the issue of indeterminacy: both POS ambiguity in the text and annotator uncertainty. In many cases, POS ambiguity can be resolved with reference to the linguistic context. So, for instance, in Katharine Hepburn’s witty line Grant can be outspoken—but not by anyone I know, the presence of the by-phrase forces us to consider outspoken as the past participle of a transitive derivative of speak—outspeak—rather than as the adjective outspoken.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>宾州树库标签集与我们所知其他所有标签集的最后一项差异，在于如何对待不确定性，包括文本中的词性歧义和标注员自己拿不准的情形。很多时候，参照语言环境就能消解歧义。例如凯瑟琳·赫本有句妙语：“格兰特倒是能被人说得哑口无言，可我认识的人里没谁办得到。”原句的 by 短语迫使我们把 outspoken 理解为 speak 派生出的及物动词 outspeak 的过去分词，而不是形容词 outspoken（直言不讳的）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-3">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>However, even given explicit criteria for assigning POS tags to potentially ambiguous words, it is not always possible to assign a unique tag to a word with confidence. Since a major concern of the Treebank is to avoid requiring annotators to make arbitrary decisions, we allow words to be associated with more than one POS tag. Such multiple tagging indicates either that the word’s part of speech simply cannot be decided or that the annotator is unsure which of the alternative tags is the correct one.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>尽管为可能有歧义的词规定了明确的词性判据，我们也并不总有把握为一个词指定唯一标签。树库特别希望避免迫使标注者随意裁决，所以我们允许一个词带有多个词性标签。这种标注可能表示词性确实无法判定，也可能表示标注者拿不准几个备选标签中哪个才对。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-37">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>In principle, annotators can tag a word with any number of tags, but in practice, multiple tags are restricted to a small number of recurring two-tag combinations: JJ|NN (adjective or noun as prenominal modifier), JJ|VBG (adjective or gerund/present participle), JJ|VBN (adjective or past participle), NN|VBG (noun or gerund), and RB|RP (adverb or particle).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原则上，一个词可以标任意多个标签；实际的多标签只限于几种反复出现的双标签组合：JJ|NN（名词前的修饰语，形容词或名词）、JJ|VBG（形容词或动名词／现在分词）、JJ|VBN（形容词或过去分词）、NN|VBG（名词或动名词）和 RB|RP（副词或小品词）。</p>
</div>
</div>

## §2.2 词性标签集 { #tagset }

<div class="cl-parallel-pair" id="pair-4">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-38">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>A detailed description of the guidelines governing the use of the tagset is available in Santorini (1990).⁷</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>标签集使用指南详见 Santorini（1990）。⁷</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-39">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>7 In versions of the tagged corpus distributed before November 1992, singular proper nouns, plural proper nouns, and personal pronouns were tagged as “NP,” “NPS,” and “PP,” respectively. The current tags “NNP,” “NNPS,” and “PRP” were introduced in order to avoid confusion with the syntactic tags “NP” (noun phrase) and “PP” (prepositional phrase) (see Table 3).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 7：1992 年 11 月之前发布的版本，把单数专有名词、复数专有名词和人称代词分别标为 NP、NPS、PP。改用现在的 NNP、NNPS、PRP，是为了避免与句法标签 NP（名词短语）和 PP（介词短语）混淆，见表 3。</p>
</div>
</div>

## §2.3：把旧标签换个名字，为什么反而多出错误？ { #correction }

[原文定位 · 第 316–318 页 · PDF 第 4 页](https://aclanthology.org/J93-2004.pdf#page=4)

<div class="cl-parallel-pair" id="pair-40">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=4">PDF 第 4 页</a> · 英文原文</p>
<p>The tagged version of the Penn Treebank corpus is produced in two stages, using a combination of automatic POS assignment and manual correction.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>宾州树库词性标注版的制作分两个阶段，把自动赋予词性标签与人工校订结合起来。</p>
</div>
</div>

### §2.3.1 自动标注

<div class="cl-parallel-pair" id="pair-5">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-41">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>8 In contrast to the Brown Corpus, we do not allow compound tags of the sort illustrated above for I'm. Rather, contractions and the Anglo-Saxon genitive of nouns are automatically split into their component morphemes, and each morpheme is tagged separately. Thus, children’s is tagged “children/NNS ‘s/POS,” and won't is tagged “wo-/MD n’t/RB.”</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 8：与 Brown 不同，我们不允许前面 I’m 那类复合标签。缩约形式和英语名词的属格形式会自动拆为组成语素，各自标注。例如 children’s 标为 children/NNS ’s/POS，而 won’t 标为 wo-/MD n’t/RB。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-42">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>9 The two largest sources of mapping error are that the PARTS tagset distinguishes neither infinitives from non-third person singular present tense forms of verbs, nor prepositions from particles in cases like run up a hill and run up a bill.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 9：映射错误有两个最大的来源。PARTS 既不区分不定式和非第三人称单数的现在时，也不区分 run up a hill（跑上山）与 run up a bill（积欠账款）之类例子中的介词和小品词。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-43">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>More recently, the automatic POS assignment is provided by a cascade of stochastic and rule-driven taggers developed on the basis of our early experience. Since these taggers are based on the Penn Treebank tagset, the 4% error rate introduced as an artefact of mapping from the PARTS tagset to ours is eliminated, and we obtain error rates of 2-6%.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>近来，自动赋予词性标签的工作改由一系列串联的概率标注器和规则标注器承担，它们是根据我们的早期经验开发的。由于直接使用宾州树库标签集，从 PARTS 向本项目标签集映射所引入的 4% 错误就消除了，得到的错误率为 2%–6%。</p>
</div>
</div>

### §2.3.2 人工校订

<div class="cl-parallel-pair" id="pair-44">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=5">PDF 第 5 页</a> · 英文原文</p>
<p>The result of the first, automated stage of POS tagging is given to annotators to correct. The annotators use a mouse-based package written in GNU Emacs Lisp, which is embedded within the GNU Emacs editor (Lewis et al. 1990). The package allows annotators to correct POS assignment errors by positioning the cursor on an incorrectly tagged word and then entering the desired correct tag (or sequence of multiple tags).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>第一阶段自动标注的结果交给标注员校订。标注员使用一个用 GNU Emacs Lisp 编写、嵌入 GNU Emacs 编辑器的鼠标操作软件包（Lewis 等，1990）。将光标定位到标错的词上，输入正确的标签或多标签序列，就能校正词性。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-6">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>The annotators’ input is automatically checked against the list of legal tags in Table 2 and, if valid, appended to the original word-tag pair separated by an asterisk. Appending the new tag rather than replacing the old tag allows us to easily identify recurring errors at the automatic POS assignment stage.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>系统根据表 2 的合法标签清单自动检查标注者的输入。若输入有效，就在原来的词和标签组合后添上星号，再追加新标签。保留旧标签并追加新标签，使我们很容易找到自动词性标注阶段反复出现的错误。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-45">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>We believe that the confusion matrices that can be extracted from this information should also prove useful in designing better automatic taggers in the future. The result of this second stage of POS tagging is shown in Figure 2.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>我们相信，从这些信息中提取的混淆矩阵，也会有助于将来设计更好的自动标注器。词性标注第二阶段的结果见图 2。</p>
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
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-46">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>The learning curve for the POS tagging task takes under a month (at 15 hours a week), and annotation speeds after a month exceed 3,000 words per hour.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>按每周 15 小时计算，学会词性标注用不了一个月。一个月后，标注速度超过每小时 3,000 词。</p>
</div>
</div>

## §3：四位标注者，为什么能算出六个分歧率？ { #agreement }

[原文定位 · 第 318–320 页 · PDF 第 6 页](https://aclanthology.org/J93-2004.pdf#page=6)

<div class="cl-parallel-pair" id="pair-47">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=6">PDF 第 6 页</a> · 英文原文</p>
<p>To determine how to maximize the speed, inter-annotator consistency, and accuracy of POS tagging, we performed an experiment at the very beginning of the project to compare two alternative modes of annotation. In the first annotation mode (“tagging”), annotators tagged unannotated text entirely by hand; in the second mode (“correcting”), they verified and corrected the output of PARTS, modified as described above.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>为了了解怎样使词性标注的速度、标注者之间的一致性和准确性尽可能高，我们在项目伊始就做了实验，比较两种标注方式。第一种叫“标注”，完全靠人工给未标过的文本标词性；第二种叫“校订”，核验并修正按上述方式处理过的 PARTS 输出。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-48">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>This experiment showed that manual tagging took about twice as long as correcting, with about twice the inter-annotator disagreement rate and an error rate that was about 50% higher.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>实验显示，手工标注花的时间约为校订的两倍，标注者之间的分歧率约为两倍，错误率高约 50%。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-8">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>Four annotators, all with graduate training in linguistics, participated in the experiment. All completed a training sequence consisting of 15 hours of correcting followed by 6 hours of tagging.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>四位接受过语言学研究生阶段训练的标注者参加了实验。每个人都完成了同一系列培训：先练习校订 15 小时，再练习从头标注 6 小时。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-49">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>The training material was selected from a variety of nonfiction genres in the Brown Corpus. All the annotators were familiar with GNU Emacs at the outset of the experiment.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>训练材料选自 Brown 语料库中的多种非虚构体裁。实验开始前，所有标注者都熟悉 GNU Emacs。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-9">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>Eight 2,000-word samples were selected from the Brown Corpus, two each from four different genres (two fiction, two nonfiction), none of which any of the annotators had encountered in training. The texts for the correction task were automatically tagged as described in Section 2.3. Each annotator first manually tagged four texts and then corrected four automatically tagged texts. Each annotator completed the four genres in a different permutation.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>研究者从 Brown 语料库中选出八份各 2,000 词的样本，取自四种体裁（两种虚构类、两种非虚构类），每种两份。标注者培训时都没见过这些样本。校订任务的文本先按第 2.3 节所述自动标注。每位标注者先手工标四篇，再校订四篇自动标注过的文本。四个人处理四种体裁的次序各不相同。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-50">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>A repeated measures analysis of annotation speed with annotator identity, genre, and annotation mode (tagging vs. correcting) as classification variables showed a significant annotation mode effect (p = .05). No other effects or interactions were significant.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>以标注者身份、体裁和标注方式（标注或校订）为分类变量，对标注速度进行重复测量分析，结果显示标注方式的效应显著（p＝0.05）。其他效应及交互作用均不显著。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-10">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-51">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>A simple measure of tagging consistency is inter-annotator disagreement rate, the rate at which annotators disagree with one another over the tagging of lexical tokens, expressed as a percentage of the raw number of such disagreements over the number of words in a given text sample. For a given text and n annotators, there are C(n, 2) disagreement ratios (one for each possible pair of annotators).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>衡量标注一致性的一个简单指标是标注者间分歧率，即标注者在词元标注上意见不同的比率，以分歧数除以给定文本样本的词数，写成百分比。对同一文本和 n 位标注者，共有 C(n, 2) 个分歧率，每一对标注者对应一个。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-11">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>Mean inter-annotator disagreement was 7.2% for the tagging task and 4.1% for the correcting task (with medians 7.2% and 3.6%, respectively).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>标注者之间的平均分歧率，从头标注为 7.2%，校订为 4.1%（中位数分别为 7.2% 和 3.6%）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-52">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>Upon examination, a disproportionate amount of disagreement in the correcting case was found to be caused by one text that contained many instances of a cover symbol for chemical and other formulas. In the absence of an explicit guideline for tagging this case, the annotators had made different decisions on what part of speech this cover symbol represented. When this text is excluded from consideration, mean inter-annotator disagreement for the correcting task drops to 3.5%, with the median unchanged at 3.6%.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>经检查发现，校订时很大一部分分歧源于一篇文本，其中反复出现代替化学式及其他公式的通用符号。由于没有明确的标注指南，标注员对这个符号代表哪种词性作出了不同判断。剔除这篇文本之后，校订任务中标注者间的平均分歧率降到 3.5%，中位数仍为 3.6%。</p>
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
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>Consistency, while desirable, tells us nothing about the validity of the annotators’ corrections. We therefore compared each annotator’s output not only with the output of each of the others, but also with a benchmark version of the eight texts. This benchmark version was derived from the tagged Brown Corpus by (1) mapping the original Brown Corpus tags onto the Penn Treebank tagset and (2) carefully hand-correcting the revised version in accordance with the tagging conventions in force at the time of the experiment.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>一致性固然可取，却不能告诉我们标注者所作的校订是否正确。因此，除了让标注者的结果彼此比较，我们还将每个人的结果与这八份文本的基准版比较。基准版由已经标注的 Brown 语料库制成：先把原标签映射到宾州树库标签集，再依据实验当时采用的标注规范，仔细手工校订转换后的版本。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-13">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>Accuracy was then computed as the rate of disagreement between each annotator’s results and the benchmark version. The mean accuracy was 5.4% for the tagging task (median 5.7%) and 4.0% for the correcting task (median 3.4%).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>随后，我们以每位标注者的结果与基准版不一致的比例来计算“准确性”。这一数值在从头标注任务中平均为 5.4%（中位数 5.7%），在校订任务中平均为 4.0%（中位数 3.4%）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-53">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>Excluding the same text as above gives a revised mean accuracy for the correcting task of 3.4%, with the median unchanged.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>剔除上文那篇文本，校订任务修订后的平均“准确性”为 3.4%，中位数不变。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-54">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=7">PDF 第 7 页</a> · 英文原文</p>
<p>We obtained a further measure of the annotators’ accuracy by comparing their error rates to the rates at which the raw output of Church’s PARTS program—appropriately modified to conform to the Penn Treebank tagset—disagreed with the benchmark version. The mean disagreement rate between PARTS and the benchmark version was</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>我们还用另一种方法衡量标注者的准确性：把他们的错误率与 Church 的 PARTS 程序原始输出（经适当调整以符合宾州树库标签集）同基准版的分歧率作比较。PARTS 与基准版之间的平均分歧率是：</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-14">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>9.6%, while the corrected version had a mean disagreement rate of 5.4%, as noted above. The annotators were thus reducing the error rate by about 4.2%.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>9.6%，而如上所述，校订版的平均分歧率是 5.4%。因此，标注者使错误率降低了约 4.2%。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-55">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>10 We would like to emphasize that the percentage given for the modified output of PARTS does not represent an error rate for PARTS. It reflects not only true mistakes in PARTS performance, but also the many and important differences in the usage of Penn Treebank POS tags and the usage of tags in the original Brown Corpus material on which PARTS was trained.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 10：我们要强调，经过修改的 PARTS 输出对应的这个百分数并不代表 PARTS 本身的错误率。它既反映 PARTS 真正的错误，也反映宾州树库的词性标签用法与训练 PARTS 所用 Brown 原材料的标签用法之间众多重要的差异。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

**这里有两处容易读反。** 第一，作者写 accuracy，实际计算的是“与基准不一致”的比例，越低越好。第二，[第 320 页开头](https://aclanthology.org/J93-2004.pdf#page=8)承接上页，9.6% 指经过标签映射的 PARTS 与基准的分歧率（脚注 10 明确提醒不能归因于 PARTS 一项）。这一段把 5.4% 给了校订版，而第 319 页把它给了从头标注，校订写的是 4.0%。9.6 减 5.4 确实是 4.2 个百分点，但两个段落对 5.4% 所指不一致。引用时应列出页码和口径，不能悄悄替作者改数。

</div>

## §4：一串残树怎样拼成一棵树？ { #trees }

[原文定位 · 第 320–326 页 · PDF 第 8 页](https://aclanthology.org/J93-2004.pdf#page=8)

### §4.1 基本方法

<div class="cl-parallel-pair" id="pair-56">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>The methodology for bracketing the corpus is completely parallel to that for tagging— hand correction of the output of an errorful automatic process. Fidditch, a deterministic parser developed by Donald Hindle first at the University of Pennsylvania and subsequently at AT&amp;T Bell Labs (Hindle 1983, 1989), is used to provide an initial parse of the material. Annotators then hand correct the parser’s output using a mouse-based interface implemented in GNU Emacs Lisp. Fidditch has three properties that make it ideally suited to serve as a preprocessor to hand correction:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>给语料加括号的方法与标词性完全平行，都是手工校正一个会出错的自动过程的输出。我们用确定性分析器 Fidditch 初步分析材料。它由 Donald Hindle 先后在宾夕法尼亚大学及 AT&amp;T 贝尔实验室开发（Hindle 1983、1989）。标注者再用 GNU Emacs Lisp 实现的鼠标界面手工校正输出。Fidditch 有三个特点，特别适合在人工校订之前作预处理：</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-57">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>Fidditch always provides exactly one analysis for any given sentence, so that annotators need not search through multiple analyses.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>对任何给定的句子，Fidditch 总是只提供一种分析，标注者不必在多种分析中搜索。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-15">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>Fidditch never attaches any constituent whose role in the larger structure it cannot determine with certainty. In cases of uncertainty, Fidditch chunks the input into a string of trees, providing only a partial structure for each sentence.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>如果不能确定一个成分在更大结构中充当的角色，Fidditch 就不把它挂接上去。遇到不确定的情况，Fidditch 把输入切分成一串树，只为每个句子提供部分结构。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-58">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>Fidditch has rather good grammatical coverage, so that the grammatical chunks that it does build are usually quite accurate.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>Fidditch 的语法覆盖面相当好，因此它确实建出来的句法块通常相当准确。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-59">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>Because of these properties, annotators do not need to rebracket much of the parser’s output—a relatively time-consuming task. Rather, the annotators’ main task is to “glue” together the syntactic chunks produced by the parser. Using a mouse-based interface, annotators move each unattached chunk of structure under the node to which it should be attached. Notational devices allow annotators to indicate uncertainty concerning constituent labels, and to indicate multiple attachment sites for ambiguous modifiers. The bracketing process is described in more detail in Section 4.3.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>有了这些特点，标注者不必给分析器的大量输出重新加括号，这项工作比较费时。他们的主要工作转而是把分析器给出的句法块“粘”起来。标注者通过鼠标界面将每个尚未挂接的结构块移到它应当依附的节点下。专门的记号允许标注者指出自己对成分标签没有把握，并为有歧义的修饰语指出多个可能的挂接位置。第 4.3 节将详述加括号的过程。</p>
</div>
</div>

### §4.2 句法标签集与空成分

<div class="cl-parallel-pair" id="pair-60">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>Table 3 shows the set of syntactic tags and null elements that we use in our skeletal bracketing. More detailed information on the syntactic tagset and guidelines concerning its use are to be found in Santorini and Marcinkiewicz (1991).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>表 3 列出我们给句法骨架加括号时所用的句法标签和空成分。句法标签集和使用指南的详细信息见 Santorini 和 Marcinkiewicz（1991）。</p>
</div>
</div>

<figure class="paper-original wide-source" id="original-table-3">
<div class="source-label"><strong>论文原件 · 表 3 · 句法标签与空成分</strong><a href="https://aclanthology.org/J93-2004.pdf#page=9">PDF 第 9 页</a></div>
<div class="source-viewport" tabindex="0" role="region" aria-label="表 3 · 句法标签与空成分，宽图可横滑">
<img src="../../../assets/images/paper-originals/penn-treebank/table-3.webp" width="1209" height="840" alt="表 3 · 句法标签与空成分。上半部 14 类是结构标签，下半部 4 类是空成分。区分 NP（名词短语）与表 2 的 NN（普通名词单数或不可数名词）。">
</div>
<figcaption><b>中文阅读提示：</b>上半部 14 类是结构标签，下半部 4 类是空成分。区分 NP（名词短语）与表 2 的 NN（普通名词单数或不可数名词）。</figcaption>
</figure>

<div class="cl-parallel-pair" id="pair-61">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=8">PDF 第 8 页</a> · 英文原文</p>
<p>Although different in detail, our tagset is similar in delicacy to that used by the Lancaster Treebank Project, except that we allow null elements in the syntactic annotation. Because of the need to achieve a fairly high output per hour, it was decided not to require annotators to create distinctions beyond those provided by the parser. Our approach to developing the syntactic tagset was highly pragmatic and strongly influenced by the need to create a large body of annotated material given limited human resources. Despite the skeletal nature of the bracketing, however, it is possible to make quite delicate distinctions when using the corpus by searching for combinations of structures. For example, an SBAR containing the word to immediately before the VP will necessarily be infinitival, while an SBAR containing a verb or auxiliary with a tense feature will necessarily be tensed. To take another example, so-called that-clauses can be identified easily by searching for SBARs containing the word that or the null element 0 in initial position.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>我们的标签集虽然在细节上有所不同，细致程度却与兰开斯特树库项目相仿，区别在于我们允许句法标注包含空成分。考虑到每小时要有相当高的产出，我们决定不要求标注者在分析器已作区分之外再作区分。开发句法标签集时，我们采取了十分务实的做法，这在很大程度上是因为人手有限而标注材料的需求量很大。不过，即使括号只勾勒出骨架，使用语料库时仍可以通过检索结构组合来作相当细的区分。例如，如果 SBAR 里的 VP 前紧挨着 to，它就一定是不定式结构；含有带时态特征的动词或助动词的 SBAR 则一定带时态。再如，只要查找开头是 that 或空成分 0 的 SBAR，就能轻易找出所谓的 that 从句。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-62">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=9">PDF 第 9 页</a> · 英文原文</p>
<p>As can be seen from Table 3, the syntactic tagset used by the Penn Treebank includes a variety of null elements, a subset of the null elements introduced by Fidditch. While it would be expensive to insert null elements entirely by hand, it has not proved overly onerous to maintain and correct those that are automatically provided. We have chosen to retain these null elements because we believe that they can be exploited in many cases to establish a sentence’s predicate-argument structure; at least one recipient of the parsed corpus has used it to bootstrap the development of lexicons for particular NLP projects and has found the presence of null elements to be a considerable aid in determining verb transitivity (Robert Ingria, personal communication). While these null elements correspond more directly to entities in some grammatical theories than in others, it is not our intention to lean toward one or another theoretical view in producing our corpus. Rather, since the representational framework for grammatical structure in the Treebank is a relatively impoverished flat context-free notation, the easiest mechanism to include information about predicate-argument structure, although indirectly, is by allowing the parse tree to contain explicit null items.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>表 3 显示，宾州树库的句法标签集包含多种空成分，它们是 Fidditch 引入的空成分的一部分。完全靠人工插入空成分会很费工，保留并校正自动给出的空成分却并没有太大负担。我们之所以保留它们，是因为相信在很多情况下可以借此确定句子的谓词－论元结构。至少已有一位获得句法分析语料的使用者，以此为特定的自然语言处理项目启动词库建设，发现空成分对判断动词的及物性很有帮助（Robert Ingria，私人通信）。这些空成分与某些语法理论中的实体对应得更直接，与另一些则不然；但制作语料库时，我们无意偏袒哪一种理论。原因在于树库用来表示语法结构的是一种表现力较弱、扁平的上下文无关记法，纳入谓词－论元信息最简单的机制，就是让句法树含有显式的空项，尽管这是间接表示。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

看表 3 里的星号，再找图 5 的 (NP *) to (VP visit …)。to visit 前没有读出来的主语，却仍需要回答“谁去访问”。星号让这个位置可被检索；它本身并没有写出具体是谁。

</div>

### §4.3 从自动分析到人工校正

<div class="cl-parallel-pair" id="pair-63">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=9">PDF 第 9 页</a> · 英文原文</p>
<p>Below, we illustrate the bracketing process for the first sentence of our sample text. Figure 3 shows the output of Fidditch (modified slightly to include our POS tags).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>下面用样本文本的第一句话说明加括号的过程。图 3 是 Fidditch 的输出，略作修改，加入了我们的词性标签。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-16">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=9">PDF 第 9 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-64">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=9">PDF 第 9 页</a> · 英文原文</p>
<p>Fidditch only builds structure when this is possible for a purely syntactic parser without access to semantic or pragmatic information, and it always errs on the side of caution. Since determining the correct attachment point of prepositional phrases, relative clauses, and adverbial modifiers almost always requires extrasyntactic information, Fidditch pursues the very conservative strategy of always leaving such constituents unattached, even if only one attachment point is syntactically possible. However, Fidditch does indicate its best guess concerning a fragment’s attachment site by the fragment’s depth of embedding. Moreover, it attaches prepositional phrases beginning with of if the preposition immediately follows a noun; thus, tale of ... and boatload of ... are parsed as single constituents, while first of ... is not. Since Fidditch lacks a large verb lexicon, it cannot decide whether some constituents serve as adjuncts or arguments and hence leaves subordinate clauses such as infinitives as separate fragments. Note further that Fidditch creates adjective phrases only when it determines that more than one lexical item belongs in the ADJP. Finally, as is well known, the scope of conjunctions and other coordinate structures can only be determined given the richest forms of contextual information; here again, Fidditch simply turns out a string of tree fragments around any conjunction. Because all decisions within Fidditch are made locally, all commas (which often signal conjunction) must disrupt the input into separate chunks.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>Fidditch 仅在不借助语义或语用信息的纯句法分析器也能建立结构时才这么做，而且总是宁可保守。由于介词短语、关系从句和状语修饰语的正确挂接点几乎总要借助句法之外的信息才能确定，Fidditch 采取了极为保守的策略：一律先不挂接这些成分，即使句法上只有一个可能位置也是如此。不过，它确实会用片段的嵌入深度提示自己对挂接点的最佳猜测。此外，当介词 of 紧跟在名词后时，它会挂接以 of 开头的介词短语；因此 tale of … 和 boatload of … 都被分析成单个成分，first of … 却不是。由于缺少大型动词词库，Fidditch 无法判定某些成分究竟是附加语还是论元，于是把不定式等从句留作单独的片段。还要注意，Fidditch 只有判定 ADJP 中包含多个词项才建立形容词短语。最后，众所周知，连词及其他并列结构的辖域，只有利用极为丰富的语境信息才能确定；所以在任何连词的两边，Fidditch 也只是输出一串树片段。因为所有决定都是局部作出的，所以每个逗号（往往提示并列关系）都必须把输入切成不同的块。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-65">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=11">PDF 第 11 页</a> · 英文原文</p>
<p>The original design of the Treebank called for a level of syntactic analysis comparable to the skeletal analysis used by the Lancaster Treebank, but a limited experiment was performed early in the project to investigate the feasibility of providing greater levels of structural detail. While the results were somewhat unclear, there was evidence that annotators could maintain a much faster rate of hand correction if the parser output was simplified in various ways, reducing the visual complexity of the tree representations and eliminating a range of minor decisions. The key results of this experiment were as follows:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>树库最初设计要求的句法分析层次，与兰开斯特树库的骨架分析相当。但项目初期做了一个小规模实验，考察能否提供更细的结构。结果虽不十分明朗，却有证据表明，如果用各种方法简化分析器的输出，降低树表示在视觉上的复杂度，省去一系列细小决策，标注者就能保持更快的人工校订速度。主要结果如下：</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-66">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=11">PDF 第 11 页</a> · 英文原文</p>
<p>Annotators take substantially longer to learn the bracketing task than the POS tagging task, with substantial increases in speed occurring even after two months of training.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>学习给结构加括号所需的时间远长于词性标注，即使已训练两个月，速度仍有大幅提升。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-67">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=11">PDF 第 11 页</a> · 英文原文</p>
<p>Annotators can correct the full structure provided by Fidditch at an average speed of approximately 375 words per hour after three weeks and 475 words per hour after six weeks.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>校订 Fidditch 给出的完整结构，三周后平均速度约为每小时 375 词，六周后约为每小时 475 词。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-68">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=11">PDF 第 11 页</a> · 英文原文</p>
<p>Reducing the output from the full structure shown in Figure 3 to a more skeletal representation similar to that used by the Lancaster UCREL Treebank Project increases annotator productivity by approximately 100-200 words per hour.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>把图 3 所示的完整结构简化为类似兰开斯特 UCREL 树库项目所用的骨架表示，每小时可多标约 100–200 词。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-69">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=11">PDF 第 11 页</a> · 英文原文</p>
<p>It proved to be very difficult for annotators to distinguish between a verb’s arguments and adjuncts in all cases. Allowing annotators to ignore this distinction when it is unclear (attaching constituents high) increases productivity by approximately 150-200 words per hour. Informal examination of later annotation showed that forced distinctions cannot be made consistently.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>要标注者在所有情况下都区分动词的论元与附加语，事实证明非常困难。允许他们在情况不明时忽略这一区分（把成分挂在较高的位置），每小时可多标约 150–200 词。对后来标注结果的非正式检查表明，强制区分无法做到一致。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-70">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=11">PDF 第 11 页</a> · 英文原文</p>
<p>As a result of this experiment, the originally proposed skeletal representation was adopted, without a forced distinction between arguments and adjuncts. Even after extended training, performance varies markedly by annotator, with speeds on the task of correcting skeletal structure without requiring a distinction between arguments and adjuncts ranging from approximately 750 words per hour to well over 1,000 words per hour after three or four months’ experience. The fastest annotators work in bursts of well over 1,500 words per hour alternating with brief rests. At an average rate of 750 words per hour, a team of five part-time annotators annotating three hours a day should maintain an output of about 2.5 million words a year of “treebanked” sentences, with each sentence corrected once.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>根据这一实验，我们采纳了原先提出的骨架表示，不强制区分论元与附加语。即使长期训练后，标注者之间的表现也相差很大。在不要求区分论元和附加语的骨架结构校订任务中，积累三四个月经验后，速度从每小时约 750 词到远超 1,000 词不等。最快的标注者会在短暂休息之间分段冲刺，速度远超每小时 1,500 词。按每小时 750 词的平均速度，五名兼职标注员每天各标三小时，每句校订一次，一年应该能稳定产出约 250 万词经过树库标注的句子。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-71">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=11">PDF 第 11 页</a> · 英文原文</p>
<p>It is worth noting that experienced annotators can proofread previously corrected material at very high speeds. A parsed subcorpus of over 1 million words was recently proofread at an average speed of approximately 4,000 words per annotator per hour. At this rate of productivity, annotators are able to find and correct gross errors in parsing, but do not have time to check, for example, whether they agree with all prepositional phrase attachments.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>值得注意的是，有经验的标注者能极快地复核已校订的材料。最近，一个超过一百万词的句法分析子库，复核的平均速度约为每人每小时 4,000 词。按这样的速度，标注者能够找出并改正明显的分析错误，却没有时间逐一检查，例如他们是否赞同所有介词短语的挂接。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-17">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=12">PDF 第 12 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-72">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=12">PDF 第 12 页</a> · 英文原文</p>
<p>Annotators correct this simplified structure using a mouse-based interface. Their primary job is to “glue” fragments together, but they must also correct incorrect parses and delete some structure. Single mouse clicks perform the following tasks, among others. The interface correctly reindents the structure whenever necessary.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>标注者使用鼠标界面校正这一简化结构。主要任务是把碎片“粘”起来，但也得纠正分析错误，删除一些结构。单击鼠标可以完成下面这些操作等。必要时，界面会自动调整结构的缩进。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-73">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=12">PDF 第 12 页</a> · 英文原文</p>
<p>Attach constituents labeled ?. This is done by pressing down the appropriate mouse button on or immediately after the ?, moving the mouse onto or immediately after the label of the intended parent and releasing the mouse. Attaching constituents automatically deletes their ? label.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>挂接标有问号的成分。在问号处或紧随其后按住相应鼠标键，将鼠标移到预定父节点的标签处或紧随其后，再松开按键。挂接成分会自动删除它的问号。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-74">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=12">PDF 第 12 页</a> · 英文原文</p>
<p>Promote a constituent up one level of structure, making it a sibling of its current parent.<br>Delete a pair of constituent brackets.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>将成分向上提升一层，使它与当前父节点成为兄弟节点。<br>删去一对成分括号。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-75">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=13">PDF 第 13 页</a> · 英文原文</p>
<p>Create a pair of brackets around a constituent. This is done by typing a constituent tag and then sweeping out the intended constituent with the mouse. The tag is checked to assure that it is a legal label.<br>Change the label of a constituent. The new tag is checked to assure that it is legal.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>在某成分两侧添加一对括号。先键入成分标签，再用鼠标划选这个成分。系统会检查这个标签是否合法。<br>修改成分标签。新标签也会经过合法性检查。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-18">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=13">PDF 第 13 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-76">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=13">PDF 第 13 页</a> · 英文原文</p>
<p>Most prominently, all internal structure of the NP up through the head and including any single-word post-head modifiers is left unannotated.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>最明显的是，名词短语从开头一直到中心语，以及紧随中心语的任何单词修饰语，这部分的内部结构全部不作标注。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-77">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=13">PDF 第 13 页</a> · 英文原文</p>
<p>As noted above in connection with POS tagging, a major goal of the Treebank project is to allow annotators only to indicate structure of which they were certain. The Treebank provides two notational devices to ensure this goal: the X constituent label and so-called “pseudo-attachment.” The X constituent label is used if an annotator is sure that a sequence of words is a major constituent but is unsure of its syntactic category; in such cases, the annotator simply brackets the sequence and labels it X. The second notational device, pseudo-attachment, has two primary uses. On the one hand, it is used to annotate what Kay has called permanent predictable ambiguities, allowing an annotator to indicate that a structure is globally ambiguous even given the surrounding context (annotators always assign structure to a sentence on the basis of its context).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>正如上文谈到词性标注时所说，树库项目的一大目标是让标注者只标出自己确信的结构。为此，树库提供了两种记号：成分标签 X 和所谓的“伪挂接”。当标注者确信一串词构成主要成分，却拿不准它的句法类别时，只需加上括号、标为 X。第二种记号“伪挂接”主要有两种用途。一方面，用来标注 Kay 所说的永久可预测歧义，使标注者能够指出，即使考虑上下文，某结构总体上仍有歧义（标注者一向是根据上下文给句子指派结构的）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-19">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=14">PDF 第 14 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-78">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=14">PDF 第 14 页</a> · 英文原文</p>
<p>11 This use of pseudo-attachment is identical to its original use in Church's parser (Church 1980).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>原注 11：这里伪挂接的用法与它最初在 Church 的分析器中的用法相同（Church 1980）。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-79">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=14">PDF 第 14 页</a> · 英文原文</p>
<p>A second use of pseudo-attachment is to allow annotators to represent the “underlying” position of extraposed elements; in addition to being attached in its superficial position in the tree, the extraposed constituent is pseudoattached within the constituent to which it is semantically related. Note that except for the device of pseudo-attachment, the skeletal analysis of the Treebank is entirely restricted to simple context-free trees.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>伪挂接的第二个用途，是让标注者表示外置成分的“深层”位置。外置成分除了挂在树上表层出现的位置，还会伪挂接在与其语义相关的成分之内。请注意，除伪挂接这一机制外，树库的骨架分析完全限于简单的上下文无关树。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-80">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=14">PDF 第 14 页</a> · 英文原文</p>
<p>The reader may have noticed that the ADJP brackets in Figure 4 have vanished in Figure 5. For the sake of the overall efficiency of the annotation task, we leave all ADJP brackets in the simplified structure, with the annotators expected to remove many of them during annotation. The reason for this is somewhat complex, but provides a good example of the considerations that come into play in designing the details of annotation methods. The first relevant fact is that Fidditch only outputs ADJP brackets within NPs for adjective phrases containing more than one lexical item. To be consistent, the final structure must contain ADJP nodes for all adjective phrases within NPs or for none; we have chosen to delete all such nodes within NPs under normal circumstances. (This does not affect the use of the ADJP tag for predicative adjective phrases outside of NPs.) In a seemingly unrelated guideline, all coordinate structures are annotated in the Treebank; such coordinate structures are represented by Chomsky-adjunction when the two conjoined constituents bear the same label. This means that if an NP contains coordinated adjective phrases, then an ADJP tag will be used to tag that coordination, even though simple ADJPs within NPs will not bear an APJP tag. Experience has shown that annotators can delete pairs of brackets extremely quickly using the mouse-based tools, whereas creating brackets is a much slower operation. Because the coordination of adjectives is quite common, it is more efficient to leave in ADJP labels, and delete them if they are not part of a coordinate structure, than to reintroduce them if necessary.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>读者也许注意到，图 4 中的 ADJP 括号在图 5 中消失了。为了提高标注的总体效率，我们在简化结构时保留所有 ADJP 括号，而预计标注者会在标注时删掉其中很多。理由稍有些复杂，却能很好地说明设计标注方法的细节时有哪些考虑。首先，Fidditch 在名词短语内部只为含有多个词项的形容词短语输出 ADJP 括号。为保持一致，最终结构中名词短语内部的形容词短语，要么都有 ADJP 节点，要么都没有。我们选择在通常情况下删去名词短语内部的所有这类节点。（这并不影响名词短语外作谓语的形容词短语使用 ADJP 标签。）另一条看似无关的规定是，树库标注所有并列结构；当两个并列成分具有相同标签时，用乔姆斯基式附加表示。这意味着，如果一个名词短语含有并列的形容词短语，就要用 ADJP 标出这处并列，即使名词短语内的简单形容词短语并不标 ADJP（此处原刊作 APJP）。经验表明，用鼠标工具删除一对括号极快，创建括号却慢得多。形容词并列相当常见，所以先留下 ADJP 标签，不属于并列结构时再删，反而比需要时再补更高效。</p>
</div>
</div>

## §5：为什么两列总数差了二百万？ { #size }

[原文定位 · 第 326–328 页 · PDF 第 14 页](https://aclanthology.org/J93-2004.pdf#page=14)

<div class="cl-parallel-pair" id="pair-20">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=14">PDF 第 14 页</a> · 英文原文</p>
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

<div class="cl-parallel-pair" id="pair-81">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=14">PDF 第 14 页</a> · 英文原文</p>
<p>All the materials listed in Table 4 are available on CD-ROM to members of the Linguistic Data Consortium. About 3 million words of POS-tagged material and a small sampling of skeletally parsed text are available as part of the first Association for Computational Linguistics/Data Collection Initiative CD-ROM, and a somewhat larger subset of materials is available on cartridge tape directly from the Penn Treebank Project.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>表 4 所列材料，语言数据联盟的成员都可从光盘获得。约 300 万词的词性标注材料与少量句法骨架分析样本收入计算语言学学会／数据收集计划的第一张光盘；另有稍大的材料子集，可以直接向宾州树库项目获取盒式磁带。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-82">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>Some comments on the materials included:</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>关于所收录的材料，补充说明如下：</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-83">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>Department of Energy abstracts are scientific abstracts from a variety of disciplines. All of the skeletally parsed Dow Jones Newswire materials are also available as digitally recorded read speech as part of the DARPA WSJ-CSR1 corpus, available through the Linguistic Data Consortium.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>能源部的摘要是多个学科的科学文献摘要。<br>所有做过骨架句法分析的道琼斯新闻材料，也有以数字方式录制的朗读语音，收入 DARPA WSJ-CSR1 语料库，可通过语言数据联盟获取。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-84">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>The Department of Agriculture materials include short bulletins on such topics as when to plant various flowers and how to can various vegetables and fruits.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>农业部的材料包括介绍何时种植各种花卉、如何将各种蔬果制成罐头等内容的短篇公报。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-85">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>The Library of America texts are 5,000-10,000 word passages, mainly book chapters, from a variety of American authors including Mark Twain, Henry Adams, Willa Cather, Herman Melville, W. E. B. Dubois, and Ralph Waldo Emerson.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>“美国文库”文本是每篇 5,000–10,000 词的选段，主要是书籍章节，出自马克·吐温、亨利·亚当斯、薇拉·凯瑟、赫尔曼·梅尔维尔、W. E. B. 杜波依斯和拉尔夫·沃尔多·爱默生等多位美国作家。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-86">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>The MUC-3 texts are all news stories from the Federal News Service about terrorist activities in South America. Some of these texts are translations of Spanish news stories or transcripts of radio broadcasts. They are taken from training materials for the Third Message Understanding Conference.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>MUC-3 文本全部是联邦新闻社有关南美洲恐怖活动的新闻报道。其中有些是西班牙语新闻的译文或广播转写稿。它们取自第三届消息理解会议的训练材料。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-87">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>The Brown Corpus materials were completely retagged by the Penn Treebank project starting from the untagged version of the Brown Corpus (Francis 1964).</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>Brown 语料库材料由宾州树库项目从未标注版（Francis 1964）开始，全部重新标注。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-88">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>The IBM sentences are taken from IBM computer manuals; they are chosen to contain a vocabulary of 3,000 words, and are limited in length.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>IBM 的例句取自 IBM 计算机手册，经过挑选，总词汇量 3,000 词，并限制句长。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-89">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>The ATIS sentences are transcribed versions of spontaneous sentences collected as training materials for the DARPA Air Travel Information System project.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>ATIS 例句是自然说出的句子的转写，搜集这些句子是为了给 DARPA 航空旅行信息系统项目提供训练材料。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-90">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=15">PDF 第 15 页</a> · 英文原文</p>
<p>The entire corpus has been tagged for POS information, at an estimated error rate of approximately 3%.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>整个语料库都已完成词性标注，估计错误率约为 3%。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-21">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=16">PDF 第 16 页</a> · 英文原文</p>
<p>The POS-tagged version of the Library of America texts and the Department of Agriculture bulletins have been corrected twice (each by a different annotator), and the corrected files were then carefully adjudicated; we estimate the error rate of the adjudicated version at well under 1%.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>“美国文库”文本和农业部公报的词性标注版都由两名不同的标注者各校订一次，再对校订文件仔细仲裁。我们估计，经仲裁的版本错误率远低于 1%。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-91">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=16">PDF 第 16 页</a> · 英文原文</p>
<p>Using a version of PARTS retrained on the entire preliminary corpus and adjudicating between the output of the retrained version and the preliminary version of the corpus, we plan to reduce the error rate of the final version of the corpus to approximately 1%. All the skeletally parsed materials have been corrected once, except for the Brown materials, which have been quickly proofread an additional time for gross parsing errors.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>我们计划用全部初步语料重新训练 PARTS，然后在新版输出与初步标注版之间作仲裁，把最终版语料库的错误率降到约 1%。所有作过骨架句法分析的材料均已校订一次，Brown 的材料还额外快速校读过一遍，以排查明显的句法分析错误。</p>
</div>
</div>

<details><summary>自测：能据此写“整个树库的句法标注错误率低于 1%”吗？</summary><p>不能。这里说的是两类材料，标注层是词性，且经过两次校订和仲裁。原文对全部词性标注给出的估计约为 3%；两者都不是整个树库的句法错误率。</p></details>

## §5.2 后续方向：树里还有什么没标出来？ { #future }

<div class="cl-parallel-pair" id="pair-92">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=16">PDF 第 16 页</a> · 英文原文</p>
<p>A large number of research efforts, both at the University of Pennsylvania and elsewhere, have relied on the output of the Penn Treebank Project to date. A few examples already in print: a number of projects investigating stochastic parsing have used either the POS-tagged materials (Magerman and Marcus 1990; Brill et al. 1990; Brill 1991) or the skeletally parsed corpus (Weischedel et al. 1991; Pereira and Schabes 1992). The POS-tagged corpus has also been used to train a number of different POS taggers including Meteer, Schwartz, and Weischedel (1991), and the skeletally parsed corpus has been used in connection with the development of new methods to exploit intonational cues in disambiguating the parsing of spoken sentences (Veilleux and Ostendorf 1992). The Penn Treebank has been used to bootstrap the development of lexicons for particular applications (Robert Ingria, personal communication) and is being used as a source of examples for linguistic theory and psychological modelling (e.g. Niv 1991). To aid in the search for specific examples of grammatical phenomena using the Treebank, Richard Pito has developed tgrep, a tool for very fast context-free pattern matching against the skeletally parsed corpus, which is available through the Linguistic Data Consortium.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>迄今宾夕法尼亚大学和其他地方已有大量研究使用宾州树库项目的成果。举几个已发表的例子：多项概率句法分析研究使用了词性标注材料（Magerman 和 Marcus 1990；Brill 等 1990；Brill 1991）或骨架句法分析语料（Weischedel 等 1991；Pereira 和 Schabes 1992）。词性标注语料也用于训练多种词性标注器，包括 Meteer、Schwartz 和 Weischedel（1991）的工作；骨架分析语料则用于开发借助语调线索给口语句子的句法分析消歧的新方法（Veilleux 和 Ostendorf 1992）。宾州树库已用于启动面向专门应用的词库建设（Robert Ingria，私人通信），也正在为语言学理论和心理建模提供实例（如 Niv 1991）。为帮助人们用树库检索特定语法现象的例子，Richard Pito 开发了 tgrep。这一工具能对骨架分析语料作极快的上下文无关模式匹配，可通过语言数据联盟获取。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-93">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=16">PDF 第 16 页</a> · 英文原文</p>
<p>While the Treebank is being widely used, the annotation scheme employed has a variety of limitations. Many otherwise clear argument/adjunct relations in the corpus are not indicated because of the current Treebank’s essentially context-free representation. For example, there is at present no satisfactory representation for sentences in which complement noun phrases or clauses occur after a sentential level adverb. Either the adverb is trapped within the VP, so that the complement can occur within the VP where it belongs, or else the adverb is attached to the S, closing off the VP and forcing the complement to attach to the S. This “trapping” problem serves as a limitation for groups that currently use Treebank material semiautomatically to derive lexicons for particular applications. For most of these problems, however, solutions are possible on the basis of mechanisms already used by the Treebank Project. For example, the pseudo-attachment notation can be extended to indicate a variety of crossing dependencies. We have recently begun to use this mechanism to represent various kinds of dislocations, and the Treebank annotators themselves have developed a detailed proposal to extend pseudo-attachment to a wide range of similar phenomena.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>树库虽已得到广泛使用，所用标注方案却有多种局限。目前树库的表示基本上是上下文无关的，因此语料里许多原本清楚的论元与附加语关系都没有标出。例如，充当补足语的名词短语或分句出现在全句副词之后时，目前没有令人满意的表示方法。要么把副词“困”在 VP 里，好让补足语留在它本应所在的 VP 内；要么把副词挂到 S 上，从而提前关闭 VP，迫使补足语也挂到 S。对目前半自动地用树库材料构建专用词库的研究团队，这种“困住”问题构成了限制。不过，多数问题可以凭树库项目已有的机制求解。例如，可以扩展伪挂接记法来表示多种交叉依存。我们最近已开始用这一机制表示各种移位，树库标注者自己也提出了将伪挂接推广到许多类似现象的详细方案。</p>
</div>
</div>

<div class="paper-lesson" markdown="block">

<div class="lesson-label">课程讲解</div>

把句子简化成“动词 V｜全句副词｜宾语 NP”。如果只有连续的括号，要让 V 和 NP 在同一个 VP 里，夹在中间的副词就也被括进去了。如果在副词前闭合 VP，NP 又留在外面。这是表示方法的限制，不能一概归咎于标注者粗心。

</div>

<div class="cl-parallel-pair" id="pair-94">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=16">PDF 第 16 页</a> · 英文原文</p>
<p>A variety of inconsistencies in the annotation scheme used within the Treebank have also become apparent with time. The annotation schemes for some syntactic categories should be unified to allow a consistent approach to determining predicate-argument structure. To take a very simple example, sentential adverbs attach under VP when they occur between auxiliaries and predicative ADJPs, but attach under S when they occur between auxiliaries and VPs. These structures need to be regularized.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>时间一长，树库标注方案中的多种不一致也逐渐显现。一些句法类别的标注方案应该统一，以便用一致的方法确定谓词－论元结构。举个很简单的例子，全句副词处在助动词和表语性 ADJP 之间时挂在 VP 下，处在助动词和 VP 之间时却挂在 S 下。这些结构需要规范化。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-95">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=16">PDF 第 16 页</a> · 英文原文</p>
<p>As the current Treebank has been exploited by a variety of users, a significant number have expressed a need for forms of annotation richer than provided by the project's first phase. Some users would like a less skeletal form of annotation of surface grammatical structure, expanding the essentially context-free analysis of the current Penn Treebank to indicate a wide variety of noncontiguous structures and dependencies. A wide range of Treebank users now strongly desire a level of annotation that makes explicit some form of predicate-argument structure. The desired level of representation would make explicit the logical subject and logical object of the verb, and would indicate, at least in clear cases, which subconstituents serve as arguments of the underlying predicates and which serve as modifiers.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>随着越来越多用户使用当前的树库，相当一部分人表示需要比项目第一阶段更丰富的标注。有些用户希望表层语法结构不只标出这么简略的骨架，而要扩展目前基本上上下文无关的分析，标出多种不连续结构和依存关系。如今，许多不同领域的树库用户都迫切希望增加一个明确表达某种谓词－论元结构的标注层。这个层次要明确动词的逻辑主语和逻辑宾语，至少在关系清楚时，还要标出哪些子成分是深层谓词的论元，哪些是修饰语。</p>
</div>
</div>

<div class="cl-parallel-pair" id="pair-96">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://aclanthology.org/J93-2004.pdf#page=17">PDF 第 17 页</a> · 英文原文</p>
<p>During the next phase of the Treebank project, we expect to provide both a richer analysis of the existing corpus and a parallel corpus of predicate-argument structures. This will be done by first enriching the annotation of the current corpus, and then automatically extracting predicate-argument structure, at the level of distinguishing logical subjects and objects, and distinguishing arguments from adjuncts for clear cases. Enrichment will be achieved by automatically transforming the current Penn Treebank into a level of structure close to the intended target, and then completing the conversion by hand.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">中文译文</p>
<p>在树库项目的下一阶段，我们期望既为现有语料提供更丰富的分析，也提供一套与之平行的谓词－论元结构语料。做法是先丰富现有语料的标注，再自动提取谓词－论元结构，做到区分逻辑主语和宾语，并在明确的情况下区分论元和附加语。丰富标注的办法是，先自动把当前的宾州树库转换到接近预定目标的结构层次，再手工完成其余转换。</p>
</div>
</div>

## 出处与范围 { #credits }

Mitchell P. Marcus、Beatrice Santorini、Mary Ann Marcinkiewicz（1993），[Building a Large Annotated Corpus of English: The Penn Treebank](https://aclanthology.org/J93-2004/)，Computational Linguistics 19(2)，313–330 页。[出版版 PDF](https://aclanthology.org/J93-2004.pdf)。本页按原刊顺序对读 §1–5.2，保留表 1–4、图 1–5，并译出原注 1–11。历史联络信息、原注 12、致谢及参考文献请见[原刊第 326 页](https://aclanthology.org/J93-2004.pdf#page=14)及[第 329–330 页](https://aclanthology.org/J93-2004.pdf#page=17)。论文授权不等于树库原始数据的使用许可。

论文原文和标明的论文原件 © 1993 Association for Computational Linguistics。依照 [ACL 版权政策](https://aclanthology.org/faq/copyright/)，本页论文正文、图表及其中文改编按 [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/) 署名、非商业、相同方式共享，不适用仓库代码的 MIT 许可。正文按原文顺序重排、合并印刷断行、调整标点和脚注排版，图片从正式版裁出；中译为非官方译稿。讲解和算例由课程编写。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
