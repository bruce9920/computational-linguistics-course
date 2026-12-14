# 第十七讲 · Attention 机制

**核心课 40 分钟：读例句 5 分钟，推导与手算 15 分钟，改程序 12 分钟，检验解释 8 分钟。** 备好纸笔。今天的目标是算出一行注意力权重，再用这行数读出一个向量，并说明这两者各自能支持什么判断。

## 一、读到“他”时，前文哪些位置值得回看？

> 小周把讲义交给了小林。他随后把讲义收进了书包。

先猜“他”指谁。把后一句改成“他随后又去复印了十份”，你的判断会变吗？如果只给你读到“他”为止，你还能用后面的动词作证据吗？

上讲的循环网络把前文信息逐步写入状态。注意力（attention）提供了另一种操作：保留一组可供读取的向量，在需要时计算本次应怎样组合它们。两种操作可以同时使用。本讲先抽出一次读取，暂不建完整网络。

我们只保留“小周、讲义、小林”三个位置作教学演示。真实模型的输入可以含更多位置，注意力也没有“必须只看人名”这条规则。**下列向量均为手工指定**，不是任何模型对这句话做出的实测判断。

## 二、匹配用键，读出用值

| 符号 | 名称 | 在本次计算里做什么 |
|---|---|---|
| $q$ | 查询向量（query） | 从“他”所在位置发出，用来和各个键比较 |
| $k_j$ | 键向量（key） | 位置 $j$ 提供的匹配信息，维数必须与 $q$ 相同 |
| $v_j$ | 值向量（value） | 位置 $j$ 提供的待组合信息，维数可与键不同 |

点积的算法是同坐标相乘再相加。键有 $d_k$ 个坐标，把点积除以 $\sqrt{d_k}$，得到一个未归一化的分数。这里默认至少有一个位置可见。用 $S$ 记录可见位置，把不可见位置的权重直接记为零。对 $j\in S$，计算：

$$
s_j=\frac{q\cdot k_j}{\sqrt{d_k}},\qquad
a_j=\frac{\exp(s_j)}{\sum_{t\in S}\exp(s_t)},\qquad
z=\sum_{j\in S}a_jv_j
$$

中间这一步叫 **softmax**。每个指数都大于零，分子加起来正好等于分母，所以一行权重之和等于 1。最后得到的 $z$ 是值向量的加权平均。权重最大的那个位置，并不单独决定读出的内容。

??? note "为什么除以维数的平方根？"
    做一个简化估算：假设查询和键的各坐标相互独立，均值为 0，方差为 1。对应坐标的乘积方差也是 1。把 $d_k$ 个这样的量相加，方差变成 $d_k$，标准差就是 $\sqrt{d_k}$。除以这个数，使分数的典型尺度较稳定。若分差过大，softmax 容易把权重集中到少数位置，使许多梯度很小。这个估算说明设计动机，不要求训练后的坐标严格独立。

## 三、手算一行，再独立算一行

给定 $q=(2,0,0,0)$，键的维数是 4，值的维数是 2。先盖住表格右半边，自己算一遍。

| 位置 | 键 | 值 | 点积 | 缩放后 | 指数 | 权重约为 |
|---|---|---|---:|---:|---:|---:|
| 小周 | $(1,0,0,0)$ | $(1,0)$ | 2 | 1 | 2.7183 | 0.6652 |
| 讲义 | $(-1,0,0,0)$ | $(0,0)$ | −2 | −1 | 0.3679 | 0.0900 |
| 小林 | $(0,1,0,0)$ | $(0,2)$ | 0 | 0 | 1 | 0.2447 |

分母约为 4.0862。“讲义”的值向量虽然为零，仍参与分母的计算。用未舍入权重，分别计算输出的两个坐标：

$$
z=(a_1,\ 2a_3)\approx(0.6652,\ 0.4895)
$$

**独立题。** 表格中的键和值都保持不变，另取 $q'=(0,2,0,0)$。写出新的三个分数、权重和两个输出坐标。如果两次查询叠成一张表，该让每一行加起来等于 1，还是所有六个数加起来等于 1？

??? note "核对第二行"
    缩放后分数为 $(0,0,1)$，分母为 $2+e$，权重约为 $(0.2119,0.2119,0.5761)$。读出结果约为 $(0.2119,1.1522)$。两个查询各有一个分母，权重逐行归一化。值向量的坐标可以大于 1；输出不是概率分布。

**选读。** 把这两次查询合起来，[逐格算出两行三列的权重表](attention-bridge.md#multiply)，再核对读出。也可以[点选热图中的一行，把权重乘回值向量](attention-visual-lab.md#map)。对照[实验中宽 2 的卷积核](model-visual-lab.md#cnn)和未遮挡的注意力，哪种机制可以让相隔一个词的“不”和“暂停”直接联系起来？

## 四、Python 实验：遮掉一个位置和把值清零，有何不同？

先运行默认值。预测以下三次干预的结果，每次都从默认值出发，只改一处。

1. 把 <code>visible</code> 改为 <code>[True, False, True]</code>。第二个值原本就是零，输出还会变吗？
2. 只把 <code>V</code> 的第三行改成 <code>(0, 4)</code>。权重和输出中哪一项会变？
3. 只把 <code>scale</code> 改为 <code>False</code>。最大权重会变大还是变小？

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day17-editor">改动查询、可见位置或值向量，再核对两行输出</label>
  <textarea id="day17-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import exp, sqrt

Q = [(2, 0, 0, 0), (0, 2, 0, 0)]
K = [(1, 0, 0, 0), (-1, 0, 0, 0), (0, 1, 0, 0)]
V = [(1, 0), (0, 0), (0, 2)]
visible = [True, True, True]
scale = True


def read(q, keys, values, keep):
    if not (len(keys) == len(values) == len(keep) and any(keep)):
        raise ValueError("位置数须一致，每行至少保留一个可见位置")
    if not q or any(len(k) != len(q) for k in keys):
        raise ValueError("查询和每个键必须等长且非空")
    if not values[0] or any(len(v) != len(values[0]) for v in values):
        raise ValueError("每个值向量必须等长且非空")
    divisor = sqrt(len(q)) if scale else 1
    scores = [sum(x * y for x, y in zip(q, k)) / divisor for k in keys]
    peak = max(s for s, ok in zip(scores, keep) if ok)
    # 先减去同一个最大值，避免指数溢出；遮掉的位置不进分母。
    mass = [exp(s - peak) if ok else 0 for s, ok in zip(scores, keep)]
    weights = [m / sum(mass) for m in mass]
    result = [sum(w * x for w, x in zip(weights, col)) for col in zip(*values)]
    return weights, result


for q in Q:
    weights, result = read(q, K, V, visible)
    print("查询", q, "权重", [round(x, 4) for x in weights],
          "读出", [round(x, 4) for x in result])
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

??? note "用第一行检查三次干预"
    遮掉“讲义”后，第一行权重约为 $(0.7311,0,0.2689)$，读出约为 $(0.7311,0.5379)$。原先“讲义”占了一部分权重，现在其余位置重新分配这部分权重。第二次只改值，权重不变，输出第二个坐标变成约 0.9789。第三次取消缩放，点积为 $(2,-2,0)$，最大权重从约 0.6652 增至 0.8668。

## 五、把多次读取写成矩阵

把 $m$ 个查询、$n$ 个键和 $n$ 个值分别按行排成 $Q,K,V$。转置符号 $^\top$ 把行换成列，因而 $QK^\top$ 的第 $i$ 行、第 $j$ 列正好是第 $i$ 个查询与第 $j$ 个键的点积。若不遮挡任何位置：

$$
A=\operatorname{softmax}_{\mathrm{row}}\left(\frac{QK^\top}{\sqrt{d_k}}\right),\qquad Z=AV
$$

程序中，$Q$ 是 $2\times4$，$K$ 是 $3\times4$，$V$ 是 $3\times2$。先得到 $2\times3$ 的权重矩阵，再读出 $2\times2$ 的结果。下一讲会让每个位置轮流充当查询，还要限制每一行能看哪些列。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B"><h4>固定 Q、K、可见位置，只把所有值改成同一个向量 v。不同查询会读出什么？</h4><button type="button" data-option="A">一定得到不同向量</button><button type="button" data-option="B">都得到 v</button><p class="cl-explanation" hidden>每行权重之和为 1，因此加权平均都是 v；权重本身仍可能不同。</p></section>
  <section class="cl-question" data-correct="A"><h4>第一行对“小周”的权重是 0.6652，能否据此报告“他”有 66.52% 的概率指向小周？</h4><button type="button" data-option="A">不能，还没有定义指代预测与校准办法</button><button type="button" data-option="B">能，权重已经归一化</button><p class="cl-explanation" hidden>这里计算的是一次向量读取。没有把人名设为输出类别并验证概率含义。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

## 独立研究练习｜检验“权重最高处就是先行项”

设计 6 对句子，每对保留同一段前文，改变后文动作，使两个候选人分别更合理。先请两名读者在不看模型的条件下独立标出先行项，允许“不能确定”。再写一份不超过 150 字的检验方案，说明模型能看见哪段文字、怎样选层和头、如何处理人名拆成多个词元的情况、同谁比较。

??? note "交卷前核对"
    若要研究后文动作的影响，应让被测表示能看到后文。可事先固定双向模型的一层一头，把同一人名各词元的权重相加，与“最近的人名”基线比较；另报读者分歧与排除数量。即使某头经常选中标注的先行项，也还没证明模型作最终预测时依赖该头。没有模型时只交设计，不虚构结果。

**原典阅读。** [Vaswani 等（2017），第 3.2.1 节](https://arxiv.org/pdf/1706.03762#page=4)给出缩放点积公式。关于注意力能否解释模型决定，可对读 [Jain 与 Wallace（2019）](https://aclanthology.org/N19-1357/) 和 [Wiegreffe 与 Pinter（2019）](https://aclanthology.org/D19-1002/)，先找两篇文章各自要求解释满足什么条件。

[上一讲](16-neural-language-models.md) · [返回模块](modules/module-04.md) · [下一讲](18-transformer.md)

**离线实验：** [Python 源码](assets/labs/17-attention.py)。下载后用本地 Python 3 运行，无需第三方库。
