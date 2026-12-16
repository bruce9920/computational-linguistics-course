---
description: 从卡片和汉语歧义出发，手算条件概率、贝叶斯公式和独立性，并修改网页中的 Python 算例。
---

# 第五讲 · 概率论基础

**建议 75–90 分钟。** 上一讲把文本切成词并数出了词频。这一讲用计数回答一个新的问题：看到一个有歧义的词，附近的词能在多大程度上帮助我们判断它的义项？先用纸笔算，再在网页里修改数据、运行 Python。

## 预备知识｜从抽卡片到概率

盒中有 3 张蓝卡，标号 B1、B2、B3，另有 1 张黄卡，标号 Y1。摸一张并记录编号，每张被摸到的机会相同。这个例子用来认清概率公式里的对象和分母。

| 术语 | 在这个例子里的含义 |
|---|---|
| 随机试验 | 摸一张卡并记录编号 |
| 样本空间 $\Omega$ | 所有可能的结果，即 B1、B2、B3、Y1 |
| 事件 $A$ | 摸到蓝卡，由 B1、B2、B3 三个结果组成 |
| 概率 $P(A)$ | 总概率分给事件 $A$ 的份额。四张卡等可能，所以是 3/4 |

概率在 0 和 1 之间。所有互斥且穷尽的结果，概率之和是 1。**只有基本结果等可能时**，才能直接用“有利结果数 ÷ 所有结果数”算概率。后面从语料计数时，我们用相对频率估计概率。例如抽取的 12 条语境里有 4 条河岸义，4/12 是这批样本里的比例。

### 补集、交集与并集

令 $B$ 为“摸到编号 1”，即 B1 或 Y1。补集 $A^c$ 表示 A 不发生，交集 $A\cap B$ 表示两件事同时发生，并集 $A\cup B$ 表示至少发生一件。并集的公式要扣除重复计入的交集。

$$
P(A^c)=1-P(A)
$$

$$
P(A\cup B)=P(A)+P(B)-P(A\cap B)
$$

这里 $P(A\cap B)=1/4$，因为只有 B1 同时满足两项。已知摸到编号 1 后，可能结果缩为 B1、Y1，因此蓝卡的条件概率是 1/2。**右边竖线之后写的是已知条件，它决定看哪一组。**

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)},\qquad P(B)>0
$$

??? note "手算检查：并集里有几张卡？"
    4 张。蓝卡有 3 张、编号 1 有 2 张、B1 被两边都数过，所以是 3 + 2 − 1 = 4。

### 从事件到随机变量

随机变量把结果映射成数字。例如用 $X=1$ 表示摸到蓝卡，用 $X=0$ 表示摸到黄卡，就得到一个两点分布。把数值乘以它出现的概率再相加，得到期望。

$$
E[X]=\sum_x xP(X=x)
$$

这里是 $1\times 3/4+0\times 1/4=3/4$。这个计算结构会在第六讲反复出现，只需把 0 和 1 换成每种结果对应的损失。

## 一、把语境变成可数的事件

英语词 *bank* 可以指“银行”，也可以指“河岸”。例如 *She sat on the bank of the river* 里的 *bank* 指河岸，*The bank financed a river cleanup* 里的 *bank* 却指银行。两句里都有 *river*。我们把附近出现 *river* 或 *water* 记为“有水域线索”，然后用人工标注确定每条语境的义项。

以下是 **12 条虚构语境的汇总**。每条只记录一个 *bank* 实例，且每个实例只进入一个格子。从这 12 条语境中等概率抽取一条。令 $R$ 表示“义项为河岸”，$W$ 表示“有水域线索”。

| 人工标注义项 | 有水域线索 $W$ | 无水域线索 | 合计 |
|---|---:|---:|---:|
| 银行 | 2 | 6 | 8 |
| 河岸 $R$ | 3 | 1 | 4 |
| 合计 | 5 | 7 | 12 |

## 二、先找分母，再写概率

**边缘概率**只问一个事件。全表 12 条中有 4 条是河岸，因此 $P(R)=4/12$。有 5 条包含水域线索，因此 $P(W)=5/12$。这里的数字来自表边上的合计。

**联合概率**问两个条件是否同时成立。全表共有 3 条既是河岸又有水域线索，因此 $P(R\cap W)=3/12$。

**条件概率**先缩小观察范围。已知有水域线索时，只看“有水域线索”这一列。5 条里有 3 条是河岸，因此 $P(R\mid W)=3/5$。如果已知义项是河岸，则只看“河岸”这一行。4 条里有 3 条带水域线索，因此 $P(W\mid R)=3/4$。

| 问题 | 分子 | 分母 | 结果 |
|---|---:|---:|---:|
| 随机抽一条，同时是河岸且有线索 | 3 | 12 | 25% |
| 已知有线索，义项为河岸 | 3 | 5 | 60% |
| 已知是河岸，语境有线索 | 3 | 4 | 75% |

**停下来算一次。** 在没有水域线索的 7 条中，有几条是河岸？把你的分子和分母写出来，再展开答案。

??? note "查看答案"
    只有 1 条，所以概率是 $1/7$。对同一条线索，出现和缺失对应两个不同的条件，各自有自己的分母。

### 从条件概率推到乘法公式

把条件概率定义的分母乘回去。同一个交集可以按两种顺序计算。

$$
P(R\cap W)=P(R\mid W)P(W)=P(W\mid R)P(R)
$$

第一种顺序先找有水域线索的例子，再看其中多少是河岸义。第二种顺序先找河岸义，再看其中多少有线索。两条路都回到表中同一个格子，即 12 条里的 3 条。将等号右侧除以 $P(W)$，就得到下节的贝叶斯公式。

## 三、用贝叶斯公式更新义项判断

忽略语境时，我们从表里得到河岸义的**先验概率** $4/12$。看到水域线索后，想求的是**后验概率** $P(R\mid W)$。如果手里已有先验和“河岸义中线索出现的比例”，可以用贝叶斯公式做换算。

$$
P(R \mid W)
= \frac{P(W \mid R)P(R)}{P(W)}
= \frac{(3/4)(4/12)}{5/12}
= \frac{3}{5}.
$$

分子 $(3/4)(4/12)=3/12$，表示同时满足两个条件的比例。分母 $5/12$ 包括所有有水域线索的实例，其中也有 2 条银行义。除完之后，参照范围就从全表缩小到了有线索的那一列。

这个分母也可以拆成两项。假定银行、河岸是本练习的全部义项，把各自出现水域线索的概率按义项占比加权，即 $(2/8)(8/12)+(3/4)(4/12)=5/12$。这就是本例的全概率公式。

### 检查两个事件是否独立

如果 $R$ 和 $W$ 独立，知道有没有水域线索便不会改变河岸义的概率。表里 $P(R)=1/3$，而 $P(R\mid W)=3/5$，两者不相等。在这张小表上，水域线索与义项有关。这个比例只描述自拟样例。实际做词义消歧时，还需在独立语料上验证线索是否有效。

**选读。** 3/5 和 60/100 都等于 0.6。为什么还要问[这两批语境是怎样抽到的](statistics-bridge.md#unit)？

## 四、动手运行真正的 Python

先运行一次，核对两道条件概率。然后把 `finance = (2, 6)` 改成 `finance = (4, 4)`，保持银行义总数为 8。动手之前，先猜哪一个概率会改变。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day5-editor">概率实验代码</label>
  <textarea id="day5-editor" class="cl-code-editor" data-text-code spellcheck="false">
"""Day 05. Counts for an invented word-sense disambiguation exercise."""
from fractions import Fraction

# 每一行依次为：有水域线索、无水域线索。
finance = (2, 6)
river = (3, 1)

finance_total, river_total = sum(finance), sum(river)
water_total = finance[0] + river[0]
total = finance_total + river_total


def show(label, numerator, denominator):
    if denominator == 0:
        print(f"{label}：分母为 0，无法用当前样本估计")
        return
    probability = Fraction(numerator, denominator)
    print(f"{label}：{numerator}/{denominator} = {probability} ≈ {float(probability):.3f}")


show("P(河岸)", river_total, total)
show("P(水域线索)", water_total, total)
show("P(河岸 ∩ 水域线索)", river[0], total)
show("P(水域线索 | 河岸)", river[0], river_total)
show("P(河岸 | 水域线索)", river[0], water_total)

if river_total and water_total:
    prior = Fraction(river_total, total)
    likelihood = Fraction(river[0], river_total)
    evidence = Fraction(water_total, total)
    print("贝叶斯公式复算：", prior * likelihood / evidence)
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

1. `finance` 和 `river` 各是一行计数。下标 `[0]` 取有线索的那一格，`sum(...)` 取行合计。
2. `show` 用标准库的 `Fraction` 保留精确分数，再打印小数。贝叶斯公式的复算应得到相同结果。
3. 修改银行行后，河岸中有线索的比例仍为 $3/4$，看到线索后判为河岸的比例变成 $3/7$。这一步可以用来区分两个条件方向。
4. 把两行的第一格都改为 0，再运行。此时数据里没有任何带线索的实例，条件分母为 0，程序会报告无法估计。

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/probability/bank_lab.py)

## 五、从条件概率走向语言模型

设 $A$ 为某个位置出现“我”，$B$ 为它后面紧跟“喜欢”。乘法公式给出 $P(A\cap B)=P(A)P(B\mid A)$。读作“先算‘我’出现的概率，再算已知‘我’之后出现‘喜欢’的概率”。推广到更长的词序列，这种逐次附加条件的写法就是链式法则，后面的统计语言模型会在此基础上估计下一个词。

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B">
    <h4>1. 求 P(有水域线索 | 河岸)，分母是多少？</h4>
    <button type="button" data-option="A">5</button><button type="button" data-option="B">4</button><button type="button" data-option="C">12</button>
    <p class="cl-explanation" hidden>条件给定“河岸”，只看河岸一行，合计 4 条。</p>
  </section>
  <section class="cl-question" data-correct="A">
    <h4>2. 有线索的银行义由 2 条变成 4 条，河岸行不变。此时 P(河岸 | 有线索) 是多少？</h4>
    <button type="button" data-option="A">3/7</button><button type="button" data-option="B">3/4</button><button type="button" data-option="C">3/5</button>
    <p class="cl-explanation" hidden>线索列总计从 5 条增加到 7 条，交集仍是 3 条。</p>
  </section>
  <section class="cl-question" data-correct="C">
    <h4>3. 已知 P(A)=1/2 且 P(B\mid A)=1/3，两个事件同时发生的概率是多少？</h4>
    <button type="button" data-option="A">1/3</button><button type="button" data-option="B">2/3</button><button type="button" data-option="C">1/6</button>
    <p class="cl-explanation" hidden>先确定 A 的比例，再在其中取满足 B 的比例，相乘得到 1/6。</p>
  </section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 3</p>
</div>

[课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/05-probability.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/05-probability.md) · [上一讲](04-text-computing.md) · [下一讲](06-information-theory.md)
