# 代码实践

想先试一段代码？打开[第四讲的文本实验器](04-text-computing.md)，点“③ 分词与计数”，再点“运行 Python”。首次运行要联网加载环境。网页实验与下方列出的 Jupyter Notebook 是两种不同的练习方式。

[打开 Notebooks 代码目录](https://github.com/bruce9920/computational-linguistics-course/tree/main/notebooks)

## Notebook 编写规范

1. 开头说明实验目标、先修知识和运行环境。
2. 每个代码单元围绕一个清晰步骤。
3. 关键算法尽量先解释原理，再调用现成库。
4. 标注数据来源、许可和预处理方式。
5. 展示输出后解释结果，不只贴运行截图。
6. 记录随机种子、依赖版本和评价指标，保证实验可复现。

## 已提供的实践

- [Day 01：中文歧义与词语切分（Python）](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/ambiguity_demo.py)

- [Day 02：微型 CFG 生成器](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/02-formal-grammar.ipynb)
- [Day 02：NP 递归结构与歧义](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/02-recursive-np.ipynb)
- [Day 01：写作体裁混杂的加权均值实验](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/genre_confounding.py)

- [Day 03：语料抽样与标注一致性](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/03-corpus-lab.ipynb)

- [Day 04：文本规范化、正则与分词](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/04-text-computing.ipynb)

## 第 14–24 讲随堂实验

实验入口和离线运行方式见各讲。课程里的小数据实验无需 GPU 或付费 API。

- [第十四讲：机器学习与文本分类](14-text-classification.md)
- [第十五讲：词向量](15-word-embeddings.md)
- [第十六讲：神经网络语言模型](16-neural-language-models.md)
- [第十七讲：Attention 机制](17-attention.md)
- [第十八讲：Transformer](18-transformer.md)
- [第十九讲：预训练语言模型](19-pretrained-language-models.md)
- [第二十讲：大语言模型生成机制](20-llm-generation.md)
- [第二十一讲：大模型语言研究](21-llm-language-research.md)
- [第二十二讲：计算语言学论文阅读](22-paper-reading.md)
- [第二十三讲：经典研究复现](23-replication.md)
- [第二十四讲：独立研究项目](24-independent-research.md)

## 可选的网页实验与项目

- **统计与分类**：[N-gram 与困惑度](ngram-project.md) · [校园通知分类](classification-project.md)
- **神经网络**：[训练 Skip-gram](skipgram-training.md) · [训练 RNN 与 LSTM](recurrent-training.md) · [双头 Transformer 前向计算](transformer-forward.md)
- **生成与核查**：[掩码预测与逐词生成](masked-generation.md) · [限定材料的证据核查](evidence-checker.md)
- **论文与研究**：[重实现 BPE](bpe-reimplementation.md) · [逐组留一敏感性实验](group-sensitivity.md)

## 计划中的实践

HMM / Viterbi、中文文本分类和 Transformer 的拓展 Notebook 尚未发布。上面的网页实验可以直接运行。
