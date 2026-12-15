# 论文导读三 · 从词向量到注意力与预训练

四篇论文用的是不同的训练题。写下各自的“输入 → 要猜的目标”，不要把它们都归成“学习词义”。

## 6｜Bengio 等（2003）：把共享从词类推广到连续向量 { #bengio }

**读原文：** Yoshua Bengio、Réjean Ducharme、Pascal Vincent、Christian Jauvin, *A Neural Probabilistic Language Model*，[§2](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf#page=5)、[图 1](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf#page=6)，[表 1](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf#page=13)与[表 2](https://www.jmlr.org/papers/volume3/bengio03a/bengio03a.pdf#page=14)。

**问题与原理。** 如果按词串逐项计数，换一个近义词就像换了一组参数。作者把每个词映射到一个向量，把固定长度前缀中的词向量按顺序拼接，送进共享的前馈网络，再给下一个词分概率。词向量表和预测网络一同训练。相似前缀给网络相近的输入，提供了把一处训练证据用于未见组合的机会；固定窗口仍会漏掉更早的词。

**原文证据与边界。** 表 1 的 Brown corpus 实验中，三元插值基线（表中 Del. Int. 行）的测试困惑度是 336，非混合的 MLP1 为 268，和基线混合的 MLP2 为 257。看清 mix 一列，不能把 257 写成单独神经网络的成绩。表 2 的 AP News 是另一组语料与实验；不要和 Brown 等 1992 论文的数值横向比较。

**课堂练习 · 模拟一个共享的读出。** 把“开放、闭馆”作为仅有的两个候选，分数为 $(2x,0)$。手设相似前缀的某个特征分别为 $x=0.5$ 和 0.4。用 softmax 算两次“开放”的概率。它们必须完全相同吗？

??? note "共享参数不是共享答案"
    两个概率分别为 $e^1/(e^1+1)\approx0.7311$ 和 $e^{0.8}/(e^{0.8}+1)\approx0.6900$。同一权重能处理没见过的特征组合，不要求产生相同预测。这个单特征读出只是类比，不复现论文的隐藏层、词表或训练。

**继续做：** [第 16 讲：固定前缀与循环状态](../16-neural-language-models.md) · [逐步算前向与梯度](../neural-training-bridge.md#forward)。

## 7｜Mikolov 等（2013）：同一个窗口，目标可以反过来 { #mikolov }

**读原文：** Tomas Mikolov、Kai Chen、Greg Corrado、Jeffrey Dean, *Efficient Estimation of Word Representations in Vector Space*，[§3](https://arxiv.org/pdf/1301.3781#page=4)、[图 1](https://arxiv.org/pdf/1301.3781#page=5)，[表 3](https://arxiv.org/pdf/1301.3781#page=7)。

**问题与原理。** 能不能先用较便宜的预测题学词向量？CBOW 把上下文向量合并，用来预测中心词，合并不保留上下文词的顺序。Skip-gram 反过来，用中心词预测它附近的词。原文所用高效输出方法与后续著名的负采样变体不是同一件事；课程的小实验用全词表 softmax，便于检查每步梯度。

**原文证据与边界。** 表 3 的同数据、640 维比较中，Skip-gram 的语义类比准确率 55%，CBOW 为 24%；句法类比那一列则是 Skip-gram 59%、CBOW 64%。不能只抄优势的一列再宣布某架构处处更好。类比题也只是向量的一种检验，不直接证明模型理解所有语境中的词义。

**课堂练习 · 列训练样本。** 把“周六 / 图书馆 / 开放”中间的“图书馆”设为中心，左右各取一个词。不动词表，分别写出 CBOW 和 Skip-gram 的输入和正确标签。若交换两侧词，在这个只合并不编码位置的 CBOW 里，输入向量会变吗？

??? note "一份输入，和两份监督"
    CBOW 用“周六”和“开放”的向量合并，目标为“图书馆”；Skip-gram 用“图书馆”依次预测“周六”和“开放”，对应两个目标对。CBOW 的求和或均值不受左右交换影响，不表示整个自然语言句子的顺序不重要。

**继续做：** [第 15 讲](../15-word-embeddings.md#day15-editor) · [从零训练一个 Skip-gram](../skipgram-training.md)。

## 8｜Vaswani 等（2017）：先限定谁能看，再做加权 { #vaswani }

**读原文：** Ashish Vaswani 等，*Attention Is All You Need*，[§3.1 编码器与解码器](https://arxiv.org/pdf/1706.03762#page=3)，[§3.2.1、式 (1)](https://arxiv.org/pdf/1706.03762#page=4)，[§3.2.3 的遮挡方式](https://arxiv.org/pdf/1706.03762#page=5)，[表 2](https://arxiv.org/pdf/1706.03762#page=8)。

**问题与原理。** 不把序列处理建立在循环或卷积上，位置之间还能交换信息吗？一次读取先用查询和各键点积，按键的维数缩放成分数，softmax 后用所得权重加权求和值向量。自注意力的查询、键、值来自同一序列；原始模型还用编码器–解码器注意力读取源句。解码器自注意力中，未来位置要在 softmax 之前排除。

**原文证据与边界。** 表 2 报告英德 newstest2014：基础 Transformer 是 27.3 BLEU，大模型是 28.4。这里是完整翻译系统的结果，并不能从两个整系统的分数单独估计某一层或某个头的贡献。训练时可用掩码并行算已知输入各位置，逐词生成时下一轮输入仍依赖上一轮输出。

**课堂练习 · 屏蔽不是填零。** 某个查询对三个位置的缩放分数都为 0，值向量先简化成标量 $(1,3,7)$。无遮挡时的读出是多少？若第三列是未来位置，遮住它后分母与读出分别是多少？

??? note "两个尺度"
    无遮挡时对三个值平均，读出 $11/3$，指数和为 3。遮住第三项后权重为 $(1/2,1/2,0)$，指数和为 2，读出为 2。这里只在位置间分配权重，不是对词表预测概率。

**继续做：** [注意力热图：亲手对比遮挡与清零](../attention-visual-lab.md#map) · [第 18 讲：完整流程中的右移](../18-transformer.md#day18-editor)。

## 9｜Devlin 等（2019）：输入里露出的词，不一定不计分 { #bert }

**读原文：** Jacob Devlin、Ming-Wei Chang、Kenton Lee、Kristina Toutanova, *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*，[§3.1 掩码语言模型](https://aclanthology.org/N19-1423.pdf#page=4)，[表 5](https://aclanthology.org/N19-1423.pdf#page=8)。

**问题与原理。** 双向编码器可以利用两侧语境，怎样避免每次都把输入词原样抄出来？原始 BERT 选择约 15% 的词元作为 MLM 目标；在选中的位置中，约 80% 换成特殊掩码，10% 换成随机词元，10% 保留原样。这三种情况下目标都仍是原始词元。论文还用下一句预测（NSP），这是原版设置，不是所有编码器必需。

**原文证据与边界。** 表 5 在同架构的报告中对照 No NSP 和 LTR & No NSP，SQuAD 开发集 F1 分别是 87.9 和 77.8。两行都不做 NSP；差异涉及双向掩码目标与左到右目标，也涉及微调时是否仍只允许模型看到左侧语境，不能说只改了掩码字符，更不能推广为所有生成任务都该双向读。

**课堂练习 · 对位置计分。** 一个小批次恰好选中三个目标位置，一个显示掩码，一个换成随机词，一个原样保留。在“这些位置的平均 MLM 损失”里，分母是几？若改成标准因果下一词预测，猜某一词时能看见它右边的词吗？

??? note "目标是选出来的，不是数掩码符号"
    这三个被选位置都计分，分母是 3。它们的类别是为了练计数，比例不对应原文的随机替换比例。因果模型猜某个词只能依据它之前的位置；双向 MLM 的右文可以是输入。

**继续做：** [第 19 讲：改变目标位置核对分母](../19-pretrained-language-models.md#day19-editor) · [双向掩码和逐词生成对照](../masked-generation.md)。

[返回论文导读](../paper-library.md) · [下一组：翻译与生成评价](evaluation.md)
