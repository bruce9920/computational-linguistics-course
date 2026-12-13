# 课后练习

练习将与每周课程对应，兼顾概念理解、形式化分析、算法推导、编程实践和研究设计。

- [打开练习目录](https://github.com/bruce9920/computational-linguistics-course/tree/main/exercises)
- [打开参考答案目录](https://github.com/bruce9920/computational-linguistics-course/tree/main/solutions)

## 已提供的练习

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

三道综合题均看四项证据：任务与单位清楚、基线可复现、例证和结果对应、结论符合材料范围。
