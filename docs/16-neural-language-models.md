# 第十六讲 · 神经网络语言模型：RNN 与 LSTM

**建议 40–45 分钟。** 先花 10 分钟把整句拆成条件概率，用 12 分钟手推三个时刻，再用 13 分钟改动循环和门控参数，最后用 5–10 分钟设计一组对照句。

> 甲：名额 已满 请 ___
>
> 乙：名额 充足 请 ___

只在“候补”和“报名”中选，你倾向于怎样补全？如果模型只看紧挨空格的前一个词，两次输入都是“请”。这一讲要看一个更早的词怎样改变眼前的预测。

## 一、先明确模型在预测什么

[第七讲](07-ngram-language-model.md)里，Bigram 用上一个词近似整段历史。换成神经网络以后，概率的链式法则仍然成立。若把句末符号也作为最后一个目标，整句的概率为：

$$
P(w_1,\ldots,w_T)=\prod_{t=1}^{T}P(w_t\mid w_1,\ldots,w_{t-1})
$$

第一个位置只给句首条件。假设一套语言模型对“名额 已满 请 候补 〈句末〉”依次给正确目标分配了 0.5、0.4、0.8、0.6、0.5 的概率。先算整句概率，再把第四项改成 0.3，其他数值固定，概率变成多少？

??? note "核对连乘，并辨认分母"
    原值为 0.048，修改后为 0.024。若算每个目标的平均负对数损失，应除以 5，句末符号也算一个预测目标。这组自拟数字用于说明链式分解，与下方只比较两个候选的实验相互独立。

训练时，每一步都用已知前缀预测下一个真实词，以这些目标的平均负对数概率作为损失。训练程序沿时间展开计算，把各步的误差信号传回共享参数；预测时则可以把刚选出的词接到前缀后继续生成。

## 二、RNN：同一个词带着不同的历史

循环神经网络（RNN）每读一个词就更新一次**隐藏状态**。$x_t$ 是当前输入向量，$h_{t-1}$ 保存上一步状态。$W_x$ 处理新输入，$W_h$ 处理旧状态，$b$ 是偏置。各时间步复用同一组参数。

$$
h_t=\tanh(W_x x_t+W_h h_{t-1}+b)
$$

双曲正切函数 $\tanh(z)=(e^{2z}-1)/(e^{2z}+1)$，逐维把实数压到 $(-1,1)$。最后用输出层把 $h_t$ 变成每个候选词的分数，再用[第十五讲](15-word-embeddings.md)的 softmax 转成概率。

<figure class="cl-linguistics-figure"><div class="cl-linguistics-diagram" role="img" aria-label="先读名额，更新状态为零；再读已满，状态为零点五；最后读请，状态约零点二四五"><div class="cl-linguistics-flow"><div><strong>名额</strong><span>状态 0</span></div><div><strong>已满</strong><span>状态 0.5</span></div><div><strong>请</strong><span>状态约 0.245 → 预测下一词</span></div></div></div><figcaption>状态在读完当前词之后更新，目标是下一词。图中使用下例的自拟参数。</figcaption></figure>

### 用一个数手推三个时刻

取初始状态 $h_0=0$，输入权重为 1，循环权重为 0.5，偏置为 0。用 $a=(\ln 3)/2$ 表示“已满”，用 $-a$ 表示“充足”，其余输入均为 0。这些设定只为方便观察，正负方向是人为指定的。

| 时刻 | 输入 | 送入双曲正切的数 | 新状态 |
|---|---|---|---|
| 1 | 名额 | 0 | 0 |
| 2 | 已满 | $a$ | $(3-1)/(3+1)=0.5$ |
| 3 | 请 | $0+0.5\times0.5$ | $\tanh(0.25)\approx0.2449$ |

令“候补”的分数为 $h$，“报名”的分数为 $-h$。在这两个候选内，候补的归一化概率是：

$$
P(\mathrm{A}\mid h,\{\mathrm{A},\mathrm{B}\})=\frac{e^h}{e^h+e^{-h}}
$$

“已满”这一版得到约 0.6201。**轮到你算**：换成“充足”后，每一步的状态和候补概率各是多少？如果把循环权重改成 0，读到“请”时会怎样？

??? note "核对状态和概率"
    三步状态分别为 0、−0.5、约 −0.2449，候补的概率约为 0.3799。循环权重为 0 时，读到“请”只剩当前输入 0，两句都得到 0.5。这个二选一概率不能拿来充当整个词表里“候补”的概率。

## 三、把距离拉长，旧线索还能留下多少？

在“请”后插入“各位 读者”。按本课的设定，这两个词都没有直接贡献，状态却要多更新两次。一维递推里，后一步对前一步的局部导数是 $0.5(1-h_t^2)$。它的绝对值至多为 0.5。连续回传 $k$ 步时，单沿这条状态路径的导数绝对值至多为 $0.5^k$。早期输入对后面损失的影响可能很难学到。

这说明了**梯度消失**的一种机制。状态在一个特例中变小和训练时梯度消失是两个不同观测；不能只凭一条输出曲线断言某个训练过程的梯度出问题。换别的参数，循环网络也可能出现梯度爆炸。

**选读。** 状态是 0.2449，为什么回传的局部乘数却约为 0.4700？[把同一条路径正反各算一次](neural-training-bridge.md#recurrence)。另一种共享参数的办法是[让同一个卷积核扫过所有相邻词](model-visual-lab.md#cnn)。

## 四、LSTM：保留多少，写入多少，读出多少？

长短期记忆网络（LSTM）增加记忆状态 $c_t$。在常见的带遗忘门版本中，遗忘门 $f_t$ 控制旧记忆的保留，输入门 $i_t$ 控制候选内容 $g_t$ 的写入，输出门 $o_t$ 控制读出。三个门通常由当前输入和上一步隐藏状态通过可学习的线性变换及 sigmoid 函数计算，取值在 0 和 1 之间。候选内容一般用双曲正切生成。符号 $\odot$ 表示对应位置相乘。

$$
c_t=f_t\odot c_{t-1}+i_t\odot g_t,\qquad h_t=o_t\odot\tanh(c_t)
$$

**手算一步。** 上一步记忆为 0.5，三个门依次为 0.9、0.2、0.8，候选内容为 0.5。先算保留下来的旧记忆，再算写入量。若只把输出门压低，本步记忆会变吗？

??? note "核对写入与读出"
    保留 $0.9\times0.5=0.45$，写入 $0.2\times0.5=0.10$，故新记忆为 0.55，读出约为 $0.8\tanh(0.55)=0.4004$。只改当前输出门不直接改变本步记忆，但会改变传往下一步的隐藏状态。若后面不写入新内容，且遗忘门固定为 0.9，经过两步旧记忆还剩原值的 81%。

## 五、在线实验：分开检验循环和门控

保持原值运行。把 <code>tail</code> 改为 <code>["请", "各位", "读者"]</code>，比较两种前缀的候补概率差距。恢复默认后单独把 <code>recurrent</code> 改成 0。最后单独改变 <code>forget</code>，观察下面的记忆序列；这部分给定门值，没有训练整套 LSTM。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day16-editor">可编辑的 Python 实验 · 前文线索与门控记忆</label>
  <textarea id="day16-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import exp, log, tanh, prod

tail = ["请"]
recurrent = 0.5
forget, write, read, candidate = 0.9, 0.2, 0.8, 0.5
a = log(3)/2
inputs = {"名额": 0, "已满": a, "充足": -a, "请": 0, "各位": 0, "读者": 0}
print("链式连乘", round(prod([0.5, 0.4, 0.8, 0.6, 0.5]), 4))

def run(prefix):
    h = 0.0
    states = []
    for word in prefix:
        h = tanh(inputs[word] + recurrent*h)
        states.append(round(h, 4))
    p = exp(h)/(exp(h)+exp(-h))
    print(" ".join(prefix), states, "候补概率", round(p, 4))
    return p

full = run(["名额", "已满"] + tail)
openings = run(["名额", "充足"] + tail)
print("候补概率差（已满减充足）", round(full - openings, 4))

if not all(0 &lt;= gate &lt;= 1 for gate in (forget, write, read)):
    raise ValueError("门值仅取 0 到 1")
memory = forget*0.5 + write*candidate
print("门控一步：记忆、读出", round(memory, 4), round(read*tanh(memory), 4))
for step in range(1, 4):
    memory = forget*memory  # 后三步令候选内容为 0
    print("停止写入后的步数", step, "记忆", round(memory, 5))
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

??? note "核对两次干预"
    “请”后增加两个零输入，已满版候补概率约从 0.6201 降到 0.5304；两种前缀的概率差由约 0.2401 缩小到 0.0608。把循环权重改为 0，两句在“请”之后就无差异。门控例子是另一项计算，不能据此给 RNN 与 LSTM 排名。

**拓展实验：** [选做：亲自训练 RNN 与 LSTM，核对梯度](recurrent-training.md)。

## 六、独立研究：只测距离，还是也换了措辞？

拟检验“当状态线索离目标更远时，模型对两种续写的区分变弱”。做一张四列实验表：成对前缀、插入词数、候选概率差、是否选对。用同一组“已满／充足”分别搭配短、中、长三种后缀，保持候选词与分词一致。

- **对照**：用只看前一词的 Bigram 作基线；长短版都以同一个词收尾，例如“请／敬 请／现 敬 请”。先独立检查句子是否自然；若措辞改变了语气，要注明这一点。上述编辑器只接受输入表内的词，添加新词时先明确它的数值。
- **反证**：写下什么结果会削弱假设。若概率差缩小但始终选对，准确率这一项能发现变化吗？
- **证据边界**：本讲的数值由参数构造。若要讨论真实语言模型，须另取未用于选参数的模板，控制词频、分词长度和语境合理性，报告多个句对的结果与例外。

**交付物**：三组以上配对结果、一句限定范围的结论、一个仍可能混杂的因素。若不想把全部前文挤进最后一个状态，能否在预测时直接回看相关位置？下一讲从这个问题进入注意力机制。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B"><h4>读完“请”后，为什么两句的状态可能不同？</h4><button type="button" data-option="A">“请”的查表向量必定不同</button><button type="button" data-option="B">上一步的隐藏状态不同</button><p class="cl-explanation" hidden>输入向量相同，循环项仍能携带不同的历史。</p></section>
  <section class="cl-question" data-correct="A"><h4>不再写入新内容，遗忘门连续两步都为 0.8，原记忆还剩多少？</h4><button type="button" data-option="A">64%</button><button type="button" data-option="B">80%</button><p class="cl-explanation" hidden>两次保留系数相乘，0.8 × 0.8 = 0.64。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[原始论文 · 循环神经网络语言模型](https://www.isca-archive.org/interspeech_2010/mikolov10_interspeech.html) · [LSTM（1997）](https://pubmed.ncbi.nlm.nih.gov/9377276/) · [遗忘门（2000）](https://pubmed.ncbi.nlm.nih.gov/11032042/)

[上一讲](15-word-embeddings.md) · [返回模块](modules/module-04.md) · [下一讲](17-attention.md)

**离线实验：** [Python 源码](assets/labs/16-neural-language-models.py)。下载后用本地 Python 3 运行，无需第三方库。
