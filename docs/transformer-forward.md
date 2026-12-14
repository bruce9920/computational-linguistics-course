# 第十八讲拓展 · 双头 Transformer 前向实验

**选做 35 分钟：追踪矩阵 8 分钟，手算一行 8 分钟，做对照 12 分钟，独立检验 7 分钟。** [第十八讲](18-transformer.md)只算了一个头。现在把注意力接到词表预测：如果改动未来的输入，经过残差连接、交叉注意力和前馈网络，前面位置的预测还能保持不变吗？

## 一、先找出不能变的那一行

> 源句：小王 送 小李 书<br>
> 参考译文：Wang gave Li a book

只计算译文开头的三步。把输入和预测对象错开一位，在纸上圈出每行能看到的**目标侧**输入。再问一次：每行能看到几个**源侧**词？

| 查询行 | 本行输入 | 参考的下一词 | 改掉第 3 个输入 gave，本行的预测分布能变吗？ |
|---:|---|---|---|
| 1 | 起点 | Wang | ？ |
| 2 | Wang | gave | ？ |
| 3 | gave | Li | ？ |

每行都能读取源句的全部 4 个词。把 `gave` 改为 `lent`，只是为了追踪信息能往哪儿流，不要求新旧前缀都与原文相符。特别留意第 2 行：它要给 `gave` 打分，`gave` 却已出现在下一行输入里。

## 二、从四个数走到七个概率

这次只搭一层编码器和一层解码器。每个位置用 4 个数表示；每个注意力子层有两个头，每头的查询、键、值各有 2 个数。下表按**位置数 × 特征数**读向量表；权重表则按**查询位置数 × 可读序列的总长度**读，包括被遮挡而填零的列。

| 程序中的名字 | 查询 $Q$ | 键 $K$、值 $V$ 各自 | 权重 $A$ | 读出 $H=AV$ |
|---|---|---|---|---|
| `enc` 源句自注意力，每头 | 4 × 2 | 4 × 2 | 4 × 4 | 4 × 2 |
| `dec` 目标侧因果自注意力，每头 | 3 × 2 | 3 × 2 | 3 × 3 | 3 × 2 |
| `cross` 交叉注意力，每头 | 3 × 2 | 4 × 2 | 3 × 4 | 3 × 2 |

沿 `forward` 函数从上往下追踪。每次经过 `attention` 或 `ffn`，都要做一次残差相加和层归一化。

1. **词元与位置。** `inputs` 取词向量，乘以 $\sqrt{4}$，再加位置向量。把原论文的正弦位置编码代入 4 维，位置 $p$ 从 0 数起，四个坐标依次为 $\sin p,\cos p,\sin(p/100),\cos(p/100)$。起点的位置向量是 $(0,1,0,1)$。
2. **两个头。** 每头用三张不同的 $4\times2$ 参数表投影出 $Q,K,V$。每行先按[第十七讲](17-attention.md)的规则计算权重，再用权重读取值。两个头的同一行拼成 4 个数，经 $4\times4$ 的 $W_O$ 投影，得到 `.out`。拼接不会增加位置数。
3. **残差和层归一化。** 在 `add_norm` 中，把子层输入与 `.out` 对应相加为 `.sum`。只取这一行的 4 个数算均值 $\mu$ 与方差 $\sigma^2$，逐个坐标算 $(x-\mu)/\sqrt{\sigma^2+10^{-5}}$，得到 `.norm`。如果把整句所有行一起拿来算均值，未来信息就可能绕开掩码。
4. **前馈网络。** `ffn` 对每个位置先做 $4\to8$ 的映射，把负值置零（ReLU），再映射回 4 维。还原为 4 维才能和输入逐项相加。编码器和解码器分别有自己的参数。
5. **词表预测。** 最后把解码器的 3 行各自映射到 7 个候选词的分数 `logits`，逐行做 softmax 得到 `prob`。第 2 行里 `gave` 的概率和这行交叉注意力里“送”的权重，分母分别包含哪些项？

??? note "核对两次归一化"
    交叉注意力的分母对源句 4 个位置求和；词表概率的分母对 7 个候选词求和。交叉注意力用目标侧状态产生查询，源句编码结果产生键和值。读取完源句，还要经过输出投影、残差与归一化、前馈网络及其残差与归一化，最后才给候选词打分。

## 三、手算第 2 行：从两个头到一次投影

先算解码器自注意力第 1 头的第 2 行。下面是程序默认参数算出的中间值，显示时做了舍入。第 2 行查询是 $(-1.110537,0.962423)$。

| 输入列 | 键 | 值 | 点积除以 $\sqrt{2}$ |
|---|---|---|---:|
| 起点 | (−0.840964, −0.600627) | (0.437342, −0.892681) | 0.251634 |
| Wang | (−0.416598, 0.679661) | (1.059671, −1.142647) | 0.789674 |
| gave | (−0.139674, 0.176689) | (0.738357, −0.483839) | 0.229925 |

先划掉不可见列。第一列的权重为：

$$
a_1=\frac{1}{1+\exp(0.789674-0.251634)}\approx0.368644
$$

**接着算。** 用余下的权重算出第 1 头的读出。第 2 头在这一行的读出是 $(-0.493959,1.172799)$，请写出拼接结果。如果 $W_O$ 的第一列为 $(-0.406478,0.029656,0.176713,0.435516)$，投影后的第一个数是多少？

??? note "从读出核到残差"
    权重为 $(0.368644,0.631356,0)$。第 1 头的第一个坐标为 $0.368644\times0.437342+0.631356\times1.059671\approx0.830253$；第二个约为 $-1.050499$。

    拼接为 $(0.830253,-1.050499,-0.493959,1.172799)$。与给出的列做点积，得约 $0.054851$。再加上本行输入的第一个数 $0.273663$，得约 $0.328514$。用未舍入数计算时程序显示 `0.328515`。这时还没做层归一化。

## 四、运行并检查每一步

可直接在下方运行，也可[下载同一份 Python 源码](assets/labs/transformer-forward.py){ download="transformer-forward.py" }，在保存文件的目录运行 `python transformer-forward.py`。只用 Python 3 标准库，不需要显卡或模型文件。

**第一次不用改代码。** 读完形状和最后四行，再改开头的 `WATCH`，每次只查一张表：

| 要查什么 | `WATCH` 可填的字符串 |
|---|---|
| 手算的权重与两个头的读出 | `"dec.1.A"`、`"dec.1.H"`、`"dec.2.H"` |
| 拼接、投影、残差、归一化 | `"dec.concat"`、`"dec.out"`、`"dec.sum"`、`"dec.norm"` |
| 交叉注意力第 2 头的来源与读出 | `"cross.2.Q"`、`"cross.2.K"`、`"cross.2.V"`、`"cross.2.A"`、`"cross.2.H"` |
| 前馈网络与词表分布 | `"dec_ff.relu"`、`"dec_ff.norm"`、`"logits"`、`"prob"` |

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="transformer-forward-editor">双头前向计算：改动一个词，比较每个位置的词表分布</label>
  <textarea id="transformer-forward-editor" class="cl-code-editor" data-text-code spellcheck="false">
"""第十八讲拓展：一个编码器层、一个解码器层，演示前向计算，不训练。"""
from math import cos, exp, sin, sqrt
from random import Random

# 每次只改一个设置，重新运行。也可以把 WATCH 换成 "cross.2.A" 或 "dec_ff.norm"。
FUTURE = "lent"             # 用它替换解码器输入的第 3 项 gave
SOURCE_POSITION = True      # 只控制源句的位置编码
WATCH = "dec.1.A"           # 要查看的中间矩阵

SOURCE = ("小王", "送", "小李", "书")
TARGET = ("起点", "Wang", "gave")
VOCAB = ("Wang", "gave", "Li", "a", "book", "lent", "flowers")
D, HEADS, WIDTH = 4, 2, 2

# 权重只生成一次；同一脚本内的所有对照共用同一套参数。
rng = Random(18)


def matrix(n, m):
    return [[rng.random() - 0.5 for _ in range(m)] for _ in range(n)]


def attention_params():
    # 每头各有自己的 W_Q、W_K、W_V；两个头共用一次输出投影。
    heads = [(matrix(D, WIDTH), matrix(D, WIDTH), matrix(D, WIDTH))
             for _ in range(HEADS)]
    return heads, matrix(HEADS * WIDTH, D)


tokens = SOURCE + ("花", "起点") + VOCAB
EMBED = dict(zip(tokens, matrix(len(tokens), D)))
ENC, DEC, CROSS = attention_params(), attention_params(), attention_params()
ENC_FF = matrix(D, 8), matrix(8, D)
DEC_FF = matrix(D, 8), matrix(8, D)
OUT = matrix(D, len(VOCAB))


def shape(x):
    return len(x), len(x[0])


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def mm(a, b):
    assert len(a[0]) == len(b)
    cols = list(zip(*b))
    return [[dot(row, col) for col in cols] for row in a]


def softmax(scores):
    peak = max(scores)
    mass = [exp(s - peak) for s in scores]
    total = sum(mass)
    return [v / total for v in mass]


def inputs(words, positions=True):
    if not words:
        raise ValueError("输入序列不能为空")
    rows = []
    for p, word in enumerate(words):
        if word not in EMBED:
            raise ValueError("词表外的输入：" + str(word))
        pe = [sin(p), cos(p), sin(p / 100), cos(p / 100)] if positions else [0] * D
        rows.append([sqrt(D) * x + y for x, y in zip(EMBED[word], pe)])
    return rows


def add_norm(x, update, name, log):
    # Post-LN：先加残差，再在每一行内部计算均值与方差。
    assert shape(x) == shape(update)
    residual = [[a + b for a, b in zip(u, v)] for u, v in zip(x, update)]
    result = []
    for row in residual:
        mean = sum(row) / D
        var = sum((v - mean) ** 2 for v in row) / D
        result.append([(v - mean) / sqrt(var + 1e-5) for v in row])
    log[name + ".sum"] = residual
    log[name + ".norm"] = result
    return result


def attention(x, memory, params, name, log, causal=False):
    heads, wo = params
    outputs = []
    for h, (wq, wk, wv) in enumerate(heads, 1):
        prefix = f"{name}.{h}."
        q, k, v = mm(x, wq), mm(memory, wk), mm(memory, wv)
        log[prefix + "Q"], log[prefix + "K"], log[prefix + "V"] = q, k, v
        weights = []
        for i, query in enumerate(q):
            # 可见部分先归一化，再给未来列补零；不把分数 0 当作掩码。
            visible = k[:i + 1] if causal else k
            scores = [dot(query, key) / sqrt(WIDTH) for key in visible]
            row = softmax(scores) + [0.0] * (len(k) - len(visible))
            assert abs(sum(row) - 1) &lt; 1e-12
            weights.append(row)
        head = mm(weights, v)
        log[prefix + "A"], log[prefix + "H"] = weights, head
        outputs.append(head)
    # 按行拼接两头，列表的 + 连接元素，不做对应坐标相加。
    joined = [left + right for left, right in zip(*outputs)]
    update = mm(joined, wo)
    log[name + ".concat"], log[name + ".out"] = joined, update
    return add_norm(x, update, name, log)


def ffn(x, params, name, log):
    w1, w2 = params
    hidden = [[max(0, v) for v in row] for row in mm(x, w1)]
    update = mm(hidden, w2)
    log[name + ".relu"], log[name + ".out"] = hidden, update
    return add_norm(x, update, name, log)


def forward(source=SOURCE, target=TARGET, *, causal=True, source_position=True):
    log = {}
    src = log["src"] = inputs(source, source_position)
    tgt = log["tgt"] = inputs(target)
    enc = attention(src, src, ENC, "enc", log)
    memory = ffn(enc, ENC_FF, "enc_ff", log)
    dec = attention(tgt, tgt, DEC, "dec", log, causal)
    cross = attention(dec, memory, CROSS, "cross", log)
    final = ffn(cross, DEC_FF, "dec_ff", log)
    log["logits"] = mm(final, OUT)
    log["prob"] = [softmax(row) for row in log["logits"]]
    return log


def delta(a, b):
    """每行最大的逐坐标绝对差，计算前不舍入。"""
    assert shape(a) == shape(b)
    return [max(abs(x - y) for x, y in zip(u, v)) for u, v in zip(a, b)]


def show(row):
    return " ".join(f"{x:.6f}" for x in row)


def demo():
    def run(source=SOURCE, target=TARGET, causal=True):
        return forward(source, target, causal=causal, source_position=SOURCE_POSITION)

    a = run()
    for block in ("enc", "dec", "cross"):
        shapes = [shape(a[block + ".1." + s]) for s in ("Q", "K", "V", "A", "H")]
        print(block, "每头 Q K V A H", *shapes)
        print("  拼接、投影、残差、归一化",
              *(shape(a[block + "." + s]) for s in ("concat", "out", "sum", "norm")))
    for block in ("enc_ff", "dec_ff"):
        print(block, "ReLU、投影、残差、归一化",
              *(shape(a[block + "." + s]) for s in ("relu", "out", "sum", "norm")))
    if WATCH not in a:
        raise ValueError("可选的 WATCH：" + ", ".join(a))
    print(WATCH, shape(a[WATCH]))
    for row in a[WATCH]:
        print(show(row))
    print("词表概率矩阵", shape(a["prob"]), "第 2 行，列顺序：", *VOCAB)
    print(show(a["prob"][1]))

    changed = TARGET[:2] + (FUTURE,)
    b = run(target=changed)
    masked = delta(a["prob"], b["prob"])
    assert max(masked[:2]) &lt; 1e-12
    assert max(delta(a["prob"][:2], run(target=TARGET[:2])["prob"])) &lt; 1e-12
    unmasked = delta(run(causal=False)["prob"], run(target=changed, causal=False)["prob"])
    swap = run(source=("小李", "送", "小王", "书"))
    replace = run(source=("小王", "送", "小李", "花"))
    print("各行词表概率的最大绝对差：")
    print("改未来，有掩码", show(masked))
    print("改未来，无遮挡", show(unmasked))
    print("交换两个人名  ", show(delta(a["prob"], swap["prob"])))
    print("只把书换成花  ", show(delta(a["prob"], replace["prob"])))


if __name__ == "__main__":
    demo()
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

程序逐行比较两次预测。每个候选词有一个概率差，取这 7 个差值中绝对值最大的一个作为本行的变化量。先用未舍入的数比较，最后才显示六位小数。默认情况下，程序还会断言：替换或直接截去第 3 个目标输入，前两行的分布均不应改变，容差为 $10^{-12}$。

## 五、用对照区分“看不到”和“碰巧没变”

**对照 A：目标侧。** `FUTURE` 保持 `"lent"`。比较“改未来，有掩码”和“改未来，无遮挡”。为什么两种情况下第 3 行的差值相同？再把 `FUTURE` 改为 `"gave"`，确认没有真正改动输入时两组差值都为零。

??? note "核对目标侧"
    有掩码时三行的最大绝对差约为 `0、0、0.088311`；无遮挡时为 `0.018320、0.027048、0.088311`。最后一行在两种条件下都能读到三列。这里仅有一层解码器自注意力，随后不再混合不同目标行；多层解码器若移除各层掩码，早先各行的变化还可传到最后一行。

    原因可以沿计算路径核对：前两行的查询和可见键值没变，源句也没变。交叉注意力不读其他目标行，层归一化和前馈网络均逐行执行。这样才能解释为什么前两行保持不变。单看一次打印出的零，还要排除输入没改、输出舍入或模型恰好不敏感等可能。

**对照 B：源侧。** 恢复 `FUTURE = "lent"`。保持目标输入不变，分别在 `SOURCE_POSITION = True` 和 `False` 下比较最后两项。第一项交换“小王”和“小李”，第二项把“书”换成“花”。哪一项保留了源词集合及每个词的出现次数？

??? note "核对源侧"
    只看第 2 行：有源位置编码，交换人名的最大绝对差约为 `0.000940`，换物品约为 `0.000983`；无源位置编码，两者分别约为 `0` 和 `0.003528`。

    关闭源位置编码后，交换两个人名只会把编码器输出的对应行一起交换。对同一目标查询，交叉注意力的权重与值同步换位，加权和不变（浮点误差除外）。换物品则改变了输入的内容。这个对照能说明程序仍在读源句；有位置编码时人名互换引起的差异，不能证明模型理解谁送给谁。

## 六、独立检验：改第二个输入

在纸上预测：只把目标输入第 2 项 `Wang` 改成 `Li`，哪些行**必须**不变？哪些行**允许**改变？然后把下面三行加到编辑器末尾，顶格书写。这里的 `forward` 默认开启因果掩码和源位置编码。

```python
before = forward()
after = forward(target=("起点", "Li", "gave"))
print(show(delta(before["prob"], after["prob"])))
```

交一张三行记录表，分别写出预测、实测差值和理由。再选一个中间矩阵，说明它能否帮助你判断变化从哪一步开始。

??? note "核对独立检验"
    运行结果约为 `0.000000 0.225415 0.039886`。第 1 行不能读第 2 列；第 2 行的输入自身变化；第 3 行可以读到已改变的第 2 列。后两项允许改变，数值大小并非架构所规定。可以比较 `before["tgt"]` 和 `after["tgt"]`，再比较 `"dec.norm"`，检查变化怎样从一个输入位置传到另一行。

**实验边界。** 词向量和各层矩阵均用固定种子初始化，没有训练。本实验省去偏置、随机失活和补齐位置，层归一化的缩放固定为 1、平移为 0，输出投影与词嵌入不共享参数。它检验的是信息路径，不能用预测概率评价译文，更不能从两个头的差异推出各自的语言学分工。对照 [Vaswani 等（2017）图 1 和第 3.1–3.5 节](https://arxiv.org/pdf/1706.03762#page=3)，标出本实验保留和简化的部分。

[返回第十八讲](18-transformer.md) · [下一讲：预训练语言模型](19-pretrained-language-models.md)
