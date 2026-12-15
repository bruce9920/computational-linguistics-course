# 论文导读 · 把一篇论文读到能复算

这里不是阅读量清单。每次挑一篇，用 **10–15 分钟**弄清一件事：作者改变了什么？拿什么当对照？哪个数字能支持结论？读完留下一行算式、一张标注表，或一句带范围的判断。

**第一次读？** 从[中文分词评测](papers/chinese-data.md#emerson)开始。先在纸上切“请到教学楼签到”，再去核对原文表 3：整体分词分数很高，未登录词也一定切得好吗？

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
3. **原文证据**：写出章节、图或表号，抄两项可比较的数（理论论文可记录两种假设或推导）。
4. **结论边界**：这个证据不能说明什么？什么额外对照可能让我改判？

导读中的**课堂练习均为自拟样例**，与原论文的数据和报告结果分开标注。每篇均直接链接原文；链接后标明章节、表号，PDF 阅读器忽略页码片段时可按这些位置查找。修完一张卡后，去[第 22 讲](22-paper-reading.md)练完整的读表流程，再用[第 23 讲](23-replication.md)区分重算、复现与推广。
