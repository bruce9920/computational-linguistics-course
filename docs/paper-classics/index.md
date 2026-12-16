---
description: 按研究主题浏览 20 篇计算语言学经典论文：从 Shannon、Harris 到 Transformer、GPT-3，辨认中英对读和中文导读，查阅原文与课程算例。
hide:
  - navigation
---

# 20 篇经典论文

按研究问题索引，一篇一页。**主文对读**逐段呈现论文正文和中文译文；**章节对读**标明完整收录的章节，另可含少量节选；**原文导读**直接链接作者或出版机构版本，并提供独立中文讲解。讲义笔记和读图提示与译文分开，跟在相应原文段落之后。附录和参考文献的收录范围见各页说明。

<span id="source-guides"></span>

**找 13 篇原文导读。** 下方按主题列出，带「原文导读」的条目是中文讲解加英文原文入口，不是全文译稿。另有 7 篇对读也收入主题索引；FActScore 只在[对读目录](../paper-library.md#bilingual-readings)单列。

**原文导读怎么读？** 先看论文想解决的问题，再跟着一个小例子走完关键步骤，最后带着问题回到原文查图表、公式或实验。课内算例与示意图是教学材料，并非论文里的实验结果。各篇提供作者、年份、DOI 或出版记录，原文、原图表请从链接查看。

讲解方式参考费米子父的[《从零到一彻底搞懂 Transformer》](https://zhuanlan.zhihu.com/p/2056397280274600235)和 Jay Alammar 的[图解 Transformer](https://jalammar.github.io/illustrated-transformer/)；论文事实、数据与证据以各篇所链接的原始版本为准。

[返回经典论文精读](../paper-library.md) · [FActScore 主文对读](../paper-parallel/factscore.md)


## 一、语言的可计算性

- **[1. Shannon：通信的数学理论](reading/shannon.md)**（1948 · 原文导读）：从符号概率计算信息熵。

- **[2. Harris：分布结构](reading/harris.md)**（1954 · 原文导读）：从出现环境考察语言单位。

- **[3. Chomsky：描述语言的三种模型](reading/chomsky.md)**（1956 · 原文导读）：区分有限状态、短语结构与转换。

## 二、语料、统计模型与评价

- **[4. Church：概率词性标注与名词短语分析](reading/church.md)**（1988 · 主文对读）：用上下文比较候选标签。

- **[5. Penn Treebank：大规模英语标注语料库](reading/penn-treebank.md)**（1993 · 主文对读）：从词性与句法标注理解树库。

- **[6. Brown 等：统计机器翻译的数学原理](reading/ibm-mt.md)**（1993 · 章节对读：Model 1 全节）：从软对齐理解参数估计。

- **[7. Berger 等：自然语言处理中的最大熵](reading/maxent.md)**（1996 · 章节对读：第 3 节至 §3.5）：由特征与归一化得到条件概率。

- **[8. Lafferty 等：条件随机场](reading/crf.md)**（2001 · 原文导读）：区分按位置和按序列归一化。

- **[9. Papineni 等：机器翻译的 BLEU 评价](reading/bleu.md)**（2002 · 主文对读）：区分裁剪精确率与长度惩罚。

## 三、词汇语义与分布式表示

- **[10. Miller：WordNet 英语词汇数据库](reading/wordnet.md)**（1995 · 原文导读）：区分词形、义项和同义词集。

- **[11. Blei 等：潜在狄利克雷分配](reading/lda.md)**（2003 · 原文导读）：辨认文档主题分布与主题词分布。

- **[12. Mikolov 等：高效学习词的向量表示](reading/word2vec.md)**（2013 · 原文导读）：对比 CBOW 与 Skip-gram 的预测方向。

- **[13. Pennington 等：GloVe 全局词向量](reading/glove.md)**（2014 · 主文对读）：从共现概率比理解表示。

## 四、神经网络、预训练与大语言模型

- **[14. Hochreiter 与 Schmidhuber：长短期记忆](reading/lstm.md)**（1997 · 原文导读）：理解早期记忆单元与梯度传递。

- **[15. Sutskever 等：序列到序列学习](reading/seq2seq.md)**（2014 · 原文导读）：区分定长编码与逐词生成。

- **[16. Bahdanau 等：联合学习对齐与翻译](reading/bahdanau.md)**（2015 · 原文导读）：手算软对齐与上下文向量。

- **[17. Vaswani 等：Attention Is All You Need](reading/transformer.md)**（2017 · 原文导读）：分清缩放点积、多头和位置编码。

- **[18. Devlin 等：BERT](../paper-parallel/bert.md)**（2019 · 主文对读）：从掩码语言模型走到双向表示。

- **[19. Brown 等：语言模型是少样本学习器](reading/gpt3.md)**（2020 · 原文导读）：区分提示内学习与参数微调。

- **[20. Ouyang 等：用人类反馈训练指令模型](reading/instructgpt.md)**（2022 · 原文导读）：区分示范、排序、奖励模型与策略更新。
