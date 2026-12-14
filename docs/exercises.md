# 课后练习

练习将与每周课程对应，兼顾概念理解、形式化分析、算法推导、编程实践和研究设计。

- [打开练习目录](https://github.com/bruce9920/computational-linguistics-course/tree/main/exercises)
- [打开参考答案目录](https://github.com/bruce9920/computational-linguistics-course/tree/main/solutions)

## 已提供的练习

- Day 01：[第一讲课堂测验与研究思考](01-introduction.md) · [五分钟实验自测与解析](start-here.md#check)

- Day 02：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/02-formalization.md) · [答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/02-formalization.md)

- Day 03：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/03-corpus-design.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/03-corpus-design.md)

- Day 04：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/04-text-computing.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/04-text-computing.md)

- Day 05：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/05-probability.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/05-probability.md)

- Day 06：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/06-information-theory.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/06-information-theory.md)

- Day 07：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/07-ngram-language-model.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/07-ngram-language-model.md)

- Day 08：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/08-language-model-smoothing.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/08-language-model-smoothing.md)

- Day 09：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/09-sequence-labeling.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/09-sequence-labeling.md)

- Day 10：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/10-morphology.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/10-morphology.md)

- Day 11：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/11-computational-syntax.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/11-computational-syntax.md)

- Day 12：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/12-computational-semantics.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/12-computational-semantics.md)

- Day 13：[习题](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/13-pragmatics-discourse.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/13-pragmatics-discourse.md)

### 第 14–24 讲

后 11 讲的当堂题、参考答案与研究延伸随讲义提供。先完成题目，再展开答案。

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

## 练习类型

| 类型 | 目标 |
|---|---|
| 概念辨析 | 准确理解术语与理论边界 |
| 语言分析 | 将具体语言现象转化为可分析问题 |
| 公式推导 | 理解概率模型和算法的计算过程 |
| 编程实现 | 独立实现基础算法或处理语料 |
| 研究设计 | 提出假设、变量、数据与评价方案 |

参考答案用于检查思路。开放性研究设计题应重视论证过程，不追求唯一答案。

## 模块综合题

### 模块一｜标注单位

材料为“阅览室周六开放。阅览室周日闭馆。活动室开放时间另行通知。”程序按句给出“开放、闭馆、开放”。自己规定“是否开放”的判断单位，给出一个只匹配“开放”字面的基线，指出至少一条误判，说明怎样处理“另行通知”。提交标注表、基线规则和一条复核意见。

### 模块二｜未见通知

完成[校园通知语言模型项目](ngram-project.md)。比较两种基线，解释上下文何时提高预测概率。

### 模块三｜隐含的篇章关系

材料为“报告厅设备检修。讲座移至二楼。”“报告厅设备检修。前台照常开放。”“讲座移至二楼，因为报告厅设备检修。”一个显式线索程序对前三组分别输出“未知、未知、因果”。自行定义评价单位，说明是否计入方向，提出一个基线并逐组比较。挑一组失败样例，引用原句解释原因。允许不同分析，要求说明语境假设和文本依据。

### 模块四｜对照模型公平吗？
用[分类项目](classification-project.md)提交分组清单、测试混淆矩阵和两条误判分析。条件允许时，再完成[双头前向实验](transformer-forward.md)，记录改动未来词元前后可见范围与中间形状。

### 模块五｜同一输出怎样产生不同分数？
以[第 19–21 讲](19-pretrained-language-models.md)为主课。深入时复算损失或 top-p 边界，实践时冻结两份同题回答并匿名互标，巩固时提交一例引文与断言不匹配的原文和改判标准。

### 模块六｜可复算的结论能推广多远？
提交[原论文算法重实现](bpe-reimplementation.md)的词表、并列规则与输出，再用[逐组留一实验](group-sensitivity.md)报告是否有一个组能让主结论反转。

各道综合题均看四项证据：任务与单位清楚、基线可复现、例证和结果对应、结论符合材料范围。
