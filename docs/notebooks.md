# 代码实践

代码实践以 Jupyter Notebook 为主，与课程周次对应。每份 Notebook 应尽量做到可以独立运行、过程可检查、结果可解释。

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

## 计划中的实践

- N-gram 语言模型与困惑度
- HMM / Viterbi 的拓展 Notebook
- 中文文本分类和 Transformer 的拓展 Notebook
