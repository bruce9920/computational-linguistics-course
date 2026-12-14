# 第九讲 · 序列标注模型

**建议 90–110 分钟。** 上两讲预测下一个词，这一讲给已知的每个词分配标签。看到“画 花”，句子可以理解为“画一朵花”，“画”常分析成动词，“花”是名词。两字各自都能在其他语境中承担不同词性。序列标注让模型给各位置的标签及其搭配一起打分。

## 一、认清观测序列和标签序列

输入词称为**观测**，用 $x_1,\ldots,x_T$ 表示。词性是每个位置待确定的**标签**，用 $y_1,\ldots,y_T$ 表示。这个例子只考虑 N（名词）和 V（动词），输入限于“画”和“花”，句长固定。两词各有两种候选，共四条标注路径。真实语料需要更完整的词表和标注规范。

隐马尔可夫模型（HMM）用三张表给路径打分。初始概率是 N 为 0.6、V 为 0.4。下列概率均为教学示例。

| 当前标签 | 下一标签 N | 下一标签 V |
|---|---:|---:|
| N | 0.4 | 0.6 |
| V | 0.8 | 0.2 |

| 当前标签 | 发射“画” | 发射“花” |
|---|---:|---:|
| N | 0.25 | 0.75 |
| V | 0.8 | 0.2 |

**转移**是标签到标签的条件概率。**发射**是在标签给定时观测到词的概率。初始概率和表格各行都分别加到 1。有带词性标签的训练语料时，这三组数可分别从句首标签、相邻标签对、标签与词的共现频数估计。和第七讲一样，分母来自当前条件下的总计数。

## 二、从条件概率到一条路径的分数

一阶 HMM 假定当前位置的标签转移只看上一个标签，当前位置的词只由当前位置的标签发射。于是词序列和标签序列的联合概率可以拆成三个部分。

$$
P(x,y)=P(y_1)P(x_1\mid y_1)
\prod_{t=2}^T P(y_t\mid y_{t-1})P(x_t\mid y_t)
$$

给“画 花”标 V→N 时，四个因子分别是 0.4、0.8、0.8、0.75，相乘为 **0.192**。合上答案，按 N→N、N→V、V→N、V→V 的顺序写出四个乘积。将共享同一末标签的两条路径分成一组，圈出每组较大的一项，再核对下表。

| 路径 | 联合概率 |
|---|---:|
| N→N | 0.045 |
| N→V | 0.018 |
| V→N | 0.192 |
| V→V | 0.0128 |

固定输入“画 花”以后，各路径的联合概率除以同一个观测概率，就得到各自的后验概率。因此求最优标注时，可以直接比较联合概率。若问题是“这个输入本身的概率是多少”，就要把四条联合概率全部相加。

**选读。** 0.192 是联合概率。已知输入后，如何算[最佳路径的后验概率与末字是名词的概率](statistics-bridge.md#denominator)？

## 三、用 Viterbi 保留每个末尾标签的最佳路径

更多词会让枚举路径数量快速增长。Viterbi 在每个位置为**每个末尾标签**保留一个最佳前缀和它的前驱。设 $D_t(j)$ 是第 $t$ 个位置以标签 $j$ 结尾的最佳分数，$a_{ij}$ 是转移概率，$b_j(x_t)$ 是发射概率。

$$
D_t(j)=b_j(x_t)\max_i \bigl[D_{t-1}(i)a_{ij}\bigr]
$$

第一步分别计算“画”标 N 和标 V，得到 0.15 和 0.32。第二步，若末尾标 N，比较从 N 来的 $0.15\times0.4$ 与从 V 来的 $0.32\times0.8$，保留后一项再乘 0.75，得 0.192。若末尾标 V，比较 $0.15\times0.6$ 与 $0.32\times0.2$，保留前一项再乘 0.2，得 0.018。最后选 N，根据前驱回溯得到 V→N。

??? note "先判断：第一格能只留下分数最大的 V 吗？"
    在这组数字里，第二格如果要以 V 结尾，最佳前驱恰好是 N。更长的句子可能接在这个 V 后面，所以中途要按末尾标签分别保存路径。

### 必做｜独立填表并回溯

用同样的概率表分析“花 画”。先枚举四条路径，再独立填下表，给第二步的每个格子记一个前驱。最后从第二步分数最高的标签往回走。

| 位置 | 以 N 结尾的最高分及前驱 | 以 V 结尾的最高分及前驱 |
|---|---|---|
| 花 | 待填 | 待填 |
| 画 | 待填 | 待填 |

??? note "核对计算"
    第一步 N 得 0.45，V 得 0.08。第二步以 N 结尾得 0.045，前驱为 N。以 V 结尾得 0.216，前驱也为 N。由末尾 V 回溯得到 N→V。逐路径相乘的结果依次是 0.045、0.216、0.016、0.0128。

## 四、进阶选学｜线性链 CRF 怎样改变打分方式

线性链条件随机场（CRF）直接给定输入序列，对所有可能的标签序列分配概率。每个位置可以用当前词、邻近词和标签转移等信息生成分数。把这些局部分数加起来得到 $S(x,y)$，转成正权重，再用全部路径权重之和 $Z(x)$ 统一归一化。

$$
P(y\mid x)=\frac{\exp(S(x,y))}{Z(x)},\qquad
Z(x)=\sum_{y'}\exp(S(x,y'))
$$

为了手算对照，先把前面的 HMM 联合概率当作四条路径的基准权重，再让额外的 V→N 特征给每次这种转移乘 2。对应的分数变化是加 $\ln 2$。在两个词的例子里，只有 V→N 的权重从 0.192 变成 0.384，其余三项照旧。四项相加为 **0.4598**，所以 V→N 的条件概率约为 **0.835**。真实 CRF 的特征权重一般从带标注的序列学习。课内用手设参数演示归一化与解码。

在线性链 CRF 中，每个局部因子至多连接两个相邻标签，特征仍可访问输入序列。这让我们可以复用动态规划：求最优路径时保留最大值，求配分函数时汇总所有前驱。长句实现通常用对数空间避免连续相乘下溢，本实验用短句保留手算熟悉的乘法形式。

## 五、运行、改一项、解释输出

必做部分先运行“画 花”，再把输入改为“花 画”，对照 HMM 输出检查自己的路径和分数。进阶部分恢复默认句后，把 <code>crf_feature_factor</code> 设为 1，核对配分函数是否变成四条原始联合概率之和。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day9-editor">可编辑的 Python 实验</label>
  <textarea id="day9-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import isfinite
from operator import itemgetter

# 两个标签与两个词构成封闭的教学词表。参数均为自拟。
labels = ("N", "V")
initial = {"N": 0.6, "V": 0.4}
transition = {
    "N": {"N": 0.4, "V": 0.6},
    "V": {"N": 0.8, "V": 0.2},
}
emission = {
    "N": {"画": 0.25, "花": 0.75},
    "V": {"画": 0.8, "花": 0.2},
}
sentence = "画 花"
crf_feature_factor = 2.0  # 设为 1 时关闭额外的 V→N 特征。
words = sentence.split()
if not isfinite(crf_feature_factor) or crf_feature_factor &lt;= 0:
    raise ValueError("CRF 特征因子必须是有限的正数")

if not words or any(word not in emission["N"] for word in words):
    raise ValueError("请输入由“画”和“花”组成的词序列，词之间用空格")


def decode(words, transitions):
    # 每一步为各末尾标签保留最佳前缀，并记录它的前驱。
    scores = {tag: initial[tag] * emission[tag][words[0]] for tag in labels}
    backpointers = []
    for word in words[1:]:
        next_scores = {}
        predecessors = {}
        for tag in labels:
            previous, best = max(
                ((prev, scores[prev] * transitions[prev][tag]) for prev in labels),
                key=itemgetter(1),
            )
            predecessors[tag] = previous
            next_scores[tag] = best * emission[tag][word]
        scores = next_scores
        backpointers.append(predecessors)

    last = max(scores, key=scores.get)
    best_score = scores[last]
    path = [last]
    for predecessors in reversed(backpointers):
        path.append(predecessors[path[-1]])
    return list(reversed(path)), best_score


def path_sum(words, transitions):
    # 与 Viterbi 的递推相似，用求和汇总进入各标签的所有路径。
    scores = {tag: initial[tag] * emission[tag][words[0]] for tag in labels}
    for word in words[1:]:
        scores = {
            tag: emission[tag][word] * sum(
                scores[prev] * transitions[prev][tag] for prev in labels
            )
            for tag in labels
        }
    return sum(scores.values())


hmm_path, hmm_joint = decode(words, transition)
print("HMM 最优标注：", " ".join(hmm_path))
print(f"HMM 最优路径联合概率：{hmm_joint:.6f}")

# CRF 使用正的局部权重。这里沿用 HMM 的数值以便比较，
# 并给每次 V→N 转移乘以额外因子。各行权重可不等于 1。
crf_weights = {tag: row.copy() for tag, row in transition.items()}
crf_weights["V"]["N"] *= crf_feature_factor

crf_path, crf_weight = decode(words, crf_weights)
partition = path_sum(words, crf_weights)
print("CRF 最优标注：", " ".join(crf_path))
print(f"CRF 配分函数：{partition:.6f}")
print(f"CRF 最优路径条件概率：{crf_weight / partition:.6f}")
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A">
    <h4>1. 已知上一标签是 V，下一标签是 N。应查哪张表？</h4>
    <button type="button" data-option="A">转移概率表</button><button type="button" data-option="B">发射概率表</button>
    <p class="cl-explanation" hidden>转移连接两个标签，发射连接标签与观测词。</p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>2. Viterbi 在每个位置保存哪些路径？</h4>
    <button type="button" data-option="A">只保留全局当前分数最高的一条</button><button type="button" data-option="B">为每个末尾标签保留最佳前缀和前驱</button>
    <p class="cl-explanation" hidden>后续得分依赖末尾标签，因此各标签都需要自己的最佳前缀。</p>
  </section>
  <section class="cl-question" data-correct="A">
    <h4>3. CRF 配分函数汇总哪些路径？</h4>
    <button type="button" data-option="A">固定输入下的全部标签序列</button><button type="button" data-option="B">最优标签序列</button>
    <p class="cl-explanation" hidden>配分函数把所有候选路径的正权重加起来。</p>
  </section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 3</p>
</div>

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/probability/sequence_labeling_lab.py) · [课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/09-sequence-labeling.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/09-sequence-labeling.md)

[延伸阅读 · Lafferty 等人的 CRF 论文](https://www.cs.columbia.edu/~jebara/6772/papers/crf.pdf) · [上一讲](08-language-model-smoothing.md) · [返回模块](modules/module-02.md) · [下一讲](10-morphology.md)
