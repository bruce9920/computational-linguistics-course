# 实验与代码实践 { #_1 }

先选你想做的事。这里的链接直接打开实验或代码，不必从头翻讲义。

- [直接操作图解](#interactive) · 不用装 Python，不用等待解释器。
- [在网页改一行 Python](#browser-python) · 第一次运行要联网加载 Python 环境。
- [下载 Notebook 或源码](#downloads) · 下载后在自己的 Jupyter 或 Python 环境运行。

第一次做实验？从[第 1 讲：体裁混杂课堂实验](01-introduction.md#genre-experiment)开始。想第一次改代码？用[第 4 讲：改词典、重数词频](04-text-computing.md#day4-editor)。

## 直接操作图解 { #interactive }

选一项做一次对照，记下“我只改了什么”和“哪个结果变了”。这些图解需要浏览器启用 JavaScript，不用加载 Python。

- **数据与语法**：[体裁混杂](01-introduction.md#genre-experiment)，比较匹配前后的平均句长差；[短语的两棵树](02-formalization.md#np-recursion)，换一种括号顺序，看看字串不变时结构怎样变；[分层抽样](03-corpus-design.md#sampling-demo)，固定样本量，换抽样方案，比较各层入样构成。
- **神经网络**：[MLP 的一次训练](model-visual-lab.md#mlp)，学习率改为 0，查看梯度和实际改变量；[CNN 的滑动窗口](model-visual-lab.md#cnn)，对照“不暂停”和“不再暂停”哪一窗失去激活。
- **生成前的注意力**：[因果掩码热图](attention-visual-lab.md#map)，比较屏蔽“周六”和只清零它的值，查看分母和读出的第一坐标。

## 在网页改一行 Python { #browser-python }

点链接会跳到该讲的编辑器。先点 **运行 Python** 留下原结果，再按下表只改一处。首次运行需要联网加载环境；不能加载时，可用讲义里的源码，或把编辑器中的示例复制到本地 Python 运行。小实验无需 GPU 或付费 API。

### 第 4–9 讲：文本与统计 { #python-04-09 }

| 直达编辑器 | 第一次试什么 |
|---|---|
| [04 · 分词与计数](04-text-computing.md#day4-editor) | 运行“③ 分词与计数”，换成“④ 换词典”再运行；核对哪一次切分变了。 |
| [05 · 条件概率](05-probability.md#day5-editor) | 保持银行义总数为 8，把 `finance` 从 `(2, 6)` 改成 `(4, 4)`；核对两个条件概率哪个变了。 |
| [06 · 交叉熵与困惑度](06-information-theory.md#day6-editor) | 把晴、雨各占一半改成晴 3/4、雨 1/4；比较交叉熵和困惑度。 |
| [07 · N-gram](07-ngram-language-model.md#day7-editor) | 把 `order` 从 2 改为 3；查看“茶”的概率。 |
| [08 · 平滑](08-language-model-smoothing.md#day8-editor) | 把 `k` 改为 0.5；比较已见与未见转移的概率。 |
| [09 · HMM 与 Viterbi](09-sequence-labeling.md#day9-editor) | 把“画 花”换成“花 画”；核对最佳标签路径和分数。 |

### 第 10–13 讲：语言分析 { #python-10-13 }

| 直达编辑器 | 第一次试什么 |
|---|---|
| [10 · 词法](10-morphology.md#day10-editor) | 把 `they saw cities` 换成 `the saw`；比较 `saw` 的词元和词性。 |
| [11 · 句法](11-computational-syntax.md#day11-editor) | 把输入改为 `I saw the student`；观察完整分析数和 CKY 的非空区间。 |
| [12 · 语义](12-computational-semantics.md#day12-editor) | 把句子改成“苹果 发布 手机”；比对语境义项与静态共现向量。 |
| [13 · 语用与篇章](13-pragmatics-discourse.md#day13-editor) | 把代词改成“它”；看看哪些候选被排除。 |

### 第 14–24 讲：模型、生成与研究 { #1424 }

| 直达编辑器 | 第一次试什么 |
|---|---|
| [14 · 文本分类](14-text-classification.md#day14-editor) | 把 `negation` 改为 `True`；检查带“不暂停”的两条开发例是否都改判。 |
| [15 · 词向量](15-word-embeddings.md#day15-editor) | 把 `eta` 改为 0；核对目标词损失是否仍会下降。 |
| [16 · RNN 与 LSTM](16-neural-language-models.md#day16-editor) | 把循环权重 `recurrent` 改为 0；比较两种前缀的候补概率。 |
| [17 · 注意力](17-attention.md#day17-editor) | 只把 `V` 第三行改为 `(0, 4)`；看权重和读出哪个变了。 |
| [18 · Transformer](18-transformer.md#day18-editor) | 把末位的替换值 `replacement` 改为 `-3`；找出因果遮挡下不变的行。 |
| [19 · 预训练](19-pretrained-language-models.md#day19-editor) | 掩码位置只留第 3 位；检查 MLM 损失按哪些位置计。 |
| [20 · 生成](20-llm-generation.md#day20-editor) | 把温度改为 0.5；对照第一步采样分布与两步路径排序。 |
| [21 · 语言研究](21-llm-language-research.md#day21-editor) | 把第 4 条引文由 A 改成 B；看答案正确率和引文指标是否一起变。 |
| [22 · 论文阅读](22-paper-reading.md#day22-editor) | 比较英译德和英译俄的未见词 F1 变化方向；区别 F1 百分点与 BLEU 分差。 |
| [23 · 研究复现](23-replication.md#day23-editor) | 先猜替换低频词后有几条测试通知和训练句相同，再核对逐条输出。 |
| [24 · 独立研究](24-independent-research.md#day24-editor) | 新增一条标签为 `None` 的待定样本；核对计分条数和排除条数。 |

## 网页拓展与项目 { #_3 }

以下是较长的网页 Python 练习。实验页上有步骤、结果核对和本地运行说明。需要做一份可提交的报告时，参看[综合项目](projects.md)。

- **统计与分类**：[用留出通知比较 N-gram](ngram-project.md) · [用分组测试检查分类误判](classification-project.md)
- **神经网络**：[训练 Skip-gram](skipgram-training.md) · [分开检验 RNN 与 LSTM 的回传](recurrent-training.md) · [双头 Transformer 前向计算](transformer-forward.md)
- **生成与核查**：[比较双向掩码与逐词生成](masked-generation.md) · [核查限定材料中的证据](evidence-checker.md)
- **论文与研究**：[重实现 BPE](bpe-reimplementation.md) · [逐组留一：看看少数样本是否左右结论](group-sensitivity.md)

## 下载 Notebook 或源码 { #downloads }

<span id="_2"></span>

下面的 `.ipynb` 在 GitHub 可预览。要修改和运行，请下载后用自己的 Jupyter 打开；`.py` 是单独的脚本，用本地 Python 运行。它们不是网页编辑器。

- **第 1 讲 · Python 脚本**：[中文歧义与切分](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/ambiguity_demo.py) · [体裁混杂的加权均值](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/genre_confounding.py)
- **第 2 讲 · Jupyter Notebook**：[微型 CFG 生成器](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/02-formal-grammar.ipynb) · [NP 递归与歧义](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/02-recursive-np.ipynb)
- **第 3 讲 · Jupyter Notebook**：[语料抽样与标注一致性](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/03-corpus-lab.ipynb)
- **第 4 讲 · Jupyter Notebook**：[文本规范化、正则与分词](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/04-text-computing.ipynb)

<span id="_4"></span>

[打开 Notebooks 代码目录](https://github.com/bruce9920/computational-linguistics-course/tree/main/notebooks)。第 5 讲以后请用[网页 Python](#browser-python)或实验页提供的本地源码，不必等待对应的 Notebook。

### Notebook 编写规范 { #notebook }

1. 开头说明实验目标、先修知识和运行环境。
2. 每个代码单元围绕一个清晰步骤。
3. 关键算法尽量先解释原理，再调用现成库。
4. 标注数据来源、许可和预处理方式。
5. 展示输出后解释结果，不只贴运行截图。
6. 记录随机种子、依赖版本和评价指标，保证实验可复现。

[回到学习指南](learning-guide.md) · [找课后练习和答案](exercises.md)
