# 第十四讲 · 机器学习与文本分类

**建议 40–45 分钟。** 先用 10 分钟定标签、选特征，再用 15 分钟手算分类结果，最后用 15–20 分钟跑实验、查错。准备一张纸，记录每次模型改动前的预测。

> 甲：本周增设临时窗口，办证服务不暂停。
>
> 乙：因设备检修，办证服务临时暂停。

假如你负责把停办通知推送给准备出门的读者，哪条需要发？上节课我们读句子，找话语意图。这一讲换个角色：亲手把判断依据写成计算机能处理的特征，看看它在什么地方漏掉了句意。

## 一、从标注到学习

把一则通知当成一个样本。**正类**（1）表示它宣布某项既有服务正在或将要中止；**负类**（0）包括照常服务、恢复服务和增开服务。暂时排除信息不足或同时涉及多项互相冲突安排的通知。这是本课的标注约定。

监督学习要从带标签的例子中估计参数，再用这些参数预测新例子的标签。先把分好词的通知压缩成两个二值特征：第一位记“临时”是否出现，第二位记“暂停”是否出现。出现记 1，缺席记 0；重复两次仍记 1。

| 通知片段 | 特征向量 | 人工标签 |
|---|---|---:|
| 临时 窗口 不 暂停 办理 | (1, 1) | 0 |
| 办证 服务 临时 暂停 | (1, 1) | 1 |
| 校车 停运 一日 | (0, 0) | 1 |

只接收这两个特征的确定性分类器，对前两条只能给出同一答案。哪怕训练样本再多，模型也看不见“不”修饰了谁。**特征工程**首先要问：转成数字时，哪一条有用的语言信息被删了？

<figure class="cl-linguistics-figure"><div class="cl-linguistics-diagram" role="img" aria-label="从训练通知及标签估计参数，再为每条新通知选择得分较高的类别"><div class="cl-linguistics-flow"><div><strong>训练</strong><span>按类别统计特征</span></div><div><strong>预测</strong><span>新通知 → 两个分数</span></div><div><strong>评价</strong><span>核对漏报和误报</span></div></div></div><figcaption>先分数据，再拟合参数。评价时才把预测与参考标签配对。</figcaption></figure>

**选读。** 把这两个二值特征送入神经网络，[更新五个参数后能区分“不暂停”吗](neural-training-bridge.md#features)？也可以[在图里切换训练句，观察两句各自的损失](model-visual-lab.md#mlp)。

## 二、训练一个伯努利朴素贝叶斯分类器

回到[第五讲的贝叶斯公式](05-probability.md)。要比较同一条通知属于哪个类别，分母相同，只需比较类别先验乘以该类下观察到当前特征的概率。**朴素**指模型假定：给定类别后，各特征条件独立。现实中“临时”和“暂停”常结伴出现，这只是为便于估计而作的假设。

记类别为 $c$，训练集中共有 $N$ 篇，其中 $N_c$ 篇属于该类，$n_{cj}$ 篇出现特征 $j$。先验按篇数估计。每个特征有“出现”和“缺席”两种结果，各加一次虚拟计数，得到出现概率：

$$
P(c)=\frac{N_c}{N},\qquad p_{cj}=\frac{n_{cj}+1}{N_c+2}
$$

| 教学训练集 | 篇数 | 有“临时” | 有“暂停” | 两个特征各自的出现概率 |
|---|---:|---:|---:|---:|
| 中止服务 | 3 | 2 | 2 | 3/5 |
| 其他 | 5 | 1 | 1 | 2/7 |

看到特征就乘 $p_{cj}$，没看到就乘 $1-p_{cj}$。对两维向量 $x$，类别得分为：

$$
S(c,x)=P(c)\prod_{j=1}^{2} p_{cj}^{x_j}(1-p_{cj})^{1-x_j}
$$

对 (1, 1)，正类得分是 $(3/8)(3/5)^2=0.135$，负类得分是 $(5/8)(2/7)^2\approx0.0510$，所以预测为正。两个分数尚未归一化；0.135 不能读作“中止服务的概率为 13.5%”。

**合上答案先算。** “临时 增开 一班”只有第一个特征。写出两类的乘式，尤其注意没有“暂停”时该乘什么。

??? note "核对 (1, 0) 的两个分数"
    正类为 $(3/8)(3/5)(2/5)=0.09$；负类为 $(5/8)(2/7)(5/7)\approx0.1276$，预测为负。若只乘出现项，会忽略“暂停”缺席这条证据。

## 三、准确率相同，使用体验会相同吗？

先设一个便于比较的**多数类基线**：总猜训练中篇数更多的类别，这里是 0。再让两个系统都预测下面六条自拟开发样本。表里的人工标签只用于评分。

| 编号 | 已分词的通知 | 标签 | 你的贝叶斯预测 |
|---|---|---:|---|
| A | 图书馆 临时 暂停 借书 | 1 | ？ |
| B | 校车 停运 一日 | 1 | ？ |
| C | 临时 窗口 不 暂停 办理 | 0 | ？ |
| D | 食堂 正常 营业 | 0 | ？ |
| E | 临时 增开 一班 | 0 | ？ |
| F | 门诊 恢复 挂号 | 0 | ？ |

把该推且推的记作 TP，误推记 FP，漏推记 FN，正确不推记 TN。准确率看全部判断，精确率看推送中有多少条确实该推，召回率看该推的有多少条被找到。

$$
\mathrm{Acc}=\frac{TP+TN}{N_{\mathrm{dev}}},\quad P=\frac{TP}{TP+FP},\quad R=\frac{TP}{TP+FN}
$$

这里 $P$ 表示正类精确率。用计数直接算正类 F1，可以避免先给没有推送的系统硬算精确率：

$$
F_1=\frac{2TP}{2TP+FP+FN}
$$

??? note "先写混淆矩阵，再对照"
    贝叶斯依次预测 1、0、1、0、0、0，TP、FP、FN、TN 分别是 1、1、1、3。准确率 4/6，精确率、召回率和 F1 都是 0.5。多数类基线同样答对 4/6，却漏掉全部正类：精确率无定义，召回率与 F1 为 0。若应用最怕乘客白跑一趟，只看准确率会漏掉这个差别。

## 四、只改变一个语言线索

先运行原版。再把 <code>negation</code> 改成 <code>True</code>，令紧跟在“不”后面的“暂停”不再计入第二个特征。训练和开发使用同一套新规则。运行前先猜：C 会改变吗？B 呢？

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day14-editor">可编辑的 Python 实验 · 两个特征能听懂否定吗？</label>
  <textarea id="day14-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import prod

negation = False
train = [
    ("阅览室 临时 暂停 开放", 1), ("东门 临时 关闭", 1),
    ("借阅 暂停 办理", 1), ("南门 正常 开放", 0),
    ("图书馆 临时 加开 座位", 0), ("咨询 服务 不 暂停", 0),
    ("恢复 供水", 0), ("讲座 如期 举行", 0)
]
dev = [
    ("图书馆 临时 暂停 借书", 1), ("校车 停运 一日", 1),
    ("临时 窗口 不 暂停 办理", 0), ("食堂 正常 营业", 0),
    ("临时 增开 一班", 0), ("门诊 恢复 挂号", 0)
]

def features(text):
    words = text.split()
    pause = any(w == "暂停" and not (negation and i and words[i-1] == "不")
                for i, w in enumerate(words))
    return (int("临时" in words), int(pause))

prior, probs = {}, {}
for c in (0, 1):
    rows = [features(t) for t, y in train if y == c]
    prior[c] = len(rows) / len(train)
    probs[c] = [(sum(col) + 1) / (len(rows) + 2) for col in zip(*rows)]
    print("类别", c, "特征概率", [round(p, 4) for p in probs[c]])

def score(c, x):
    return prior[c] * prod(p if a else 1-p for a, p in zip(x, probs[c]))

guesses = []
for text, gold in dev:
    x = features(text)
    s0, s1 = score(0, x), score(1, x)
    guess = int(s1 &gt; s0)  # 平分时判 0
    guesses.append(guess)
    print(text, x, "预测/参考", guess, gold)

def ratio(num, den):
    return round(num / den, 4) if den else "未定义"

def report(label, pred):
    pairs = [(gold, y) for (_, gold), y in zip(dev, pred)]
    tp, fp, fn, tn = [pairs.count(k) for k in [(1,1), (0,1), (1,0), (0,0)]]
    print(label, "TP/FP/FN/TN", tp, fp, fn, tn,
          "准确率", ratio(tp + tn, len(dev)),
          "正类精确率", ratio(tp, tp + fp), "正类召回率", ratio(tp, tp + fn),
          "正类 F1", ratio(2 * tp, 2 * tp + fp + fn))

report("多数类", [max(prior, key=prior.get)] * len(dev))
report("贝叶斯", guesses)
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

??? note "核对改动及其影响范围"
    训练负类里唯一的“暂停”被“不”否定，因此第二个出现概率从 2/7 降至 1/7。C 改判为 0，B 的“停运”仍未被识别。模型答对 5/6，正类 F1 为 2/3。再试“不 会 暂停”，看看相邻检查能否识别隔着一个词的否定。

## 五、独立研究：这条规则能换一批通知再用吗？

我们已经看过开发集的错误并据此调整特征，所以这六条只能记录调试过程。写一页研究方案，检验“处理否定能减少误推，且不增加漏推”：

1. 给原通知、转载、近似改写和同一事件的更新稿统一组号，整组划入训练、开发或测试。若要考察跨模板迁移，还应把同模板的变体放在同一侧。
2. 只在训练集估计参数，在开发集定特征和阈值。封存测试标签，固定两个版本后在同一批样本上评价一次。
3. 分别列出否定句、替代表达（如“停运”）和一般句的样本数、误推与漏推。若误推减少、漏推却增加，原假设的哪一部分没有得到支持？

**交付物**：标签规范、分组依据、两张混淆矩阵和两条带原文的误差分析。今天的数字只能说明这组教学样例发生了什么。下一讲要解决另一个问题：“停运”和“暂停”没有共享一个完整词，怎样让模型从它们的使用环境中学到联系？

**继续动手：** [校园通知分类项目](classification-project.md)把材料扩展到 120 条自拟通知。先按事件和模板分组，再让多数类、朴素贝叶斯和逻辑回归在同一批通知上做判断。留意“暂停”和“不暂停”各自落在哪一格。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B"><h4>伯努利模型里，“暂停”没有出现时怎样计分？</h4><button type="button" data-option="A">直接跳过</button><button type="button" data-option="B">乘该类的缺席概率</button><p class="cl-explanation" hidden>出现和缺席都是二值特征的观测结果。</p></section>
  <section class="cl-question" data-correct="A"><h4>根据六条样本改了否定规则，如何估计新样本上的效果？</h4><button type="button" data-option="A">固定规则，另取未参与调试的测试组</button><button type="button" data-option="B">把六条重排后再算</button><p class="cl-explanation" hidden>重排不会消除调试时已经利用的信息。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[原始论文 · McCallum 与 Nigam（1998），对照伯努利与多项式事件模型](https://www.cse.iitb.ac.in/~soumen/readings/papers/McCallumN1998event.pdf)

[上一讲](13-pragmatics-discourse.md) · [返回模块](modules/module-04.md) · [下一讲](15-word-embeddings.md)

**离线实验：** [Python 源码](assets/labs/14-text-classification.py)。下载后用本地 Python 3 运行，无需第三方库。
