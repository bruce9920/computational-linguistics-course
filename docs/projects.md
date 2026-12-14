# 综合实践项目

课程计划完成四项实践成果。项目会随着课程推进逐步建立，不预先把计划写成已完成成果。

## 01 中文语料处理工具

完成文本清洗、分词、词频统计和语言特征分析。

## 02 统计语言模型

[开始校园通知语言模型项目](ngram-project.md)。含教学语料、固定划分、可运行实验和评分标准。

## 03 中文文本分类系统

完成语料构建、特征提取、模型训练和效果评价。从[第 14 讲的基线实验](14-text-classification.md)起步，再完成[校园通知分类项目](classification-project.md)：按组划分数据、比较三种模型、分析真实发生的误判。

## 04 Transformer 机制分析

理解自注意力计算，分析模型如何利用上下文信息。先过[第 17 讲](17-attention.md)和[第 18 讲](18-transformer.md)的手算，再做[双头 Transformer 前向实验](transformer-forward.md)。

## 从算例走到完整实验

- [训练 Skip-gram 词向量](skipgram-training.md)、[训练 RNN 与 LSTM](recurrent-training.md)：区分一次手算、真正更新参数和效果评估。
- [掩码预测与逐词生成](masked-generation.md)：追踪词元、条件分布和生成停止条件。
- [限定材料的自动证据核查](evidence-checker.md)：区分“引文存在”“引文支持本断言”和“仅凭现有材料无法判断”。

这些拓展不替代主讲。可以先做课内手算，再从其中挑一个跑完整流程。

## 课程收官：独立研究

按[第 22 讲的证据阅读](22-paper-reading.md)、[第 23 讲的计算核对](23-replication.md)和[第 24 讲的研究项目](24-independent-research.md)依次完成阅读卡、实验记录与小型研究报告。可选[原论文 BPE 算法重实现](bpe-reimplementation.md)核对方法，并用[逐组留一实验](group-sensitivity.md)检查少数组是否主导结论。

[打开项目记录目录](https://github.com/bruce9920/computational-linguistics-course/tree/main/projects)
