# 第十八讲 · Transformer

**核心课 42 分钟：画结构 10 分钟，手算掩码 12 分钟，运行实验 12 分钟，检查与设计 8 分钟。** 上讲算过一次注意力读取。这一讲把它放回模型，回答两个问题：查询、键、值从哪里来？训练时整句答案已经在手，怎样保证模型预测下一个词时没有偷看它？

## 一、翻译时，模型读哪一边？

把“我 读 书”翻译成“I read books”。为了看清计算，暂把每个空格隔开的单位当作一个词元（token），把这组译文当作给定的训练样例。

原始 Transformer 包含**编码器**（encoder）和**解码器**（decoder）。编码器先给源句每个位置生成一个包含上下文的向量。解码器读取已给出的目标语前缀，也读取这些源句向量，最后对目标词表打分。先不要把它和只使用编码器或只使用解码器的后续模型混为一谈。

<figure class="cl-linguistics-figure"><div class="cl-linguistics-diagram" role="img" aria-label="预测 read 时，编码器提供完整源句，解码器只能读到目标语起点和 I"><div class="cl-linguistics-flow"><div><strong>源句编码</strong><span>我 · 读 · 书</span></div><div><strong>目标语前缀</strong><span>起点 · I</span></div><div><strong>预测下一词</strong><span>参考答案：read</span></div></div></div><figcaption>预测 read 时能看见源句中的“读”，却不能提前读取目标语答案 read。</figcaption></figure>

| 注意力出现在哪里 | 查询来自哪里 | 键和值来自哪里 | 当前行可以看哪里 |
|---|---|---|---|
| 编码器自注意力 | 源句 | 同一源句 | 一般可看全部有效源位置 |
| 解码器因果自注意力 | 已右移的目标序列 | 同一目标序列 | 当前位置及其左边 |
| 解码器交叉注意力 | 解码器当前状态 | 编码器的输出 | 一般可看全部有效源位置 |

**“自”指来源相同，“因果”指可见范围受限。** 自注意力未必是单向的。交叉注意力也不要求源序列与目标序列等长。表中省略了用于排除补齐位置的掩码。

## 二、从一排词元到一层表示

**位置。** 输入先查词嵌入，再注入位置信息。原论文用正弦和余弦函数生成位置编码。设想把“小王 批评 小李”改成“小李 批评 小王”。如果没有任何位置信息或方向限制，纯自注意力对输入重新排序只会相应地重排输出；“批评”所在行看到的是同一组键值对。要表示语序差异，必须给模型可用的顺序线索。

**投影。** 设 $X$ 每一行代表一个位置，三个可学习的矩阵把同一份输入变换成三种表示：

$$
Q=XW_Q,\qquad K=XW_K,\qquad V=XW_V
$$

“来源相同”不等于三个矩阵相等。若改成交叉注意力，就让 $Q$ 用解码器状态投影，$K,V$ 用编码器输出投影。

**多头。** 让不同组的投影矩阵分别执行上一讲的注意力运算，得到 $H_1,\ldots,H_h$。把同一位置各头的结果沿特征维拼接，再投影回模型维度：

$$
H=\operatorname{Concat}(H_1,\ldots,H_h)W_O
$$

例如 3 个位置各用 2 个头，每个头输出 4 个数。拼接结果是 $3\times8$，位置数依然是 3。每个头都能学到不同的匹配方式，但不能仅凭头的编号指定它负责主谓关系或指代。

**残差、归一化与前馈网络。** 以原论文的编码器层为例。注意力负责跨位置读取；前馈网络（FFN）对每一行分别使用同一套参数，把一个位置的特征重新组合。残差连接把子层输入加回输出，层归一化在一个位置的特征维上调整尺度。省去训练时的随机失活，原论文的顺序是：

$$
U=\operatorname{LayerNorm}(X+H),\qquad
Y=\operatorname{LayerNorm}(U+\operatorname{FFN}(U))
$$

现代变体也可能先归一化再运行子层。原始解码器在因果自注意力与前馈网络之间还插入交叉注意力。把这些层叠起来，最后的解码器向量经线性映射和词表上的 softmax，才成为下一词概率分布。这里的 softmax 是在**词表**上归一化，上讲的注意力则是在**可见位置**上归一化。

**选读。** 同一层里哪些数要相加到 1？[把注意力、层归一化和词表概率的计算范围分开](attention-bridge.md#axes)。

## 三、手算：目标序列为什么要右移？

训练时把参考译文错开一位。以预测前三个目标词为例，起点是一个专用符号，这里略去最后预测结束符的一步。

| 查询行 | 本行输入 | 正在预测 | 允许读的目标语输入列 |
|---:|---|---|---|
| 1 | 起点 | I | 1 |
| 2 | I | read | 1、2 |
| 3 | read | books | 1、2、3 |

若只用遮挡未来的规则却不右移，当前位置本身就能暴露正确答案。反过来，若只右移而不遮挡，第二行仍能从第三列读到 read。**右移和掩码缺一不可。**

[在注意力热图中试一次](attention-visual-lab.md#map)：只把未来位置传来的值清零，能排除偷看吗？

给第 $i$ 行第 $j$ 列的注意力分数加上掩码 $M_{ij}$：当 $j\leq i$ 时加 0，当 $j>i$ 时加负无穷。这样，未来位置在取指数后变成零。然后对每一行单独归一化：

$$
A=\operatorname{softmax}_{\mathrm{row}}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)
$$

只算一个头。为便于复核，每个输入位置用一个标量表示，令 $Q=K=V=(1,0,2)^\top$，即三个投影都取恒等变换，$d_k=1$。第二行的查询为 0，三个点积全为 0。

- **无遮挡**：权重为 $(1/3,1/3,1/3)$，读出 $(1+0+2)/3=1$。
- **因果遮挡**：权重为 $(1/2,1/2,0)$，读出 $(1+0)/2=0.5$。

**独立题。** 写出第一行和第三行在因果掩码下的权重与读出结果。如果将第三个输入从 2 改成 5，哪些行的读出允许发生变化？先算再运行。

??? note "核对三行"
    第一行只看见自己，权重为 $(1,0,0)$，读出为 1。第三行的分数为 $(2,0,4)$，分母为 $e^2+1+e^4$，权重约为 $(0.1173,0.0159,0.8668)$，读出约为 1.8509。只改第三个输入时，前两行都不能受影响。第三行可以变化，这里也确实会变。

## 四、Python 实验：让未来变化，检查过去

程序只实现一个标量自注意力头，没有训练参数、位置编码、交叉注意力、残差、前馈网络或词表预测。它能检验掩码，不会翻译句子。先核对默认例子，再把 <code>replacement</code> 改成 <code>-3</code>。最后把 <code>original</code> 改成四个数，观察哪些位置始终不变。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day18-editor">比较有无因果掩码时，末位输入对前面各行的影响</label>
  <textarea id="day18-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import exp, isclose

original = [1, 0, 2]
replacement = 5


def self_attention(x, causal):
    if not x:
        raise ValueError("至少需要一个输入位置")
    result = []
    for i, query in enumerate(x):
        # 只让可见列参加 softmax，再将未来列的权重补为零。
        keys = x[:i + 1] if causal else x
        scores = [query * key for key in keys]
        peak = max(scores)
        mass = [exp(s - peak) for s in scores]
        total = sum(mass)
        weights = [v / total for v in mass] + [0.0] * (len(x) - len(keys))
        assert isclose(sum(weights), 1.0)
        value = sum(w * v for w, v in zip(weights, x))
        result.append(value)
        print(i + 1, "权重", [round(w, 4) for w in weights], "读出", round(value, 4))
    return result


changed = original[:-1] + [replacement]
for causal in (True, False):
    print("因果遮挡" if causal else "无遮挡")
    before = self_attention(original, causal)
    after = self_attention(changed, causal)
    same = all(isclose(a, b) for a, b in zip(before[:-1], after[:-1]))
    print("末位之前的所有读出都不变：", same)
    if causal:
        assert same
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

??? note "怎样读实验结果？"
    默认输入下，第二行无遮挡时从 1 变成 2；有因果掩码时，两次都是 0.5。把第二行的分数全部设成 0 仍会得到均匀权重，所以不能用“把未来位置的分数改为 0”代替遮挡。程序通过直接删去未来列完成归一化，与在相应分数上加负无穷等价。

## 五、训练能并行，生成为什么还得等？

已知整句参考答案时，每一层可以同时计算所有查询行，用掩码限制每行可读的信息。推理时，“I”之后到底取哪个词还没有确定；下一轮所需的前缀取决于这一步的选择。因此标准自回归生成仍需逐步推进。并行计算训练样本中的多个位置，不等于一次决定所有未来词元。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A"><h4>源句有 5 个词元，当前解码器有 3 个查询位置。一个交叉注意力头的权重矩阵有多大？</h4><button type="button" data-option="A">3 行 5 列</button><button type="button" data-option="B">5 行 3 列</button><p class="cl-explanation" hidden>行对应目标侧查询，列对应源侧的键；各行分别归一化。</p></section>
  <section class="cl-question" data-correct="B"><h4>只改目标序列第 4 个输入，标准因果解码器第 3 行的读出应该怎样？假设源句固定且关闭随机失活。</h4><button type="button" data-option="A">必须随之改变</button><button type="button" data-option="B">保持不变</button><p class="cl-explanation" hidden>每层都遮挡未来目标位置，交叉注意力读取的源句也未改变。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

## 独立研究练习｜没有位置编码，还能区分施事和受事吗？

给“小王 批评 小李”和“小李 批评 小王”指定标量：小王为 1，批评为 0，小李为 2。把两句分别传给上面的函数，先关闭因果遮挡。只比较“批评”所在行，说明你的判断依据。再设计一组不同的动词与人物数值，写出对照结果与解释。

??? note "答案和证据边界"
    两次动词行都是对同一组数取平均，读出均为 1。只要没有位置线索或方向限制，交换其他位置的键值对顺序不改变这一行的加权和；即使动词的查询非零，也能验证。开启因果遮挡后，动词只能看到前两个位置，读出分别为 0.5 和 1。这个差别说明可见范围改变了，不能证明模型已经识别了施事。若要检验角色识别，应另设角色标签、独立测试句和预测指标，不能只比较两个向量是否不同。

**课后选做（另计 35 分钟）。** [双头 Transformer 前向实验](transformer-forward.md)：把本讲的掩码接到完整的一层编码器和一层解码器，手算两头怎样拼接，再检验改动未来词会不会影响前面的词表概率。可在浏览器运行或下载源码。

**原典阅读。** 打开 [Vaswani 等（2017）图 1 与第 3 节](https://arxiv.org/pdf/1706.03762#page=3)，沿图中从编码器跨到解码器的箭头，标出哪条路径传输键和值；再找出目标端右移、掩码与最终词表预测的位置。

[上一讲](17-attention.md) · [返回模块](modules/module-04.md) · [下一讲](19-pretrained-language-models.md)

**离线实验：** [Python 源码](assets/labs/18-transformer.py)。下载后用本地 Python 3 运行，无需第三方库。
