# 难点选读 · 先找到自己卡住的那一步

下列选读和交互图解用正课里的例子把中间步骤补出来。按问题选读即可，不计入 24 讲的必修时长。先写一行自己的结果，再展开答案或运行程序。

## 数据和概率

- 已经算出 3/5，为什么还要问抽了多少条？从[一条语境的方差](statistics-bridge.md#variance)算到[样本比例的标准误](statistics-bridge.md#se)。
- 同一组数字什么时候求均值、求和或取最大？对照[按词元评分与路径后验](statistics-bridge.md#denominator)。
- 两个系统都答了 6 题，怎么设计比较？看[计分单位与抽样单位](statistics-bridge.md#paired)。

## 从预测到训练

**交互图解。** [看梯度怎样沿箭头回传](model-visual-lab.md#mlp)，再[滑动卷积窗口](model-visual-lab.md#cnn)，找出“不暂停”和“不再暂停”哪一步出现了分歧。

- 一个特征怎样影响输出概率？按[五个参数算一次前向传播](neural-training-bridge.md#forward)。
- 看得懂损失，算不出梯度？从[最后一个误差往回推](neural-training-bridge.md#backward)，再[用差分核对符号](neural-training-bridge.md#check)。
- 为什么循环网络里的状态和导数不是同一个数？[追踪“已满”到“请”的一步](neural-training-bridge.md#recurrence)。

## 从矩阵到生成

**交互图解。** [在注意力热图里遮住“周六”](attention-visual-lab.md)，试试只清零内容，下一词还会不会影响当前行。

- 为什么查询要乘键的转置？[把点积摆回行和列](attention-bridge.md#multiply)。
- 遮挡、层归一化和词表概率各自沿哪一维算？看[可见位置](attention-bridge.md#mask)和[三个不同的归一化范围](attention-bridge.md#axes)。
- 模型给某个词 0.3，实际抽到它的概率为什么能是 0？[从分数跟到采样分布](attention-bridge.md#decoding)。

[返回学习指南](learning-guide.md) · [24 周大纲](course-outline.md)
