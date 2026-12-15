---
search:
  boost: 0.25
---

# BERT：原文、中文译文与分节讲解

**材料范围：**覆盖正式发表版摘要及主文 §§1–6 的全部正文段落（论文页码 4171–4179）。 未收入原图 1–2、原表 1–7 的本体及说明、脚注正文、致谢、参考文献及附录；保留正文中对它们的定位。英文按原 PDF 移除断行、还原行末断字、整理公式和符号排版；右栏是非官方中文译文，下方讲解和插图由课程原创。

**原作：** Jacob Devlin、Ming-Wei Chang、Kenton Lee、Kristina Toutanova，NAACL-HLT 2019，4171–4186。[正式论文与 DOI](https://aclanthology.org/N19-1423/) · [原文 PDF](https://aclanthology.org/N19-1423.pdf)。原文 © 2019 Association for Computational Linguistics；英文节选及非官方中译按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供。本课重新对齐段落、排版和翻译，未收入部分见上方；授权材料不适用仓库根 MIT 许可。教学讲解与自绘图另行标出。

[返回中英对读目录](index.md) · [原文精读](../paper-analysis/neural.md#bert) · [只读中文译稿](../paper-chinese/bert-translation.md)

电脑左英文、右中文；手机逐段上下排列。节后的「图文讲解」是课程内容，不是论文译文。

## 摘要 · Abstract { #abstract }

<div class="cl-parallel-pair" id="abstract-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#abstract-pair-1">段 1</a> · 英文原文</p>

We introduce a new language representation model called BERT, which stands for Bidirectional Encoder Representations from Transformers. Unlike recent language representation models (Peters et al., 2018a; Radford et al., 2018), BERT is designed to pre-train deep bidirectional representations from unlabeled text by jointly conditioning on both left and right context in all layers. As a result, the pre-trained BERT model can be fine-tuned with just one additional output layer to create state-of-the-art models for a wide range of tasks, such as question answering and language inference, without substantial task-specific architecture modifications.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们提出一种新的语言表示模型 BERT，全称是“来自 Transformer 的双向编码器表示”（Bidirectional Encoder Representations from Transformers）。与近期的语言表示模型（Peters 等，2018a；Radford 等，2018）不同，BERT 设计为在无标注文本上预训练深度双向表示，每一层同时以左、右语境为条件。因此，预训练的 BERT 只须添加一个输出层即可微调，不必针对任务大幅改动网络架构，就能为问答、语言推理等多种任务构建达到当时最优水平的模型。

</div>

</div>

<div class="cl-parallel-pair" id="abstract-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#abstract-pair-2">段 2</a> · 英文原文</p>

BERT is conceptually simple and empirically powerful. It obtains new state-of-the-art results on eleven natural language processing tasks, including pushing the GLUE score to 80.5% (7.7% point absolute improvement), MultiNLI accuracy to 86.7% (4.6% absolute improvement), SQuAD v1.1 question answering Test F1 to 93.2 (1.5 point absolute improvement) and SQuAD v2.0 Test F1 to 83.1 (5.1 point absolute improvement).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

BERT 在概念上简单，在实验上表现出色。它在 11 项自然语言处理任务上取得了新的当时最佳结果，其中 GLUE 得分达到 80.5%（绝对提高 7.7 个百分点），MultiNLI 准确率达到 86.7%（绝对提高 4.6 个百分点），SQuAD v1.1 问答测试集 F1 达到 93.2（绝对提高 1.5 分），SQuAD v2.0 测试集 F1 达到 83.1（绝对提高 5.1 分）。

</div>

</div>

### 图文讲解 { #abstract-lesson }

<div class="cl-parallel-page" markdown="block">

**阅读任务：拆开三层主张。** 方法是逐层用左右语境预训练表示；迁移办法是保留编码器、为任务增添输出层并微调；结果是 2019 年论文所选任务的成绩。把这三层各写一句，避免把“比当时基线高”偷换成“今天依然最好”。

**先核一组数字。** 80.5 与 72.8 相减是 7.7 个点，而不是相对增长 7.7%。原文 §4.1 一边报告官方 GLUE 榜单，另一边在表 1 报告排除 WNLI 的均值。读前先圈出“官方榜单/表内平均”两个口径，别把 80.5 和 82.1 当成互相矛盾。

</div>

## 1 引言 · Introduction { #sec-1 }

<div class="cl-parallel-pair" id="sec-1-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-1-pair-1">段 1</a> · 英文原文</p>

Language model pre-training has been shown to be effective for improving many natural language processing tasks (Dai and Le, 2015; Peters et al., 2018a; Radford et al., 2018; Howard and Ruder, 2018). These include sentence-level tasks such as natural language inference (Bowman et al., 2015; Williams et al., 2018) and paraphrasing (Dolan and Brockett, 2005), which aim to predict the relationships between sentences by analyzing them holistically, as well as token-level tasks such as named entity recognition and question answering, where models are required to produce fine-grained output at the token level (Tjong Kim Sang and De Meulder, 2003; Rajpurkar et al., 2016).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

已有工作表明，语言模型预训练能够改善许多自然语言处理任务（Dai 与 Le，2015；Peters 等，2018a；Radford 等，2018；Howard 与 Ruder，2018）。这些任务既包括自然语言推理（Bowman 等，2015；Williams 等，2018）和释义识别（Dolan 与 Brockett，2005）等句子级任务，旨在整体分析句子以预测句间关系；也包括命名实体识别和问答等词元级任务，要求模型给出细到词元的输出（Tjong Kim Sang 与 De Meulder，2003；Rajpurkar 等，2016）。

</div>

</div>

<div class="cl-parallel-pair" id="sec-1-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-1-pair-2">段 2</a> · 英文原文</p>

There are two existing strategies for applying pre-trained language representations to down-stream tasks: feature-based and fine-tuning. The feature-based approach, such as ELMo (Peters et al., 2018a), uses task-specific architectures that include the pre-trained representations as additional features. The fine-tuning approach, such as the Generative Pre-trained Transformer (OpenAI GPT) (Radford et al., 2018), introduces minimal task-specific parameters, and is trained on the downstream tasks by simply fine-tuning all pre-trained parameters. The two approaches share the same objective function during pre-training, where they use unidirectional language models to learn general language representations.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

当时将预训练的语言表示用于下游任务有两种策略：基于特征与微调。基于特征的方法，例如 ELMo（Peters 等，2018a），使用任务专属架构，把预训练表示作为额外特征。微调方法，例如生成式预训练 Transformer（OpenAI GPT；Radford 等，2018），只引入极少的任务专属参数，在下游任务上微调全部预训练参数。两者在预训练时有相同的目标函数，都是用单向语言模型学习通用语言表示。

</div>

</div>

<div class="cl-parallel-pair" id="sec-1-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-1-pair-3">段 3</a> · 英文原文</p>

We argue that current techniques restrict the power of the pre-trained representations, especially for the fine-tuning approaches. The major limitation is that standard language models are unidirectional, and this limits the choice of architectures that can be used during pre-training. For example, in OpenAI GPT, the authors use a left-to-right architecture, where every token can only attend to previous tokens in the self-attention layers of the Transformer (Vaswani et al., 2017). Such restrictions are sub-optimal for sentence-level tasks, and could be very harmful when applying fine-tuning based approaches to token-level tasks such as question answering, where it is crucial to incorporate context from both directions.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们认为，当时的技术限制了预训练表示的能力，对微调方法尤其如此。主要局限在于标准语言模型是单向的，从而限制了预训练时的架构选择。比如 OpenAI GPT 使用从左到右的架构，每个词元在 Transformer（Vaswani 等，2017）的自注意力层只能关注此前的词元。这类限制对句子级任务并不理想；当微调用于问答等词元级任务时，可能严重影响结果，因为这类任务需要利用两侧的语境。

</div>

</div>

<div class="cl-parallel-pair" id="sec-1-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-1-pair-4">段 4</a> · 英文原文</p>

In this paper, we improve the fine-tuning based approaches by proposing BERT: Bidirectional Encoder Representations from Transformers. BERT alleviates the previously mentioned unidirectionality constraint by using a “masked language model” (MLM) pre-training objective, inspired by the Cloze task (Taylor, 1953). The masked language model randomly masks some of the tokens from the input, and the objective is to predict the original vocabulary id of the masked word based only on its context. Unlike left-to-right language model pre-training, the MLM objective enables the representation to fuse the left and the right context, which allows us to pre-train a deep bidirectional Transformer. In addition to the masked language model, we also use a “next sentence prediction” task that jointly pre-trains text-pair representations. The contributions of our paper are as follows:

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本文提出 BERT 来改进基于微调的方法。BERT 即来自 Transformer 的双向编码器表示。受完形填空（Taylor，1953）启发，BERT 使用“掩码语言模型”（MLM）作为预训练目标，从而缓解前述单向性限制。掩码语言模型随机遮住输入中的部分词元，目标是只根据语境预测被遮住词元原先的词表编号。不同于从左到右预训练，MLM 使表示能够融合两侧语境，因而可预训练深度双向 Transformer。除 MLM 外，我们还用“下一句预测”任务来联合预训练文本对表示。本文的贡献如下：

</div>

</div>

<div class="cl-parallel-pair" id="sec-1-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-1-pair-5">段 5</a> · 英文原文</p>

• We demonstrate the importance of bidirectional pre-training for language representations. Unlike Radford et al. (2018), which uses unidirectional language models for pre-training, BERT uses masked language models to enable pre-trained deep bidirectional representations. This is also in contrast to Peters et al. (2018a), which uses a shallow concatenation of independently trained left-to-right and right-to-left LMs.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

• 我们证明了双向预训练对语言表示的重要性。Radford 等（2018）使用单向语言模型预训练，而 BERT 借助掩码语言模型预训练深度双向表示。这也不同于 Peters 等（2018a）把分别训练的从左到右和从右到左模型作浅层拼接的做法。

</div>

</div>

<div class="cl-parallel-pair" id="sec-1-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-1-pair-6">段 6</a> · 英文原文</p>

• We show that pre-trained representations reduce the need for many heavily-engineered task-specific architectures. BERT is the first fine-tuning based representation model that achieves state-of-the-art performance on a large suite of sentence-level and token-level tasks, outperforming many task-specific architectures.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

• 我们表明，预训练表示降低了对多种经过繁复设计的任务专属架构的需求。BERT 是首个在一大组句子级和词元级任务上达到当时最佳表现的微调型表示模型，超过多种任务专属架构。

</div>

</div>

<div class="cl-parallel-pair" id="sec-1-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-1-pair-7">段 7</a> · 英文原文</p>

• BERT advances the state of the art for eleven NLP tasks. The code and pre-trained models are available at https://github.com/google-research/bert.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

• BERT 推进了 11 项 NLP 任务的当时最优水平。代码与预训练模型发布于 https://github.com/google-research/bert 。

</div>

</div>

### 图文讲解 { #sec-1-lesson }

<div class="cl-parallel-page" markdown="block">

**为什么要分清输出粒度？** 给“校车今天停运”；判断它和“今天没有校车可搭”是否相互蕴含，只须给这对文本一个标签；找“什么时候停运”则必须指出“今天”所在位置。前者可用一个总表示，后者的输出要落在词元上。

**右文真正起作用的例子。** 比较“通知称，明早　开门”和“通知称，明早　暂不开放”。如果问题是判断“明早”对应哪种安排，后续文字有答题价值；但如果任务是按顺序书写下一词，未来文字不能当输入。不要用理解任务的双向优势为生成时偷看答案辩护。

</div>

## 2 相关工作 · Related Work { #sec-2 }

<div class="cl-parallel-pair" id="sec-2-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-2-pair-1">段 1</a> · 英文原文</p>

There is a long history of pre-training general language representations, and we briefly review the most widely-used approaches in this section.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

通用语言表示的预训练已有很长历史，本节简要回顾使用最广的几类方法。

</div>

</div>

### 图文讲解 { #sec-2-lesson }

<div class="cl-parallel-page" markdown="block">

**搭一张读文献的对照表。** 从此节挑三篇，记录“预训练有什么标签 / 下游传走什么 / 下游重新学什么”。横向对比所迁移的信息，不要只按发布日期背模型名字；这样到读 §5.3 才能解释为何同一个 BERT 也可用作固定特征。

</div>

## 2.1 基于特征的无监督方法 { #sec-2-1 }

<div class="cl-parallel-pair" id="sec-2-1-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-2-1-pair-1">段 1</a> · 英文原文</p>

Learning widely applicable representations of words has been an active area of research for decades, including non-neural (Brown et al., 1992; Ando and Zhang, 2005; Blitzer et al., 2006) and neural (Mikolov et al., 2013; Pennington et al., 2014) methods. Pre-trained word embeddings are an integral part of modern NLP systems, offering significant improvements over embeddings learned from scratch (Turian et al., 2010). To pre-train word embedding vectors, left-to-right language modeling objectives have been used (Mnih and Hinton, 2009), as well as objectives to discriminate correct from incorrect words in left and right context (Mikolov et al., 2013).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

学习适用范围广的词表示已有几十年研究历史，包括非神经方法（Brown 等，1992；Ando 与 Zhang，2005；Blitzer 等，2006）和神经方法（Mikolov 等，2013；Pennington 等，2014）。预训练词向量是当时 NLP 系统不可或缺的一部分，与从头学习向量相比能显著改善结果（Turian 等，2010）。预训练词向量时，有人采用从左到右的语言建模目标（Mnih 与 Hinton，2009），也有人通过左右语境判断某个词是否合适（Mikolov 等，2013）。

</div>

</div>

<div class="cl-parallel-pair" id="sec-2-1-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-2-1-pair-2">段 2</a> · 英文原文</p>

These approaches have been generalized to coarser granularities, such as sentence embeddings (Kiros et al., 2015; Logeswaran and Lee, 2018) or paragraph embeddings (Le and Mikolov, 2014). To train sentence representations, prior work has used objectives to rank candidate next sentences (Jernite et al., 2017; Logeswaran and Lee, 2018), left-to-right generation of next sentence words given a representation of the previous sentence (Kiros et al., 2015), or denoising auto-encoder derived objectives (Hill et al., 2016).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这些办法也被推广到更粗的粒度，如句子向量（Kiros 等，2015；Logeswaran 与 Lee，2018）和段落向量（Le 与 Mikolov，2014）。为训练句子表示，已有工作尝试对下一句的候选项排序（Jernite 等，2017；Logeswaran 与 Lee，2018），给定前一句的表示从左到右生成下一句的词（Kiros 等，2015），或采用由去噪自编码器发展而来的目标（Hill 等，2016）。

</div>

</div>

<div class="cl-parallel-pair" id="sec-2-1-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-2-1-pair-3">段 3</a> · 英文原文</p>

ELMo and its predecessor (Peters et al., 2017, 2018a) generalize traditional word embedding research along a different dimension. They extract context-sensitive features from a left-to-right and a right-to-left language model. The contextual representation of each token is the concatenation of the left-to-right and right-to-left representations. When integrating contextual word embeddings with existing task-specific architectures, ELMo advances the state of the art for several major NLP benchmarks (Peters et al., 2018a) including question answering (Rajpurkar et al., 2016), sentiment analysis (Socher et al., 2013), and named entity recognition (Tjong Kim Sang and De Meulder, 2003). Melamud et al. (2016) proposed learning contextual representations through a task to predict a single word from both left and right context using LSTMs. Similar to ELMo, their model is feature-based and not deeply bidirectional. Fedus et al. (2018) shows that the cloze task can be used to improve the robustness of text generation models.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

ELMo 及其前身（Peters 等，2017，2018a）沿另一维度扩展了传统词向量研究。它们从一个从左到右的语言模型和一个从右到左的语言模型提取随语境变化的特征，再拼接两种方向的表示，得到每个词元的语境表示。将这种表示融入已有的任务专属架构，ELMo 推进了问答（Rajpurkar 等，2016）、情感分析（Socher 等，2013）和命名实体识别（Tjong Kim Sang 与 De Meulder，2003）等几个主要 NLP 基准的当时最佳表现（Peters 等，2018a）。Melamud 等（2016）提出用 LSTM 根据两侧语境预测一个词来学习语境表示。和 ELMo 一样，它是基于特征的方法，并非深度双向。Fedus 等（2018）表明完形填空可用于改善文本生成模型的稳健性。

</div>

</div>

### 图文讲解 { #sec-2-1-lesson }

<div class="cl-parallel-page" markdown="block">

**两个向量拼起来，不等于两路在每层交流。** 设目标是给“馆”编码。一个单向模型读到左边的“新”，另一单向模型读到右边的“今天开放”，最后把两份各自算出的结果拼接。深度双向编码器则允许位置在一层内根据两侧调整，下一层继续整合。比较的是信息交换发生在哪一步，不是屏幕上有没有两列。

**最小验证。** 固定中心词和左侧，只替换右侧短语；写出哪一支表示能变、哪一支不能变，再说明顶层拼接值为何仍可能变化。

</div>

## 2.2 基于微调的无监督方法 { #sec-2-2 }

<div class="cl-parallel-pair" id="sec-2-2-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-2-2-pair-1">段 1</a> · 英文原文</p>

As with the feature-based approaches, the first works in this direction only pre-trained word embedding parameters from unlabeled text (Collobert and Weston, 2008).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

与基于特征的方法相似，这一方向最早的工作只用无标注文本预训练词向量参数（Collobert 与 Weston，2008）。

</div>

</div>

<div class="cl-parallel-pair" id="sec-2-2-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-2-2-pair-2">段 2</a> · 英文原文</p>

More recently, sentence or document encoders which produce contextual token representations have been pre-trained from unlabeled text and fine-tuned for a supervised downstream task (Dai and Le, 2015; Howard and Ruder, 2018; Radford et al., 2018). The advantage of these approaches is that few parameters need to be learned from scratch. At least partly due to this advantage, OpenAI GPT (Radford et al., 2018) achieved previously state-of-the-art results on many sentence-level tasks from the GLUE benchmark (Wang et al., 2018a). Left-to-right language modeling and auto-encoder objectives have been used for pre-training such models (Howard and Ruder, 2018; Radford et al., 2018; Dai and Le, 2015).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

随后，研究者先用无标注文本预训练能生成语境词元表示的句子或文档编码器，再对有监督的下游任务微调（Dai 与 Le，2015；Howard 与 Ruder，2018；Radford 等，2018）。好处是只须从头学习少量参数。至少部分得益于这一点，OpenAI GPT（Radford 等，2018）在 GLUE 基准（Wang 等，2018a）的多项句子级任务上取得了此前的最佳结果。预训练这类模型曾用过从左到右的语言建模目标及自编码目标（Howard 与 Ruder，2018；Radford 等，2018；Dai 与 Le，2015）。

</div>

</div>

### 图文讲解 { #sec-2-2-lesson }

<div class="cl-parallel-page" markdown="block">

**看参数有没有更新。** 若先用编码器把同一批通知存成定长表示，以后只学习一个分类器，这属于固定特征；若分类误差也反传并改写编码器参数，才是此处的微调。二者都可以从无标注预训练开始，差异在迁移后的处理。

</div>

## 2.3 从有监督数据迁移 { #sec-2-3 }

<div class="cl-parallel-pair" id="sec-2-3-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-2-3-pair-1">段 1</a> · 英文原文</p>

There has also been work showing effective transfer from supervised tasks with large datasets, such as natural language inference (Conneau et al., 2017) and machine translation (McCann et al., 2017). Computer vision research has also demonstrated the importance of transfer learning from large pre-trained models, where an effective recipe is to fine-tune models pre-trained with ImageNet (Deng et al., 2009; Yosinski et al., 2014).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

也有研究表明，可以从数据规模很大的有监督任务有效迁移，比如自然语言推理（Conneau 等，2017）和机器翻译（McCann 等，2017）。计算机视觉的研究也证明了从大型预训练模型迁移的重要性；一种有效办法是微调在 ImageNet 上预训练的模型（Deng 等，2009；Yosinski 等，2014）。

</div>

</div>

### 图文讲解 { #sec-2-3-lesson }

<div class="cl-parallel-page" markdown="block">

**把“监督”问清楚。** 上游监督标注可能来自大语料的蕴含标签、翻译配对或图像类别；下游即使也有人工标签，仍可开展迁移。用上游信号如何得到作为分界，不要见到下游有标签就说没有无监督预训练。

</div>

## 3 BERT：架构与输入输出 { #sec-3 }

<div class="cl-parallel-pair" id="sec-3-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-pair-1">段 1</a> · 英文原文</p>

We introduce BERT and its detailed implementation in this section. There are two steps in our framework: pre-training and fine-tuning. During pre-training, the model is trained on unlabeled data over different pre-training tasks. For fine-tuning, the BERT model is first initialized with the pre-trained parameters, and all of the parameters are fine-tuned using labeled data from the downstream tasks. Each downstream task has separate fine-tuned models, even though they are initialized with the same pre-trained parameters. The question-answering example in Figure 1 will serve as a running example for this section.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本节介绍 BERT 及其具体实现。框架有两步：预训练与微调。预训练时，模型用无标注数据学习不同的预训练任务；微调时，先用预训练参数初始化 BERT，再用下游任务的带标签数据微调所有参数。各下游任务都有各自的微调模型，尽管它们用的是同一组预训练参数作为初始值。下面贯穿本节的例子是原图 1 的问答。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-pair-2">段 2</a> · 英文原文</p>

A distinctive feature of BERT is its unified architecture across different tasks. There is minimal difference between the pre-trained architecture and the final downstream architecture.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

BERT 一个显著特点是不同任务采用统一架构。预训练架构与最终用于下游任务的架构只有很小的差别。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-pair-3">段 3</a> · 英文原文</p>

Model Architecture BERT’s model architecture is a multi-layer bidirectional Transformer encoder based on the original implementation described in Vaswani et al. (2017) and released in the tensor2tensor library.1 Because the use of Transformers has become common and our implementation is almost identical to the original, we will omit an exhaustive background description of the model architecture and refer readers to Vaswani et al. (2017) as well as excellent guides such as “The Annotated Transformer.”

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

模型架构。BERT 是多层双向 Transformer 编码器，以 Vaswani 等（2017）所描述并在 tensor2tensor 库发布的原始实现为基础。Transformer 已较常用，我们的实现也与原版几乎相同，所以不详述架构背景，读者可参阅 Vaswani 等（2017）以及《The Annotated Transformer》等出色的指南。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-pair-4">段 4</a> · 英文原文</p>

In this work, we denote the number of layers (i.e., Transformer blocks) as L, the hidden size as H, and the number of self-attention heads as A. We primarily report results on two model sizes: BERT Base (L=12, H=768, A=12, Total Parameters=110M) and BERT Large (L=24, H=1024, A=16, Total Parameters=340M).

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本文用 $L$ 表示层数（即 Transformer 块的数量），$H$ 表示隐藏维数，$A$ 表示自注意力头数。我们主要报告两种规模：BERT Base（$L=12$、$H=768$、$A=12$，共 1.10 亿参数）和 BERT Large（$L=24$、$H=1024$、$A=16$，共 3.40 亿参数）。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-pair-5">段 5</a> · 英文原文</p>

BERT Base was chosen to have the same model size as OpenAI GPT for comparison purposes. Critically, however, the BERT Transformer uses bidirectional self-attention, while the GPT Transformer uses constrained self-attention where every token can only attend to context to its left.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

为便于比较，BERT Base 的模型规模选得与 OpenAI GPT 相同。关键区别在于：BERT 的 Transformer 使用双向自注意力，而 GPT 的 Transformer 使用受限的自注意力，各词元只能关注它左侧的语境。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-pair-6">段 6</a> · 英文原文</p>

Input/Output Representations To make BERT handle a variety of down-stream tasks, our input representation is able to unambiguously represent both a single sentence and a pair of sentences (e.g., ⟨Question, Answer⟩) in one token sequence. Throughout this work, a “sentence” can be an arbitrary span of contiguous text, rather than an actual linguistic sentence. A “sequence” refers to the input token sequence to BERT, which may be a single sentence or two sentences packed together.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

输入和输出表示。为了应对多种下游任务，BERT 的输入可以在一个词元序列中无歧义地表示单句或两个句子（例如“问题、回答”）。本文中的“句子”可以是任意连续文本片段，不必是语言学意义上的句子；“序列”是送入 BERT 的词元序列，其中可以是一句，也可以是合装的两句。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-pair-7">段 7</a> · 英文原文</p>

We use WordPiece embeddings (Wu et al., 2016) with a 30,000 token vocabulary. The first token of every sequence is always a special classification token ([CLS]). The final hidden state corresponding to this token is used as the aggregate sequence representation for classification tasks. Sentence pairs are packed together into a single sequence. We differentiate the sentences in two ways. First, we separate them with a special token ([SEP]). Second, we add a learned embedding to every token indicating whether it belongs to sentence A or sentence B. As shown in Figure 1, we denote input embedding as E, the final hidden vector of the special [CLS] token as $C\in\mathbb{R}^{H}$, and the final hidden vector for the ith input token as $T_i\in\mathbb{R}^{H}$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们使用词表大小为 30,000 的 WordPiece 向量（Wu 等，2016）。每条序列的开头总是特殊分类词元 [CLS]，它对应的最后一层隐藏状态用作分类任务的整序列表示。句对合装到一条序列里。区分两个句子有两种办法：先用特殊词元 [SEP] 分开；再给每个词元加一个学习得到的向量，标明它属于句子 A 还是句子 B。原图 1 中，$E$ 表示输入向量，$C\in\mathbb{R}^{H}$ 表示特殊词元 [CLS] 的最后一层隐藏向量，$T_i\in\mathbb{R}^{H}$ 表示第 $i$ 个输入词元的最后一层隐藏向量。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-pair-8" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-pair-8">段 8</a> · 英文原文</p>

For a given token, its input representation is constructed by summing the corresponding token, segment, and position embeddings. A visualization of this construction can be seen in Figure 2.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

每个词元的输入表示，由相应的词元向量、段向量和位置向量相加而成。原图 2 将这一过程可视化。

</div>

</div>

### 图文讲解 { #sec-3-lesson }

<div class="cl-parallel-page" markdown="block">

**三个向量怎样相加？** “问题段第 2 位的‘几点’”包含三类信息：是哪一项词元、属于哪一段、出现在什么位置。三个向量维数同为 $H$，对应坐标相加仍是 $H$ 维，不是拼成 $3H$ 维。逐层变换后的向量才是语境表示 $T_i$；它和输入向量 $E$ 不是同一对象。

**[SEP] 与段向量并不重复。** [SEP] 是出现在分隔处的一个词元；段向量却加到每个位置，可标示这一项属于 A 还是 B。画一条短序列 `[CLS] 何时 [SEP] 明早 开门 [SEP]`：给“何时”和“明早”分别贴 A、B 标签，再指出整个序列分类时从哪里读出（原图 1 和原图 2）。

**参数比较不能只看总数。** Base 与 GPT 大小近似不等于只差注意力可见性：训练目标、语料、微调可见性也可能有差别。要归因需要 §5.1 的受控比较。

</div>

## 3.1 如何预训练 BERT { #sec-3-1 }

<div class="cl-parallel-pair" id="sec-3-1-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-1-pair-1">段 1</a> · 英文原文</p>

Unlike Peters et al. (2018a) and Radford et al. (2018), we do not use traditional left-to-right or right-to-left language models to pre-train BERT. Instead, we pre-train BERT using two unsupervised tasks, described in this section. This step is presented in the left part of Figure 1.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

与 Peters 等（2018a）和 Radford 等（2018）不同，我们不使用传统的从左到右或从右到左的语言模型来预训练 BERT，而是使用本节介绍的两种无监督任务，见原图 1 左侧。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-1-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-1-pair-2">段 2</a> · 英文原文</p>

Task #1: Masked LM Intuitively, it is reasonable to believe that a deep bidirectional model is strictly more powerful than either a left-to-right model or the shallow concatenation of a left-to-right and a right-to-left model. Unfortunately, standard conditional language models can only be trained left-to-right or right-to-left, since bidirectional conditioning would allow each word to indirectly “see itself”, and the model could trivially predict the target word in a multi-layered context.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

任务一：掩码语言模型。直观上，深度双向模型的表达能力应严格强于从左到右模型，也应强于把两个方向的单向模型作浅层拼接的模型。但标准条件语言模型只能从左到右或从右到左地训练；如果双向取语境，每个词就能在多层网络中间接“看见自己”，模型便可轻易猜中目标词。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-1-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-1-pair-3">段 3</a> · 英文原文</p>

In order to train a deep bidirectional representation, we simply mask some percentage of the input tokens at random, and then predict those masked tokens. We refer to this procedure as a “masked LM” (MLM), although it is often referred to as a Cloze task in the literature (Taylor, 1953). In this case, the final hidden vectors corresponding to the mask tokens are fed into an output softmax over the vocabulary, as in a standard LM. In all of our experiments, we mask 15% of all WordPiece tokens in each sequence at random. In contrast to denoising auto-encoders (Vincent et al., 2008), we only predict the masked words rather than reconstructing the entire input.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

为了训练深度双向表示，我们随机遮住输入中一定比例的词元，再预测这些被遮住的词元。我们将此过程称作“掩码语言模型”（MLM），文献中常称作完形填空任务（Taylor，1953）。像标准语言模型一样，把掩码位置最后一层的隐藏向量送入覆盖整个词表的输出 softmax。在所有实验中，我们在每条序列中随机选取 15% 的 WordPiece 词元进行掩码。与去噪自编码器（Vincent 等，2008）不同，我们只预测被选中的词，不重建整段输入。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-1-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-1-pair-4">段 4</a> · 英文原文</p>

Although this allows us to obtain a bidirectional pre-trained model, a downside is that we are creating a mismatch between pre-training and fine-tuning, since the [MASK] token does not appear during fine-tuning. To mitigate this, we do not always replace “masked” words with the actual [MASK] token. The training data generator chooses 15% of the token positions at random for prediction. If the i-th token is chosen, we replace the i-th token with (1) the [MASK] token 80% of the time (2) a random token 10% of the time (3) the unchanged i-th token 10% of the time. Then, $T_i$ will be used to predict the original token with cross entropy loss. We compare variations of this procedure in Appendix C.2.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这种办法虽能得到双向预训练模型，但有一个缺点：微调时不会出现 [MASK]，从而使预训练与微调不一致。为了缓解差异，并非每个被选中的位置都会真正换成 [MASK]。训练数据生成器随机选取 15% 的词元位置用于预测。若第 $i$ 个词元被选中，则有 80% 的时候用 [MASK] 替换，10% 换随机词元，10% 保持原来的第 $i$ 项。随后用 $T_i$ 预测原词元，计算交叉熵损失。附录 C.2 对比了这一做法的不同变体。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-1-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-1-pair-5">段 5</a> · 英文原文</p>

Task #2: Next Sentence Prediction (NSP) Many important downstream tasks such as Question Answering (QA) and Natural Language Inference (NLI) are based on understanding the relationship between two sentences, which is not directly captured by language modeling. In order to train a model that understands sentence relationships, we pre-train for a binarized next sentence prediction task that can be trivially generated from any monolingual corpus. Specifically, when choosing the sentences A and B for each pre-training example, 50% of the time B is the actual next sentence that follows A (labeled as IsNext), and 50% of the time it is a random sentence from the corpus (labeled as NotNext). As we show in Figure 1, C is used for next sentence prediction (NSP). Despite its simplicity, we demonstrate in Section 5.1 that pre-training towards this task is very beneficial to both QA and NLI. 6

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

任务二：下一句预测（NSP）。问答（QA）和自然语言推理（NLI）等许多重要的下游任务，都以理解两个句子之间的关系为基础，而语言建模并不直接捕捉这种关系。为训练模型理解句间关系，我们用一个可由任意单语语料轻易生成的下一句二分类任务预训练。对每个预训练样例选取句子 A、B 时，有一半情况中 B 确实紧接 A（记 IsNext），另一半 B 是语料中的随机句子（记 NotNext）。如原图 1 所示，用 $C$ 进行下一句预测。虽然任务简单，§5.1 表明朝这一目标预训练对问答和自然语言推理都很有益。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-1-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-1-pair-6">段 6</a> · 英文原文</p>

The NSP task is closely related to representation-learning objectives used in Jernite et al. (2017) and Logeswaran and Lee (2018). However, in prior work, only sentence embeddings are transferred to down-stream tasks, where BERT transfers all parameters to initialize end-task model parameters.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

NSP 与 Jernite 等（2017）以及 Logeswaran 和 Lee（2018）所用的表示学习目标关系密切。但以前的工作只向下游任务迁移句子向量，BERT 则迁移全部参数来初始化最终任务模型。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-1-pair-7" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-1-pair-7">段 7</a> · 英文原文</p>

Pre-training data The pre-training procedure largely follows the existing literature on language model pre-training. For the pre-training corpus we use the BooksCorpus (800M words) (Zhu et al., 2015) and English Wikipedia (2,500M words). For Wikipedia we extract only the text passages and ignore lists, tables, and headers. It is critical to use a document-level corpus rather than a shuffled sentence-level corpus such as the Billion Word Benchmark (Chelba et al., 2013) in order to extract long contiguous sequences.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

预训练数据。预训练步骤大体遵循既有的语言模型预训练研究。预训练语料用 BooksCorpus（8 亿词；Zhu 等，2015）和英文维基百科（25 亿词）。维基百科只抽取连续正文，忽略列表、表格和标题。为了提取较长的连续序列，关键是使用文档级语料，而非 Billion Word Benchmark（Chelba 等，2013）之类把句子打乱的语料。

</div>

</div>

### 图文讲解 { #sec-3-1-lesson }

<div class="cl-parallel-page" markdown="block">

<figure markdown="span">
![三个阶段：选定计分位置、替换输入词、预测该位置原词。](../assets/paper-chinese/bert.svg)
<figcaption>课程自绘，用于理解论文；不是原论文图。</figcaption>
</figure>

**按图分开“抽谁”和“遮成什么”。** 第一层抽样决定该位置算不算损失（约 15%）；第二层只在已选中位置里决定显示成什么（80/10/10）。假设抽到 20 个位置、分支恰好按比例分配，16 个 `[MASK]`、2 个随机替换、2 个原样保留，预测目标仍是每处替换前的原词元，损失分母是 20。对整条序列而言真正显示 `[MASK]` 的比例约为 $0.15\times0.8=0.12$，不是 80%。

**什么算泄露？** 示意网络里若每个词直接读写自己的真实输入，而每个位置都用原词评分，模型就可能靠抄答案获得低损失，不必学语境。注意 BERT 特意留有 10% 输入不变，那是已选目标的一小支，与把所有目标都明文呈现不同。

**另一次检验：NSP 的负样本从哪里来？** 设 A：“西门今天维修”，B 候选为“请走东门”和随机抽到的“栖息于海岸”。若随机负例常换话题，模型也可能用主题而不是段落连贯性分辨。比较原版随机负例与同主题不同上下文的负例时，把语料、标签比例、训练预算都固定，观察同主题对照的表现。

</div>

## 3.2 如何微调 BERT { #sec-3-2 }

<div class="cl-parallel-pair" id="sec-3-2-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-2-pair-1">段 1</a> · 英文原文</p>

Fine-tuning is straightforward since the self-attention mechanism in the Transformer allows BERT to model many downstream tasks— whether they involve single text or text pairs—by swapping out the appropriate inputs and outputs. For applications involving text pairs, a common pattern is to independently encode text pairs before applying bidirectional cross attention, such as Parikh et al. (2016); Seo et al. (2017). BERT instead uses the self-attention mechanism to unify these two stages, as encoding a concatenated text pair with self-attention effectively includes bidirectional cross attention between two sentences.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

Transformer 中的自注意力让微调很直接：为任务换上相应的输入和输出，BERT 就能处理多种下游任务，无论输入是一段文本还是一对文本。对文本对，一个常见办法是先分别编码两段，再做双向交叉注意力，如 Parikh 等（2016）和 Seo 等（2017）。BERT 则用自注意力合并这两个阶段：对拼接的文本对使用自注意力编码，就已经允许两个句子双向互相关注。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-2-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-2-pair-2">段 2</a> · 英文原文</p>

For each task, we simply plug in the task-specific inputs and outputs into BERT and fine-tune all the parameters end-to-end. At the input, sentence A and sentence B from pre-training are analogous to (1) sentence pairs in paraphrasing, (2) hypothesis-premise pairs in entailment, (3) question-passage pairs in question answering, and (4) a degenerate text-∅ pair in text classification or sequence tagging. At the output, the token representations are fed into an output layer for token-level tasks, such as sequence tagging or question answering, and the [CLS] representation is fed into an output layer for classification, such as entailment or sentiment analysis.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

对于每个任务，我们将任务专属的输入和输出接入 BERT，端到端地微调所有参数。输入方面，预训练时的句子 A、B 可以对应：（1）释义识别的一对句子；（2）蕴含中的假设和前提；（3）问答中的问题和文段；（4）文本分类或序列标注中退化的“文本—空”配对。输出方面，序列标注和问答等词元级任务将各词元的表示送入输出层；蕴含、情感分析等分类任务将 [CLS] 的表示送入输出层。

</div>

</div>

<div class="cl-parallel-pair" id="sec-3-2-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-3-2-pair-3">段 3</a> · 英文原文</p>

Compared to pre-training, fine-tuning is relatively inexpensive. All of the results in the paper can be replicated in at most 1 hour on a single Cloud TPU, or a few hours on a GPU, starting from the exact same pre-trained model. We describe the task-specific details in the corresponding subsections of Section 4. More details can be found in Appendix A.5.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

与预训练相比，微调代价较低。若从完全相同的预训练模型开始，可用单个 Cloud TPU 在至多一小时内、或用一块 GPU 在数小时内复得论文各项结果。各任务的细节见 §4 的相应小节，更多信息见附录 A.5。

</div>

</div>

### 图文讲解 { #sec-3-2-lesson }

<div class="cl-parallel-page" markdown="block">

**换任务，换哪一个读出？** 把问题和文段拼起来，问“几点开门”时给每个文段词元起点、终点分数；判断“文段是在发布停运通知吗”时则从 [CLS] 读出类别。注意共享的是预训练起点，而不是所有下游任务部署同一套微调参数。

**把论文的复现时间读成条件句。** 论文说使用同一预训练检查点后，微调花费有限，并不是从随机初始化可用一小时重训全套。复做时连同检查点、安全分割的数据、种子和微调配置一起记录。

</div>

## 4 实验 · Experiments { #sec-4 }

<div class="cl-parallel-pair" id="sec-4-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-pair-1">段 1</a> · 英文原文</p>

In this section, we present BERT fine-tuning results on 11 NLP tasks.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本节报告 BERT 在 11 项 NLP 任务上的微调结果。

</div>

</div>

### 图文讲解 { #sec-4-lesson }

<div class="cl-parallel-page" markdown="block">

**把十一项任务按输出重分。** 有的要句子类别，有的要文段里的两个端点，有的要在四个续句中选一条。拿到表格前先记两列：预测的单位、用来评分的单位。这样不会把测试集 F1 看成所有任务公用的准确率。

</div>

## 4.1 GLUE { #sec-4-1 }

<div class="cl-parallel-pair" id="sec-4-1-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-1-pair-1">段 1</a> · 英文原文</p>

The General Language Understanding Evaluation (GLUE) benchmark (Wang et al., 2018a) is a collection of diverse natural language understanding tasks. Detailed descriptions of GLUE datasets are included in Appendix B.1.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

通用语言理解评测（GLUE；Wang 等，2018a）是一组多样的自然语言理解任务。各 GLUE 数据集的详细说明见附录 B.1。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-1-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-1-pair-2">段 2</a> · 英文原文</p>

To fine-tune on GLUE, we represent the input sequence (for single sentence or sentence pairs) as described in Section 3, and use the final hidden vector $C\in\mathbb{R}^{H}$ corresponding to the first input token ([CLS]) as the aggregate representation. The only new parameters introduced during fine-tuning are classification layer weights $W\in\mathbb{R}^{K\times H}$, where K is the number of labels. We compute a standard classification loss with C and W, i.e., $\log(\operatorname{softmax}(CW^\mathsf{T}))$.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

在 GLUE 上微调时，按 §3 的方式表示单句或句对输入，取第一个输入词元（[CLS]）最后一层的隐藏向量 $C\in\mathbb{R}^{H}$ 作为整条序列的表示。微调新增的参数只有分类层的权重 $W\in\mathbb{R}^{K\times H}$，其中 $K$ 是标签数。按标准分类方法，用 $C$ 和 $W$ 计算损失，具体是取分类的对数概率 $\log(\operatorname{softmax}(CW^\mathsf{T}))$。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-1-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-1-pair-3">段 3</a> · 英文原文</p>

We use a batch size of 32 and fine-tune for 3 epochs over the data for all GLUE tasks. For each task, we selected the best fine-tuning learning rate (among 5e-5, 4e-5, 3e-5, and 2e-5) on the Dev set. Additionally, for BERT Large we found that fine-tuning was sometimes unstable on small datasets, so we ran several random restarts and selected the best model on the Dev set. With random restarts, we use the same pre-trained checkpoint but perform different fine-tuning data shuffling and classifier layer initialization.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

所有 GLUE 任务的批大小均为 32，在各自数据上微调 3 轮。对每个任务，在开发集上从 $5\times10^{-5}$、$4\times10^{-5}$、$3\times10^{-5}$、$2\times10^{-5}$ 中选出最佳微调学习率。我们还发现 BERT Large 有时在小数据集上微调不稳定，因此多次随机重启，在开发集上挑最佳模型。各次重启使用同一个预训练检查点，但分别以不同方式打乱微调数据、初始化分类层。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-1-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-1-pair-4">段 4</a> · 英文原文</p>

Results are presented in Table 1. Both BERT Base and BERT Large outperform all systems on all tasks by a substantial margin, obtaining 4.5% and 7.0% respective average accuracy improvement over the prior state of the art. Note that BERT Base and OpenAI GPT are nearly identical in terms of model architecture apart from the attention masking. For the largest and most widely reported GLUE task, MNLI, BERT obtains a 4.6% absolute accuracy improvement. On the official GLUE leaderboard, BERT Large obtains a score of 80.5, compared to OpenAI GPT, which obtains 72.8 as of the date of writing.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

结果见表 1。BERT Base 和 BERT Large 在表中各任务上均明显超过所有对比系统，平均成绩较此前最佳结果分别提高 4.5 和 7.0 个点。除注意力遮挡外，BERT Base 和 OpenAI GPT 的架构几乎相同。GLUE 中规模最大、报道最多的任务 MNLI 上，BERT 的准确率绝对提高 4.6 个百分点。本文写作时，BERT Large 在官方 GLUE 榜单得 80.5，OpenAI GPT 则是 72.8。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-1-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-1-pair-5">段 5</a> · 英文原文</p>

We find that BERT Large significantly outperforms BERT Base across all tasks, especially those with very little training data. The effect of model size is explored more thoroughly in Section 5.2.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们发现，BERT Large 在各项任务上明显优于 BERT Base，在训练数据很少的任务上尤其如此。§5.2 更详细地讨论模型大小的影响。

</div>

</div>

### 图文讲解 { #sec-4-1-lesson }

<div class="cl-parallel-page" markdown="block">

**先对准表，再相减。** [原文表 1（PDF 第 6 页）](https://aclanthology.org/N19-1423.pdf#page=6)的 MNLI-m 是 86.7 对 82.1，高 4.6 个百分点。表里排除 WNLI 的 Average 是 82.1 对 75.1；官方 GLUE 榜单是 80.5 对 72.8。每组数字可以在内部比较，不能从两种口径各抽一项相减。

**摸一遍分类层。** 若有三种蕴含标签，$C$ 有 768 个坐标，那么 $W$ 有三行，每行与 $C$ 做点积得一个分数，沿三个标签归一化，不沿 768 个坐标归一化。给实际标签挑中的对数概率加负号即可作为需最小化的交叉熵。

**设计中的一个分界。** 学习率、随机重启选谁都看开发集，排行榜得分只读测试。若反复拿排行榜挑模型，最终的测试分就不再代表独立检验。

</div>

## 4.2 SQuAD v1.1 { #sec-4-2 }

<div class="cl-parallel-pair" id="sec-4-2-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-2-pair-1">段 1</a> · 英文原文</p>

The Stanford Question Answering Dataset (SQuAD v1.1) is a collection of 100k crowd-sourced question/answer pairs (Rajpurkar et al., 2016). Given a question and a passage from Wikipedia containing the answer, the task is to predict the answer text span in the passage.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

斯坦福问答数据集（SQuAD v1.1）由约 10 万对通过众包收集的问答组成（Rajpurkar 等，2016）。给定问题和一段包含答案的维基百科文段，任务是预测文段中作为答案的文本片段。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-2-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-2-pair-2">段 2</a> · 英文原文</p>

As shown in Figure 1, in the question answering task, we represent the input question and passage as a single packed sequence, with the question using the A embedding and the passage using the B embedding. We only introduce a start vector $S\in\mathbb{R}^{H}$ and an end vector $E\in\mathbb{R}^{H}$ during fine-tuning. The probability of word i being the start of the answer span is computed as a dot product between $T_i$ and S followed by a softmax over all of the words in the paragraph: $P_i = \frac{e^{S\cdot T_i}}{\sum_j e^{S\cdot T_j}}$. The analogous formula is used for the end of the answer span. The score of a candidate span from position i to position j is defined as $S\cdot T_i + E\cdot T_j$, and the maximum scoring span where j ≥ i is used as a prediction. The training objective is the sum of the log-likelihoods of the correct start and end positions. We fine-tune for 3 epochs with a learning rate of 5e-5 and a batch size of 32.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

如图 1 的问答案例所示，我们把问题和文段合装成一条输入序列，问题用 A 段向量，文段用 B 段向量。微调时仅引入起点向量 $S\in\mathbb{R}^{H}$ 和终点向量 $E\in\mathbb{R}^{H}$。把 $T_i$ 与 $S$ 做点积，再在文段中的所有词位置上做 softmax，得到第 $i$ 处为答案起点的概率 $P_i = \frac{e^{S\cdot T_i}}{\sum_j e^{S\cdot T_j}}$。终点使用相似的公式。候选片段从 $i$ 到 $j$ 的分数定义为 $S\cdot T_i + E\cdot T_j$，在 $j\ge i$ 的片段中选取最高分作为预测。训练目标是真实起点和终点的对数似然之和。微调 3 轮，学习率为 $5\times10^{-5}$，批大小为 32。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-2-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-2-pair-3">段 3</a> · 英文原文</p>

Table 2 shows top leaderboard entries as well as results from top published systems (Seo et al., 2017; Clark and Gardner, 2018; Peters et al., 2018a; Hu et al., 2018). The top results from the SQuAD leaderboard do not have up-to-date public system descriptions available, and are allowed to use any public data when training their systems. We therefore use modest data augmentation in our system by first fine-tuning on TriviaQA (Joshi et al., 2017) befor fine-tuning on SQuAD.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

表 2 列出了排行榜领先系统和已发表的高分系统（Seo 等，2017；Clark 与 Gardner，2018；Peters 等，2018a；Hu 等，2018）。SQuAD 榜单的领先系统没有可取得的最新公开系统说明，且可以使用任何公开数据训练。为此，我们也做了少量数据扩充：先在 TriviaQA（Joshi 等，2017）微调，再在 SQuAD 上微调。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-2-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-2-pair-4">段 4</a> · 英文原文</p>

Our best performing system outperforms the top leaderboard system by +1.5 F1 in ensembling and +1.3 F1 as a single system. In fact, our single BERT model outperforms the top ensemble system in terms of F1 score. Without TriviaQA fine-tuning data, we only lose 0.1-0.4 F1, still outperforming all existing systems by a wide margin.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

与榜单上的领先系统相比，我们最好的系统在集成设置下 F1 高 1.5 分，在单模型设置下高 1.3 分。事实上，我们的单模型按 F1 已超过榜首的集成系统。不用 TriviaQA 微调数据也只损失 0.1–0.4 个 F1 点，仍大幅超过此前的系统。

</div>

</div>

### 图文讲解 { #sec-4-2-lesson }

<div class="cl-parallel-page" markdown="block">

**手算起止位置。** 自拟文段“明天 / 上午 / 九点”。若起点分数依次为 $(3,0,2)$，终点为 $(2,3,1)$，限定终点不得早于起点。把每个允许的片段得分填进一个上三角表，最优是第 1 位至第 2 位（$3+3=6$），不是选最高的一个词元。这个人为分数只演示推理，不表达正确答案应当是什么。

**看清实验额外用了什么。** [原文表 2（PDF 第 7 页）](https://aclanthology.org/N19-1423.pdf#page=7)分单系统、集成与是否用 TriviaQA，且表里分开发、测试以及 EM、F1 两种指标。比较时先画下同列的两行；例如测试 F1 93.2 的行属于集成并先用了 TriviaQA，并非任意一个单模型在不额外微调时的表现。

</div>

## 4.3 SQuAD v2.0 { #sec-4-3 }

<div class="cl-parallel-pair" id="sec-4-3-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-3-pair-1">段 1</a> · 英文原文</p>

The SQuAD 2.0 task extends the SQuAD 1.1 problem definition by allowing for the possibility that no short answer exists in the provided paragraph, making the problem more realistic.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

SQuAD 2.0 将 SQuAD 1.1 的任务扩展到给定文段可能不存在简短答案的情况，使问题更接近现实。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-3-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-3-pair-2">段 2</a> · 英文原文</p>

We use a simple approach to extend the SQuAD v1.1 BERT model for this task. We treat questions that do not have an answer as having an answer span with start and end at the [CLS] token. The probability space for the start and end answer span positions is extended to include the position of the [CLS] token. For prediction, we compare the score of the no-answer span: $s_{\mathrm{null}}=S\cdot C+E\cdot C$ to the score of the best non-null span $\hat{s}_{i,j} = \max_{j\ge i}(S\cdot T_i + E\cdot T_j)$. We predict a non-null answer when $\hat{s}_{i,j} &gt; s_{\mathrm{null}}+\tau$, where the threshold τ is selected on the dev set to maximize F1.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们采用一个简单办法扩展用于 SQuAD v1.1 的 BERT。无答案问题的起点和终点都取 [CLS]，两种位置的概率分布相应加入 [CLS]。预测时，把无答案片段的分数 $s_{\mathrm{null}}=S\cdot C+E\cdot C$ 与最佳非空片段分数 $\hat{s}_{i,j}=\max_{j\ge i}(S\cdot T_i+E\cdot T_j)$ 比较。当 $\hat{s}_{i,j}&gt;s_{\mathrm{null}}+\tau$ 时，预测非空答案。阈值 $\tau$ 在开发集上按最大化 F1 选定。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-3-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-3-pair-3">段 3</a> · 英文原文</p>

We did not use TriviaQA data for this model. We fine-tuned for 2 epochs with a learning rate of 5e-5 and a batch size of 48.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

这个模型没有使用 TriviaQA 数据。我们以 $5\times10^{-5}$ 的学习率、48 的批大小微调 2 轮。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-3-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-3-pair-4">段 4</a> · 英文原文</p>

The results compared to prior leaderboard entries and top published work (Sun et al., 2018; Wang et al., 2018b) are shown in Table 3, excluding systems that use BERT as one of their components. We observe a +5.1 F1 improvement over the previous best system.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

表 3 展示了与此前的排行榜结果及已发表的领先系统（Sun 等，2018；Wang 等，2018b）的比较，排除将 BERT 用作组件的系统。我们的 F1 比此前最优系统高 5.1 分。

</div>

</div>

### 图文讲解 { #sec-4-3-lesson }

<div class="cl-parallel-page" markdown="block">

**同一套分数如何拒答？** 假设最好片段得 6，无答案得 5.5。阈值 0.4 时因为 $6>5.9$，输出片段；阈值 0.6 时不再满足 $6>6.1$，输出无答案；等号也不是满足严格大于。比较 [表 3（PDF 第 7 页）](https://aclanthology.org/N19-1423.pdf#page=7)前先问各系统是否用同一开发集规则、同一可回答标签定义。

</div>

## 4.4 SWAG { #sec-4-4 }

<div class="cl-parallel-pair" id="sec-4-4-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-4-pair-1">段 1</a> · 英文原文</p>

The Situations With Adversarial Generations (SWAG) dataset contains 113k sentence-pair completion examples that evaluate grounded common-sense inference (Zellers et al., 2018). Given a sentence, the task is to choose the most plausible continuation among four choices.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

SWAG（Situations With Adversarial Generations；Zellers 等，2018）包含 11.3 万个补全句对的样例，用来评价立足于情境的常识推理。给定一个句子，任务是在四个候选中挑选最合理的续句。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-4-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-4-pair-2">段 2</a> · 英文原文</p>

When fine-tuning on the SWAG dataset, we construct four input sequences, each containing the concatenation of the given sentence (sentence A) and a possible continuation (sentence B). The only task-specific parameters introduced is a vector whose dot product with the [CLS] token representation C denotes a score for each choice which is normalized with a softmax layer.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

在 SWAG 上微调时，我们构造四条输入序列，各自把给定句（句子 A）与一条候选续句（句子 B）拼接。只引入一个任务专属向量，与各选项的 [CLS] 表示 $C$ 做点积得到分数，再以 softmax 归一化。

</div>

</div>

<div class="cl-parallel-pair" id="sec-4-4-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-4-4-pair-3">段 3</a> · 英文原文</p>

We fine-tune the model for 3 epochs with a learning rate of 2e-5 and a batch size of 16. Results are presented in Table 4. BERT Large outperforms the authors’ baseline ESIM+ELMo system by +27.1% and OpenAI GPT by 8.3%.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

微调 3 轮，学习率为 $2\times10^{-5}$，批大小为 16。结果见表 4。BERT Large 比该任务作者的 ESIM+ELMo 基线高 27.1 个百分点，比 OpenAI GPT 高 8.3 个百分点。

</div>

</div>

### 图文讲解 { #sec-4-4-lesson }

<div class="cl-parallel-page" markdown="block">

**每个候选有自己的上下文。** 给同一句“雨越下越大”，分别拼“他打开雨伞”“他关掉闹钟”“他借了本书”“他打开空书包”。四条输入都要独立取得 [CLS]，同一个向量去打分，再对四个候选做 softmax。这个 4 选 1 分数不是生成下一句的词表概率。[表 4 在 PDF 第 7 页](https://aclanthology.org/N19-1423.pdf#page=7)。

</div>

## 5 消融实验 · Ablation Studies { #sec-5 }

<div class="cl-parallel-pair" id="sec-5-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-pair-1">段 1</a> · 英文原文</p>

In this section, we perform ablation experiments over a number of facets of BERT in order to better understand their relative importance. Additional ablation studies can be found in Appendix C.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本节对 BERT 的若干方面进行消融实验，以便更好理解其相对重要性。更多消融见附录 C。

</div>

</div>

### 图文讲解 { #sec-5-lesson }

<div class="cl-parallel-page" markdown="block">

**消融不是随便删掉一个模块。** 先列出每个方案的预训练语料、可见方向、预训练目标、微调规则、规模五列。若同两行有两列变动，可以说这套方案总体有差，不能断言差距由其中一个格子全造成。

</div>

## 5.1 预训练任务的作用 { #sec-5-1 }

<div class="cl-parallel-pair" id="sec-5-1-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-1-pair-1">段 1</a> · 英文原文</p>

We demonstrate the importance of the deep bidirectionality of BERT by evaluating two pre-training objectives using exactly the same pre-training data, fine-tuning scheme, and hyperparameters as BERT Base:

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们评估两种预训练目标，以说明 BERT 深度双向性的重要性。预训练数据、微调方案及超参数均与 BERT Base 完全相同：

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-1-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-1-pair-2">段 2</a> · 英文原文</p>

No NSP: A bidirectional model which is trained using the “masked LM” (MLM) but without the “next sentence prediction” (NSP) task.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

No NSP：用掩码语言模型（MLM）训练的双向模型，不使用下一句预测（NSP）任务。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-1-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-1-pair-3">段 3</a> · 英文原文</p>

LTR &amp; No NSP: A left-context-only model which is trained using a standard Left-to-Right (LTR) LM, rather than an MLM. The left-only constraint was also applied at fine-tuning, because removing it introduced a pre-train/fine-tune mismatch that degraded downstream performance. Additionally, this model was pre-trained without the NSP task. This is directly comparable to OpenAI GPT, but using our larger training dataset, our input representation, and our fine-tuning scheme.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

LTR &amp; No NSP：只读左侧语境的模型，使用标准的从左到右（LTR）语言模型，而非 MLM。微调时也只允许读取左文，因为取消限制会造成预训练与微调不匹配、损害下游表现。此外，预训练不使用 NSP。它可与 OpenAI GPT 直接对比，但使用本文较大的训练集、本文的输入表示与微调方案。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-1-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-1-pair-4">段 4</a> · 英文原文</p>

We first examine the impact brought by the NSP task. In Table 5, we show that removing NSP hurts performance significantly on QNLI, MNLI, and SQuAD 1.1. Next, we evaluate the impact of training bidirectional representations by comparing “No NSP” to “LTR &amp; No NSP”. The LTR model performs worse than the MLM model on all tasks, with large drops on MRPC and SQuAD.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们先看 NSP 的影响。表 5 显示，移除 NSP 明显损害 QNLI、MNLI 和 SQuAD 1.1 的表现。再比较 No NSP 和 LTR &amp; No NSP，考察训练双向表示的影响。LTR 在所有任务上均不如 MLM，MRPC 和 SQuAD 的降幅较大。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-1-pair-5" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-1-pair-5">段 5</a> · 英文原文</p>

For SQuAD it is intuitively clear that a LTR model will perform poorly at token predictions, since the token-level hidden states have no right-side context. In order to make a good faith attempt at strengthening the LTR system, we added a randomly initialized BiLSTM on top. This does significantly improve results on SQuAD, but the results are still far worse than those of the pre-trained bidirectional models. The BiLSTM hurts performance on the GLUE tasks.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

对 SQuAD 来说，LTR 在词元预测上表现差并不难理解：词元级隐藏状态无法利用右文。为尽力加强 LTR，我们在其上加入随机初始化的双向 LSTM。这确实显著改善 SQuAD 的结果，却仍远不及双向预训练模型。加双向 LSTM 则降低了 GLUE 任务的表现。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-1-pair-6" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-1-pair-6">段 6</a> · 英文原文</p>

We recognize that it would also be possible to train separate LTR and RTL models and represent each token as the concatenation of the two models, as ELMo does. However: (a) this is twice as expensive as a single bidirectional model; (b) this is non-intuitive for tasks like QA, since the RTL model would not be able to condition the answer on the question; (c) this it is strictly less powerful than a deep bidirectional model, since it can use both left and right context at every layer.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

我们承认也可以像 ELMo 那样分别训练 LTR 与 RTL 模型，以两者表示的拼接表示一个词元。但是：（a）其代价是一个双向模型的两倍；（b）对问答等任务不太自然，因为 RTL 模型不能以问题为条件处理答案；（c）其能力严格弱于深度双向模型，后者在每一层都可以同时使用左右语境。

</div>

</div>

### 图文讲解 { #sec-5-1-lesson }

<div class="cl-parallel-page" markdown="block">

<figure markdown="span">
![原文表 5 的 F1 降幅对照：仅去掉 NSP 降 0.6 分；固定无 NSP 改为左到右方案再降 10.1 分。](../assets/paper-chinese/bert-ablation.svg)
<figcaption>课程自绘，用于理解论文；不是原论文图。</figcaption>
</figure>

**查 [原文表 5（PDF 第 8 页）](https://aclanthology.org/N19-1423.pdf#page=8)。** Base 与 No NSP 的 SQuAD 开发集 F1 分别是 88.5、87.9，删掉 NSP 是 −0.6。No NSP 与 LTR & No NSP 分别是 87.9、77.8，差 10.1。第二组都无 NSP；但预训练目标与左右可见都随之变动，不能把 10.1 全归给把一个输入换成 `[MASK]`。

**读图。** 两条长度按 F1 降幅（点）编码，不是两组模型的绝对分数。左侧起止值和右侧下一步共同说明：第一条变动是去掉 NSP；第二条还牵涉预训练目标和左右可见范围，不能把条长直接解释为某个单独组件的因果效应。

**试验设计。** 如果你想知道“右文信息”而非不同预训练目标的贡献，可以固定预训练检查点、文本、任务头、训练预算及随机种子，再构造有无右文可用的两种评测设置。另设开发集挑选方法；在测试集分别报告能靠左文答对、必须看右文以及无明确答案的样例。这个课堂方案和论文的训练对照不同，不冒称复现。

</div>

## 5.2 模型规模的作用 { #sec-5-2 }

<div class="cl-parallel-pair" id="sec-5-2-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-2-pair-1">段 1</a> · 英文原文</p>

In this section, we explore the effect of model size on fine-tuning task accuracy. We trained a number of BERT models with a differing number of layers, hidden units, and attention heads, while otherwise using the same hyperparameters and training procedure as described previously.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本节考察模型规模对微调任务准确率的影响。我们训练了层数、隐藏单元数和注意力头数都不同的 BERT，除此之外，超参数与训练步骤沿用前文。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-2-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-2-pair-2">段 2</a> · 英文原文</p>

Results on selected GLUE tasks are shown in Table 6. In this table, we report the average Dev Set accuracy from 5 random restarts of fine-tuning. We can see that larger models lead to a strict accuracy improvement across all four datasets, even for MRPC which only has 3,600 labeled training examples, and is substantially different from the pre-training tasks. It is also perhaps surprising that we are able to achieve such significant improvements on top of models which are already quite large relative to the existing literature. For example, the largest Transformer explored in Vaswani et al. (2017) is (L=6, H=1024, A=16) with 100M parameters for the encoder, and the largest Transformer we have found in the literature is (L=64, H=512, A=2) with 235M parameters (Al-Rfou et al., 2018). By contrast, BERT Base contains 110M parameters and BERT Large contains 340M parameters.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

表 6 展示所选 GLUE 任务的结果，报告微调随机重启五次的开发集平均准确率。可见较大的模型在原文所称的四个数据集上都提高了准确率，即使 MRPC 只有 3,600 个带标签的训练样本，与预训练任务也相差较大，仍有改善。相对于已有文献，我们使用的模型原本已经很大，却仍能得到明显改善，这或许有些出乎意料。例如，Vaswani 等（2017）考察的最大 Transformer 采用 $L=6$、$H=1024$、$A=16$，其编码器约 1 亿参数；我们在文献中找到的最大 Transformer 采用 $L=64$、$H=512$、$A=2$，共约 2.35 亿参数（Al-Rfou 等，2018）。相比之下，BERT Base 和 BERT Large 分别为 1.10 亿与 3.40 亿。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-2-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-2-pair-3">段 3</a> · 英文原文</p>

It has long been known that increasing the model size will lead to continual improvements on large-scale tasks such as machine translation and language modeling, which is demonstrated by the LM perplexity of held-out training data shown in Table 6. However, we believe that this is the first work to demonstrate convincingly that scaling to extreme model sizes also leads to large improvements on very small scale tasks, provided that the model has been sufficiently pre-trained. Peters et al. (2018b) presented mixed results on the downstream task impact of increasing the pre-trained bi-LM size from two to four layers and Melamud et al. (2016) mentioned in passing that increasing hidden dimension size from 200 to 600 helped, but increasing further to 1,000 did not bring further improvements. Both of these prior works used a feature-based approach — we hypothesize that when the model is fine-tuned directly on the downstream tasks and uses only a very small number of randomly initialized additional parameters, the task-specific models can benefit from the larger, more expressive pre-trained representations even when downstream task data is very small.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

过去已经知道，在机器翻译、语言建模这类大规模任务上，模型增大能继续改善表现；表 6 的留出数据语言模型困惑度也说明了这一点。不过，我们认为本文首次有说服力地证明：只要预训练充分，大幅扩大模型规模也能明显改善规模很小的任务。Peters 等（2018b）将预训练双向语言模型由两层加到四层，下游结果并不一致。Melamud 等（2016）也提到隐藏层维数从 200 增到 600 有帮助，再增到 1,000 则没有进一步改善。两项早期工作都基于特征。我们推测，如果直接针对下游任务微调，而且增加的随机初始化参数极少，即便下游任务数据量很小，任务模型也会从更大、表达能力更强的预训练表示中受益。

</div>

</div>

### 图文讲解 { #sec-5-2-lesson }

<div class="cl-parallel-page" markdown="block">

**译读对照。** 右栏保留原文的“四个数据集”；[正式表 6（PDF 第 9 页）](https://aclanthology.org/N19-1423.pdf#page=9)实际明确列出 MNLI-m、MRPC、SST-2 三个分类任务，另有掩码语言模型困惑度一列。困惑度与准确率方向不同，不合在同一类指标里。比较 6 层、隐藏 768 的两个设置时，把 3 头和 12 头的三项成绩各相减，也比较困惑度的下降。

**结论上限。** 五次随机重启取均值，比只挑最好一次更稳健。表中没有区间，且一些规模设置同时改变层数和维数，不能只凭这张表说哪一项贡献最大，也不能保证每次运行都提高。

</div>

## 5.3 把 BERT 当作特征提取器 { #sec-5-3 }

<div class="cl-parallel-pair" id="sec-5-3-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-3-pair-1">段 1</a> · 英文原文</p>

All of the BERT results presented so far have used the fine-tuning approach, where a simple classification layer is added to the pre-trained model, and all parameters are jointly fine-tuned on a down-stream task. However, the feature-based approach, where fixed features are extracted from the pre-trained model, has certain advantages. First, not all tasks can be easily represented by a Transformer encoder architecture, and therefore require a task-specific model architecture to be added. Second, there are major computational benefits to pre-compute an expensive representation of the training data once and then run many experiments with cheaper models on top of this representation.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

此前呈现的所有 BERT 结果都基于微调：在预训练模型上加一个简单分类层，然后在下游任务上联合微调所有参数。不过，从预训练模型提取固定特征也有优势。首先，不是所有任务都能轻易用 Transformer 编码器建模，有时需要增设任务专属架构。其次，可以只计算一次开销大的训练数据表示，再在表示之上使用成本较低的模型反复实验，从而节省大量计算。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-3-pair-2" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-3-pair-2">段 2</a> · 英文原文</p>

In this section, we compare the two approaches by applying BERT to the CoNLL-2003 Named Entity Recognition (NER) task (Tjong Kim Sang and De Meulder, 2003). In the input to BERT, we use a case-preserving WordPiece model, and we include the maximal document context provided by the data. Following standard practice, we formulate this as a tagging task but do not use a CRF layer in the output. We use the representation of the first sub-token as the input to the token-level classifier over the NER label set.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

本节将 BERT 用于 CoNLL-2003 命名实体识别（Tjong Kim Sang 与 De Meulder，2003），对照两种办法。BERT 输入采用保留大小写的 WordPiece，并纳入数据所能提供的尽可能多的文档语境。按照常见做法，把它视为标注任务，但不在输出使用 CRF 层。用第一个子词元的表示作为预测 NER 标签的词元级分类器的输入。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-3-pair-3" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-3-pair-3">段 3</a> · 英文原文</p>

To ablate the fine-tuning approach, we apply the feature-based approach by extracting the activations from one or more layers without fine-tuning any parameters of BERT. These contextual embeddings are used as input to a randomly initialized two-layer 768-dimensional BiLSTM before the classification layer.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

作为对微调的消融，我们采用基于特征的方法：不微调 BERT 的任何参数，从一层或多层抽取激活值。分类层前，将这些语境向量送入一个随机初始化的两层双向 LSTM，维数为 768。

</div>

</div>

<div class="cl-parallel-pair" id="sec-5-3-pair-4" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-5-3-pair-4">段 4</a> · 英文原文</p>

Results are presented in Table 7. BERT Large performs competitively with state-of-the-art methods. The best performing method concatenates the token representations from the top four hidden layers of the pre-trained Transformer, which is only 0.3 F1 behind fine-tuning the entire model. This demonstrates that BERT is effective for both fine-tuning and feature-based approaches.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

结果见表 7。BERT Large 的表现可与当时最佳方法竞争。基于特征的最佳办法是把预训练 Transformer 顶部四个隐藏层的词元表示拼起来，F1 仅比微调整个模型低 0.3 分。这表明 BERT 既适用于微调，也适用于基于特征的方法。

</div>

</div>

### 图文讲解 { #sec-5-3-lesson }

<div class="cl-parallel-page" markdown="block">

**小心比较的模型规模。** [表 7（PDF 第 9 页）](https://aclanthology.org/N19-1423.pdf#page=9)里用固定特征的最佳开发集 F1 是 Base 的 96.1；端到端微调的 Base 是 96.4，差 0.3。把 96.6 的 Large 混进来，会把规模变量也变了。表中固定特征各行没有测试分，不可把这些开发集比分写成测试集结果。

**何时愿意损失一点分数？** 可以把 BERT 输出缓存后让许多小模型共享，优点是反复试验的开销低；但输入分词、语境范围或目标任务一换，都可能要重建表示。写下一个预算有限且任务需要专门结构的场景，说明你为什么愿意先尝试固定特征。

</div>

## 6 结论 · Conclusion { #sec-6 }

<div class="cl-parallel-pair" id="sec-6-pair-1" markdown="block">

<div class="cl-parallel-pane" lang="en" markdown="block">

<p class="cl-parallel-label" lang="zh-CN"><a href="#sec-6-pair-1">段 1</a> · 英文原文</p>

Recent empirical improvements due to transfer learning with language models have demonstrated that rich, unsupervised pre-training is an integral part of many language understanding systems. In particular, these results enable even low-resource tasks to benefit from deep unidirectional architectures. Our major contribution is further generalizing these findings to deep bidirectional architectures, allowing the same pre-trained model to successfully tackle a broad set of NLP tasks.

</div>

<div class="cl-parallel-pane" lang="zh-CN" markdown="block">

<p class="cl-parallel-label">中文译文</p>

近年来利用语言模型作迁移学习的实证改进表明，对许多语言理解系统来说，充分的无监督预训练是重要环节。尤其是，这些结果说明即使在资源少的任务上，也可从深度单向架构中受益。我们的主要贡献，是把这类发现进一步推广到深度双向架构，使同一个预训练模型能成功处理范围广泛的 NLP 任务。

</div>

</div>

### 图文讲解 { #sec-6-lesson }

<div class="cl-parallel-page" markdown="block">

**把结论改写成可复查的一行。** 样本句式：“在论文给出的预训练与微调条件下，BERT 改善所测试的多项理解任务；表 5 支持双向预训练方案的贡献，但没有只操控单个掩码符号，也不测试自由生成。”再去找一项会挑战这个结论的证据，先写具体任务和对照，不要只写“换一个更强模型”。

</div>

[返回中英对读目录](index.md)
