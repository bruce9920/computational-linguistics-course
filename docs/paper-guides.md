# 论文导读与原文资料

[返回经典论文精读](paper-library.md) · [按研究主题查看 20 篇经典论文](paper-classics/index.md) · [BERT 中英对读](paper-parallel/bert.md) · [FActScore 中英对读](paper-parallel/factscore.md)

如果上过语言学导论，但还没系统学过统计、编程或神经网络，可以从这里读。**一次选一篇，约 20–30 分钟**，不是 20 分钟读完整篇英文论文。四组可以按兴趣选，不必顺次读完 11 篇。

## 三种读法：入门、精读、中文图解 { #reading-formats }

- **第一次接触方法，**先用这页下方的逐步导读，做完一个中文例子再看英文资料。
- **想读论文而不只是看例题，**去[原文精读](paper-analysis/index.md)：跟着作者的研究问题、数据、方法和图表走，分清哪种结论有证据、哪种没有。
- **想先用中文搭起框架，**去[中文图解](paper-chinese/index.md)：看原创图和中英术语，再对照[英文 PDF](#paths)。图解是教学解读，不是全文译稿。另有 [BERT 主文译稿](paper-chinese/bert-translation.md)与 [FActScore 核心节译](paper-chinese/factscore-translation.md)，各自注明许可和翻译范围。

## 第一篇怎么读 { #first-reading }

**只有纸笔，从[中文分词评测](papers/chinese-data.md#emerson)开始。** 先自己切“请到教学楼签到”，再比较另一种切法。会算“3 除以 5”就能继续，不需要先会 F1 或 Python。如果更熟悉句法，先给[树库里的话题和主语](papers/chinese-data.md#chinese-treebank)画条线；如果想研究模型回答，先做[公告里三条断言的证据标注](papers/evaluation.md#factscore)。

1. **先做汉语小例（约 10 分钟）。** 先问“在数词、词对、句子，还是断言？”再按步骤写中间结果。看不懂符号，回到符号前那句解释，把字母换成当前例子的数字。暂时跳过折叠的“进一层”。
2. **按页码看原文（约 5–10 分钟）。** 不逐句翻译。先找指定表号或图号；表格只看标题、两列和它们的单位，再对照导读指出的观察点。原文成绩和自拟小例不要抄在同一格。
3. **合上答案换一例（约 5–10 分钟）。** 遮住核对说明，自己做迁移题。错了就定位是哪一个分母、标签或可读位置选错，不只记住一个正确数。

**补一段再读也行。** 不熟概率和对数，可先看[第 5 讲的条件概率](05-probability.md)与[第 6 讲的对数预备](06-information-theory.md)；不认识向量，可先看[第 15 讲的向量例子](15-word-embeddings.md)再读 Word2Vec；还没区分“注意力位置”和“输出词表”，从[热图里的遮挡练习](attention-visual-lab.md#map)开始。

## 四条读法 { #paths }

点论文题目读中文导读，或点同一行的 **原文 PDF** 直接打开英文全文。想定位公式、图表或实验结果，可用导读内标了页码的原文链接。

### 概率、词频与语言模型

- [Shannon（1948）：熵衡量哪一种不确定性？](papers/statistics.md#shannon) · [Shannon 原文 PDF](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)
- [Church 与 Hanks（1990）：常一起出现，还是比碰巧遇到更常见？](papers/statistics.md#church-hanks) · [Church 与 Hanks 原文 PDF](https://aclanthology.org/J90-1003.pdf)
- [Brown 等（1992）：没见过的词组，可以借用同类词的统计吗？](papers/statistics.md#brown) · [Brown 等 原文 PDF](https://aclanthology.org/J92-4003.pdf)

### 中文切分与句法标注

- [Xue 等（2005）：一个名词短语是主语，还是话题？](papers/chinese-data.md#chinese-treebank) · [Xue 等 原文 PDF](https://faculty.washington.edu/fxia/mpapers/2005/CTB_NLE2005.pdf)
- [Emerson（2005）：总分相近，为什么难在不同地方？](papers/chinese-data.md#emerson) · [Emerson 原文 PDF](https://aclanthology.org/I05-3017.pdf)

### 从词向量到注意力与预训练

- [Bengio 等（2003）：未见过的前缀，怎样靠已见前缀学习？](papers/neural.md#bengio) · [Bengio 等 原文 PDF](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf)
- [Mikolov 等（2013）：同一句话怎样变成两种训练题？](papers/neural.md#mikolov) · [Mikolov 等 原文 PDF](https://arxiv.org/pdf/1301.3781)
- [Vaswani 等（2017）：一个位置读哪些向量，训练时能否偷看？](papers/neural.md#vaswani) · [Vaswani 等 原文 PDF](https://arxiv.org/pdf/1706.03762)
- [Devlin 等（2019）：看得到右文，为什么仍要隐藏目标词？](papers/neural.md#bert) · [BERT 原文 PDF](https://aclanthology.org/N19-1423.pdf)

### 评价翻译与生成

- [Papineni 等（2002）：重复同一个词能刷高 BLEU 吗？](papers/evaluation.md#bleu) · [BLEU 原文 PDF](https://aclanthology.org/P02-1040.pdf)
- [Min 等（2023）：一句话半对半错，该用什么单位计分？](papers/evaluation.md#factscore) · [FActScore 原文 PDF](https://aclanthology.org/2023.emnlp-main.741.pdf)

## 给自己的读后记录 { #record }

用下面四行写一张卡；不必读完全文，先把其中一个证据看扎实。

1. **研究问题**：在什么材料上，作者想回答什么？
2. **比较方法**：基线是什么？改动了什么？评价单位是什么？
3. **原文证据**：写出章节、图或表号，记两项可比较的证据（数值、规则、图中箭头或推导）。
4. **结论边界**：这个证据不能说明什么？什么额外对照可能让我改判？

导读中的**课堂练习均为自拟样例**，与原论文的数据和报告结果分开标注。每篇均直接链接原文；链接后标明章节、表号，PDF 阅读器忽略页码片段时可按这些位置查找。修完一张卡后，去[第 22 讲](22-paper-reading.md)练完整的读表流程，再用[第 23 讲](23-replication.md)区分重算、复现与推广。
