# 第二十讲 · 大语言模型生成机制

**建议 40–45 分钟。** 给出开头“图书馆周六”，模型怎样接出“开放”？如果第一步选了概率最高的词，两步之后就一定得到概率最高的短语吗？本讲用一张三列的概率表检验这个猜想。

## 一、文本怎样变成一个预测

把“图书馆周六”按字切，可以得到五个词元；在一个收录“图书馆”和“周六”的示例词表中，也可以只切成两个。词元（token）是分词器处理的单位，可能是字、词的一部分、整个词或字节片段。以下约定用“图书馆 / 周六”，不声称某款产品也这样切分。

[查看“周六”所在行的注意力窗口](attention-visual-lab.md#window)。前缀中已有的词元，这一层都能直接读到吗？

| 步骤 | 示意 | 需要区分的对象 |
|---|---|---|
| 分词并查编号 | 图书馆 → 7，周六 → 2 | 编号只是索引，7 不比 2 更有语义 |
| 查嵌入矩阵 | 取第 7、2 号对应的向量 | 即使是同一个词元，位置和前文也可能不同 |
| 处理上下文 | 因果 Transformer 得到末位状态 $h$ | 它已能汇合前缀信息，不能把它等同于“周六”的初始词向量 |
| 读出分数 | 输出层把 $h$ 变为每个候选的分数 | 这些分数叫 logits，可以为负，不要求和为 1 |

实际模型的输出层通常覆盖整个词表。为方便计算，以下只设置三个候选。假设 $h=(1,1)$，忽略偏置，三个输出行向量分别为 $(\ln 6,0)$、$(0,\ln 3)$ 和 $(0,0)$。各自与 $h$ 作点积，得到“开放、闭馆、延时”的分数 $z=(\ln 6,\ln 3,0)$。这一步是指定读出层后的演算，不是用两维向量模拟训练好的大模型。

## 二、从分数到选词：温度和截断的次序

对正温度 $T$，先将每个分数除以温度，再用 softmax 归一化：

$$
p_i(T)=\frac{\exp(z_i/T)}{\sum_j\exp(z_j/T)}
$$

当 $T=1$，三个权重为 6、3、1，总和为 10，概率为 **0.6、0.3、0.1**。为了避免大数溢出，程序会先从各分数中减去相同的最大值。分子和分母约去同一倍数，结果不变。

- **贪心解码**每一步取概率最大的候选。正温度不会改变不同分数的排序；不能把 0 直接代入上式。
- **随机采样**按概率抽取一个候选。概率 0.6 不表示下一次必然选它。
- **核采样（top-p）**将候选按概率降序排列，保留累计概率**首次达到或超过**阈值的最短前缀，再在其中归一化并抽样。本讲先调温度再截断，平分时按原顺序排列。

例如 $T=1$、阈值为 0.75，先保留“开放”，累计 0.6 不够；再保留“闭馆”，累计 0.9，停止。归一化后为 **2/3、1/3**。阈值控制的是保留下来的概率质量，不是候选数量。

**独立演算。** 阈值不变，温度改成 0.5。请先算三个新权重，再判断哪些词能参加抽样。最后把温度恢复为 1，阈值改成 0.6，重复判断。

??? note "核对：跨过阈值的那个词也要保留"
    温度减半，权重为 36、9、1。“开放”的概率变成 36/46，约 0.783，单独就达到 0.75，截断后概率为 1。恢复温度 1、阈值 0.6 时，第一个候选恰好达到阈值，也只保留一个。两种设置得到同样的候选集合，但截断前的分布不同。

**选读。** 截断后“闭馆”抽不到，原模型给它的损失还是有限的吗？[分别用两个分布核对](attention-bridge.md#decoding)。

## 三、自回归：前一次选择会改变下一道题

把已经选出的词元接回前缀，再算下一个词元的分布，直到遇到结束标记或达到长度限制。给定前缀 $c$，连续生成两项的模型概率为

$$
p(x_1,x_2\mid c)=p(x_1\mid c)\,p(x_2\mid c,x_1)
$$

这次先看原始模型概率，**不截断、温度为 1**。设第二步只能接以下三种成分，数据均为课堂构造。

| 第一步 | 第一步概率 | 接“。” | 接“至” | 接“半天” |
|---|---:|---:|---:|---:|
| 开放 | 0.6 | 0.40 | 0.35 | 0.25 |
| 闭馆 | 0.3 | 0.90 | 0.05 | 0.05 |
| 延时 | 0.1 | 0.30 | 0.60 | 0.10 |

逐步贪心走“开放 → 。”，两步联合概率为 $0.6\times0.4=0.24$。先走“闭馆”，再接“。”，联合概率却有 $0.3\times0.9=0.27$。每行只需取最大条件概率，再乘该行的第一步概率。第三行上限为 0.06，因此这张表的最优两步路径是“闭馆 → 。”。

这里比较的是**固定两步的前缀**。句号仍是一个普通词元，“开放至”也还可以继续。若比较完整句子，还需约定结束标记、长度和计分办法。

## 四、可编辑实验：把采样分布和模型概率分开

先运行默认输入，再把温度改为 0.5。上半段只演示第一步如何抽样；下半段固定使用原始模型概率，穷举九条两步路径。预测哪部分输出会变，再核对结果。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day20-editor">温度、核采样与两步搜索</label>
  <textarea id="day20-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import exp, log, isclose, isfinite
from random import Random

temperature, top_p, seed = 1.0, 0.75, 7
scores = {"开放": log(6), "闭馆": log(3), "延时": 0.0}
second = {"开放": [0.40, 0.35, 0.25],
          "闭馆": [0.90, 0.05, 0.05],
          "延时": [0.30, 0.60, 0.10]}
endings = ["。", "至", "半天"]


def distribution(t):
    if not (isfinite(t) and t &gt; 0):
        raise ValueError("温度须为正的有限数")
    m = max(scores.values())
    weights = {w: exp((z - m) / t) for w, z in scores.items()}
    return {w: a / sum(weights.values()) for w, a in weights.items()}


def nucleus(probs, p):
    if not 0 &lt; p &lt;= 1:
        raise ValueError("top_p 应在 (0, 1] 内")
    kept = {}
    for word in sorted(probs, key=probs.get, reverse=True):
        kept[word] = probs[word]
        if sum(kept.values()) &gt;= p:
            break
    return {w: a / sum(kept.values()) for w, a in kept.items()}


raw = distribution(temperature)
q = nucleus(raw, top_p)
print("调温后", {w: round(a, 4) for w, a in raw.items()})
print("截断后", {w: round(a, 4) for w, a in q.items()})
print("一次抽样", Random(seed).choices(list(q), weights=list(q.values()))[0])

base = distribution(1.0)
paths = {}
for first, row in second.items():
    assert len(row) == len(endings) and isclose(sum(row), 1) and min(row) &gt;= 0
    for last, p in zip(endings, row):
        paths[first, last] = base[first] * p
assert isclose(sum(paths.values()), 1)
a = max(base, key=base.get)
greedy = (a, endings[second[a].index(max(second[a]))])
for label, pair in [("指定路径", ("开放", "。")), ("逐步贪心", greedy)]:
    print(label, "".join(pair), round(paths[pair], 4))
best_score = max(paths.values())
for pair, score in paths.items():
    if isclose(score, best_score, rel_tol=1e-12):
        print("两步最优", "".join(pair), round(score, 4))
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

**拓展实验：** [选做：重新分词、逐词元生成，直到遇到结束标记](masked-generation.md)。

## 五、独立研究：设计一个能推翻自己猜想的改动

固定第一步不变，只修改“开放”一行的三个条件概率，保持它们非负且和为 1。

1. 要让**指定路径**“开放 → 。”的两步概率严格超过“闭馆 → 。”的两步概率，接“。”的条件概率要满足什么条件？写一组使两条路径打平的数，再写一组使前者胜出的数。
2. 如果只要求**逐步贪心选出的路径**严格超过“闭馆 → 。”，接“。”也必须满足同一个条件吗？试着构造反例。

先写预测，再运行验证。保留修改前后的表格，分别记录指定路径、贪心路径和两步最优路径。

??? note "阈值、并列和结论边界"
    设接“。”的条件概率为 $q$。指定路径胜出当且仅当 $0.6q>0.27$，即 $q>0.45$。按表中列序，改为 `[0.45, 0.35, 0.20]` 时，“开放。”与“闭馆。”同为 0.27；改为 `[0.50, 0.30, 0.20]` 时，“开放。”得到 0.30。程序用 `isclose` 容许微小的浮点误差，列出并列最优路径。

    贪心第一步仍选“开放”，第二步却未必选句号。改为 `[0.40, 0.50, 0.10]` 时，“开放。”只有 0.24，贪心选出的是“开放至”，得分 $0.6\times0.50=0.30$。因此，贪心路径胜过“闭馆 → 。”的充要条件是这一行的**最大值**大于 0.45。要判断哪条通知符合事实，还得查同一日期适用的公告。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A"><h4>在正温度下只调低温度，最高分候选唯一。它的排名会变吗？</h4><button type="button" data-option="A">不会，但概率会变</button><button type="button" data-option="B">一定会换成另一个候选</button><p class="cl-explanation" hidden>除以正数和取指数都保持严格大小关系。</p></section>
  <section class="cl-question" data-correct="B"><h4>把“闭馆。”的模型概率算成 0.27，是否说明周六闭馆的现实概率是 27%？</h4><button type="button" data-option="A">是</button><button type="button" data-option="B">不能这样解释</button><p class="cl-explanation" hidden>这里求的是给定词元前缀后的文本概率，未读取或核验开放公告。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

**读原文。** 分词可读 [Sennrich 等，子词单元与罕见词](https://aclanthology.org/P16-1162/)；采样可读 [Holtzman 等，The Curious Case of Neural Text Degeneration，§3.1](https://arxiv.org/pdf/1904.09751)。找出第二篇论文如何定义随分布变化的候选集合。

[上一讲](19-pretrained-language-models.md) · [返回模块](modules/module-05.md) · [下一讲](21-llm-language-research.md)

**离线实验：** [Python 源码](assets/labs/20-llm-generation.py)。下载后用本地 Python 3 运行，无需第三方库。
