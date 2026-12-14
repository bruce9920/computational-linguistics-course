# 第十五讲 · 词向量：从共现计数到 Word2Vec

**建议 40–45 分钟。** 用 8 分钟构造训练样本，15 分钟推算概率，12 分钟观察参数更新，最后用 5–10 分钟设计一个检验“相似”的小实验。

“校车明日停运”和“校车明日复运”，只差一个字，乘客的安排却完全不同。若收集一年的通知，“停运”和“复运”周围很可能都有“校车”“线路”“明日”。**两个词的向量很接近，能不能把其中一个换成另一个？** 先记下你的判断。

## 一、给每个词一个可调整的位置

[第十二讲](12-computational-semantics.md)给每个词列了一排共现次数，表头是“甜”“手机”这样的具体词。如果词表有五万个词，用每个词做一列，许多格子会是 0。另一种办法是只保留几十或几百个数，由预测任务来决定怎样调整它们。这样的稠密向量叫作**词嵌入**（word embedding）。

设词表大小为 $V$，每个词用 $d$ 个数表示。输入表 $E$ 有 $V$ 行、$d$ 列。读到词 $w$ 时，按编号查出它的行向量 $e_w$。单独一维通常没有现成的语言学名称。看整个向量在预测中起了什么作用，比猜某一维叫“抽象性”更可靠。

## 二、一句语料能出几道预测题？

自拟句子“读者 借阅 小说”，每次只看中心词左右各一个词，遇到句界停下，不随机缩小窗口。Word2Vec 的两种经典架构用同样的材料，出题方向相反。

<figure class="cl-linguistics-figure"><div class="cl-linguistics-diagram" role="img" aria-label="CBOW 用读者和小说预测借阅；Skip-gram 用借阅分别预测读者和小说"><div class="cl-linguistics-flow"><div><strong>CBOW</strong><span>读者、小说 → 借阅</span></div><div><strong>中心词</strong><span>借阅</span></div><div><strong>Skip-gram</strong><span>借阅 → 读者；借阅 → 小说</span></div></div></div><figcaption>固定同一个中心位置，CBOW 合并两侧信息，Skip-gram 形成两个预测对。</figcaption></figure>

- **连续词袋模型（CBOW）**：用上下文预测中心词。本课对窗口内输入向量取平均。交换左右两个词，平均值不变。
- **Skip-gram**：用中心词预测窗口中的各个邻词。“借阅”会分别配上“读者”和“小说”。这里没有让“读者”先生成“小说”。

**先动笔。** 让三个词依次做中心。把全部 Skip-gram 有向词对写下来。再将半径改为 2，哪些词对是新增的？

??? note "核对方向和句界"
    半径 1 得到 读者→借阅、借阅→读者、借阅→小说、小说→借阅，共四对。半径 2 新增 读者→小说 和 小说→读者。训练事件增多的同时，也纳入了距离更远的关系。每个中心位置只出一道 CBOW 题，所以这里两种半径都得到三道 CBOW 题。

## 三、从点积到预测概率

模型还保留一张**输出表** $U$。每个候选词 $v$ 对应一个向量 $u_v$。用输入表示 $h$ 与之逐维相乘再求和，就得到分数 $s_v$。CBOW 的 $h$ 是上下文平均值；Skip-gram 的 $h$ 是中心词的输入向量。

$$
s_v=u_v\cdot h,\qquad P(v\mid h)=\frac{\exp(s_v)}{\sum_{k=1}^{V}\exp(s_k)}
$$

这个归一化操作称为 **softmax**。指数把负分也变成正权重；除以总和后，所有概率加起来是 1。以下两张表合列展示，数值特意选得便于手算，不是语料训练结果。设 $a=\ln 2$，则 $\exp(a)=2$、$\exp(-a)=1/2$。

| 词 | 输入向量 $e$ | 输出向量 $u$ |
|---|---|---|
| 读者 | (0, 1) | (0, 0) |
| 借阅 | (1, 0) | (0, $a$) |
| 小说 | (2, 1) | ($a$, 0) |
| 归还 | (1, 1) | ($-a$, 0) |

**手算 Skip-gram。** 输入“借阅”，取 $h=(1,0)$。按表中顺序，四个点积为 $0,0,a,-a$；指数权重为 $1,1,2,1/2$，合计 $9/2$。所以“小说”的概率为 $4/9$。分母仍包括“借阅”自己，不能只在句中出现过的两个邻词里选。

**换方向算 CBOW。** 用“读者”和“小说”预测“借阅”。先求 $h$，再写出四个权重。目标词是不是唯一得分最高的词？

??? note "核对 CBOW"
    $h=((0,1)+(2,1))/2=(1,1)$，四个权重为 1、2、2、1/2，合计 11/2。“借阅”与“小说”同得 4/11。随着输入改变，同一张输出表给出的分布也改变了。

## 四、训练到底改了什么？

训练对“借阅→小说”要求提高“小说”的概率。以自然对数记损失 $L=-\ln P(\text{小说}\mid h)$，概率越大，损失越小。为看清变化，先冻结输入表，只更新一次输出表。对每个词，若它是正确目标则 $y_v=1$，否则为 0。学习率 $\eta$ 控制步长。

$$
u_v^{\mathrm{new}}=u_v+\eta\,(y_v-P(v\mid h))\,h
$$

这是针对上面完整 softmax 损失的一步梯度下降。令 $\eta=1$，对目标“小说”，第一维增加 $1-4/9=5/9$；对“读者”，第一维减少 $2/9$。第二维都不变，因为这次 $h$ 的第二维为 0。通常训练会同时更新参与的输入、输出参数，遍历许多窗口。本课只演示一个切面。

??? note "进阶：为什么出现“目标值减概率”？"
    把损失写成 $L=-s_t+\ln\sum_k \exp(s_k)$，其中 $t$ 是正确目标。对 $s_v$ 求导，第一项给出 $-y_v$，第二项给出 $P(v\mid h)$。点积对输出向量的导数为 $h$。沿负梯度走一步就得到上式。实际使用的负采样把任务改成区分真实词对和噪声词对，不直接给出这里的全词表归一化概率。

**选读。** 还不熟悉导数？[先从二分类的损失向前倒推](neural-training-bridge.md#backward)，看看“预测值减目标值”从哪来。

## 五、在线核对：把学习率改成零

先按默认值运行，核对两个预测分布和损失。再把 <code>eta</code> 改成 0，或把目标从“小说”改成另一个真实邻词“读者”。改变目标前，先写下你认为会升高的那一项。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day15-editor">可编辑的 Python 实验 · 只更新一次输出表</label>
  <textarea id="day15-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import exp, log, sqrt

eta, target = 1.0, "小说"
a = log(2)
E = {"读者": (0, 1), "借阅": (1, 0), "小说": (2, 1), "归还": (1, 1)}
U = {"读者": (0, 0), "借阅": (0, a), "小说": (a, 0), "归还": (-a, 0)}

def dot(x, y):
    return sum(i*j for i, j in zip(x, y))

def cosine(x, y):
    norm = sqrt(dot(x, x)*dot(y, y))
    return dot(x, y)/norm if norm else None

def predict(h, table):
    scores = {w: dot(h, u) for w, u in table.items()}
    m = max(scores.values())  # 同减最大值，避免指数溢出
    weights = {w: exp(s-m) for w, s in scores.items()}
    return {w: z/sum(weights.values()) for w, z in weights.items()}

def show(label, p):
    print(label, {w: round(v, 4) for w, v in p.items()})

h = E["借阅"]
context = [(x+y)/2 for x, y in zip(E["读者"], E["小说"])]
p = predict(h, U)
show("Skip-gram", p)
show("CBOW", predict(context, U))
updated = {}
for w, row in U.items():
    delta = eta * (int(w == target) - p[w])
    updated[w] = [u + delta*x for u, x in zip(row, h)]
after = predict(h, updated)
show("更新后的 Skip-gram", after)
print("目标损失（前/后）", round(-log(p[target]), 4), round(-log(after[target]), 4))
print("输入表余弦：借阅与归还", cosine(E["借阅"], E["归还"]))
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

??? note "为什么目标词的概率变了，两个输入词的余弦却没变？"
    预测用的是输入与输出两张表，余弦在这里比较的是输入表的两行。输入表被冻结，因此“借阅”和“归还”的余弦一直是 $1/\sqrt{2}\approx0.7071$。把“小说”的预测概率和这个余弦当成同一个量，会把预测方向与向量相似混在一起。

**拓展实验：** [选做：让输入矩阵和输出矩阵一起训练](skipgram-training.md)。

## 六、独立研究：反义词为什么也可能靠得很近？

假设你想检验“扩大窗口后，同话题词的相似度比近义词提高得更多”。先写下可推翻该假设的结果，再做下面三件事。

1. 预先选取近义、反义、同话题但非近反义三组词对。让另一位标注者先独立分类，记录分歧；控制词频和词性，不凭模型结果挑例子。
2. 固定语料、分词、维度与训练方案，只改窗口半径。每次训练都在自己的空间内计算同一批词对的余弦，再比较各组平均变化；报告缺词及不同随机种子的波动。
3. 另做替换题：“停运”换成“复运”后，通知要求的行动是否改变？比较替换判断与相似度排名不一致的两例。只有手头这四个预设向量时，最多能核对算式，不能检验语料假设。

**交付物**：词对及分组依据、窗口对照表、一个反例。若“借阅”在每句里都查同一行，模型怎样记录前文刚出现的词？下一讲让一个状态随阅读逐步变化。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A"><h4>给定“借阅”，分别预测“读者”和“小说”，是哪种任务？</h4><button type="button" data-option="A">Skip-gram</button><button type="button" data-option="B">CBOW</button><p class="cl-explanation" hidden>中心词作为输入，邻词分别作为目标。</p></section>
  <section class="cl-question" data-correct="B"><h4>输入向量余弦很高，能推出什么？</h4><button type="button" data-option="A">任意句子里都可互换</button><button type="button" data-option="B">在该表示空间中方向接近</button><p class="cl-explanation" hidden>共享语境的词也可能意义相反，互换性需要另测。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[原始论文 · Mikolov 等（2013），CBOW 与 Skip-gram](https://arxiv.org/abs/1301.3781) · [扩展阅读 · 负采样](https://arxiv.org/abs/1310.4546)

[上一讲](14-text-classification.md) · [返回模块](modules/module-04.md) · [下一讲](16-neural-language-models.md)

**离线实验：** [Python 源码](assets/labs/15-word-embeddings.py)。下载后用本地 Python 3 运行，无需第三方库。
