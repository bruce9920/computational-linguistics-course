# 第七讲 · 统计语言模型

**建议 75–90 分钟。** 手机输入法看到“我 喝”时，怎样给“茶”和“水”分配概率？这一讲用五句自拟的日常短句训练 N-gram 模型，由词频算到整句概率，再用第六讲的困惑度给预测打分。

## 预备知识｜先认清模型吃进去什么

语料以**句子**为单位，每句切成若干 **token**。本课的“我 喝 茶”有三个 token，“我、喝、茶”；连同句末标记则有四个预测位置。实际应用里，同一文本可以有多种切分方式。这里沿用第四讲的思路，先固定词边界，再做计数。把训练语料里出现过的不同 token 收集起来，就得到这个示例的词表。

| 要区分的量 | 具体问题 | 示例 |
|---|---|---|
| 词次 | 每个词实际出现了几次？ | “我 喝 茶 茶”中“茶”有 2 个词次 |
| N-gram | 连续多少个 token 构成一个计数项？ | “我 喝 茶”有两个二元片段，即“我 喝”和“喝 茶” |
| 上下文 | 为预测下一个词，保留多少历史？ | 二元模型在预测“茶”时保留“喝”这 1 个词 |
| 训练与测试 | 哪些句子用于统计，哪些只用于评分？ | 保持五句计数不变，用新句子检验预测 |

### 先把乘法公式用两次

对三个依序出现的词，先把前两个合成一个事件，再乘上第三个词的条件概率。随后把前两个词的联合概率也拆开。$w_1,w_2,w_3$ 分别表示第一、第二、第三个位置的实际词。

$$
P(w_1,w_2,w_3)=P(w_1)P(w_2\mid w_1)P(w_3\mid w_1,w_2)
$$

这一步是精确的概率恒等式。Bigram 的近似发生在下一步。它用 $P(w_3\mid w_2)$ 近似最后一项，把条件从两个词减为一个词。这样可以用较少的计数来估计概率，代价是较早的词无法直接影响这个预测。

??? note "手算检查：概率 1/2、1/2、1/4 怎样合成序列分数？"
    三项相乘是 1/16。把乘积取负对数是 4 bit，也等于将三个位置的损失 1、1、2 bit 相加。这个例子只计算给出的三个位置。若还评价句末，应额外乘句末概率，并把平均损失的分母加一。

## 一、把整句概率拆成逐词预测

以“我 喝 茶”为例。模型先预测“我”，再在已经出现“我”的条件下预测“喝”，接着预测“茶”。为了让模型也学会句子在哪里结束，把句末符号 <code>&lt;/s&gt;</code> 作为最后一个预测目标。

$$
P(w_1,\ldots,w_T)=\prod_{t=1}^T P(w_t\mid w_1,\ldots,w_{t-1})
$$

这是概率的链式法则。这里 $T$ 包括句末符号。前面的词越多，要查的上下文越长，完全相同的历史就越难在训练语料中找到。**N-gram 模型只保留最近的 $N-1$ 个词作为上下文。** 用“茶”作预测目标，三种模型分别会这样问。

| 模型 | 保留的上下文 | 预测“茶”时计算什么 |
|---|---|---|
| Unigram | 无 | 茶在所有预测目标中所占比例 |
| Bigram | 上一个词 | 给定“喝”，下一个目标是茶的比例 |
| Trigram | 上两个词 | 给定“我 喝”，下一个目标是茶的比例 |

Bigram 在每句开头加一个 <code>&lt;s&gt;</code>，Trigram 加两个，用来预测句首词。句首符号只提供上下文。Unigram 无需句首符号。

## 二、用同一份语料做三种计数

训练语料是“我 喝 茶”两次，以及“我 喝 水”“你 喝 水”“你 泡 茶”各一次。词之间的空格给出了分词边界。按句单独统计，避免跨句拼接 N-gram。

| 目标 | 一元分子与分母 | 二元分子与分母 | 三元分子与分母 |
|---|---|---|---|
| 茶 | “茶”3 次，预测目标共 20 个 | “喝 茶”2 次，“喝”作上下文 4 次 | “我 喝 茶”2 次，“我 喝”作上下文 3 次 |
| 估计概率 | 3/20 | 2/4 | 2/3 |

20 个预测目标来自五句各三个词，再加五个句末符号。二元和三元估计都用同一条规则，分子是“上下文加上目标”出现的次数，分母是“该上下文之后还有一个预测位置”的次数。

$$
P(w\mid h)=\frac{C(h,w)}{C(h)}
$$

其中 $h$ 是保留的历史，$C$ 表示计数。观察二元分母时，可以逐句圈出“喝”：有四句出现“喝”，其中两次后接茶、两次后接水，所以两个条件概率各为 1/2。

??? note "先算一算"
    三元模型给“我 喝 水”的最后一个词多少条件概率？“我 喝”出现三次，后面接“水”一次，因此概率为 1/3。给定同一个上下文，“茶”和“水”的条件概率加起来是 1。

## 三、算整句，再算困惑度

用 Bigram 评分“我 喝 茶”和它的句末符号。句首后接“我”是 3/5，“我”后接“喝”是 3/3，“喝”后接“茶”是 2/4，“茶”后接句末符号是 3/3。四项相乘得到 **0.3**。

$$
\mathrm{PP}=2^{-\frac{1}{T}\sum_{t=1}^T\log_2 p_t}
$$

这里 $p_t$ 是模型给实际出现的第 $t$ 个词或句末符号分配的概率。用四个预测位置计算，困惑度约为 **1.351**。整句概率会随预测位置增加而连乘，困惑度使用每个位置的平均负对数概率。测试模型时，应另外准备测试语料，并保证分词、句末符号和计分位置一致。本节反复使用训练语料中的句子，是为了对照手算。

### 在一条新句子上走完评分

保持五句训练语料不动，用“你 喝 茶”做单句测试。Bigram 的四项分别是 2/5、1/2、2/4、3/3，乘积为 0.1。四个预测位置的平均损失约为 0.830 bit，困惑度约为 1.778。可以在编辑器中修改待评分句，逐项核对。

Trigram 要查给定“你 喝”后出现“茶”的次数。训练里“你 喝”只出现一次，后面接的是“水”，因此这一步是 0/1。这个例子展示了上下文加长后可能出现的数据稀疏。判断哪一阶模型更好，还需要在同一份较大的测试集上累计损失，除以全部预测位置数，再换算为困惑度。

**选读。** 把几句合并评分时，[逐句等权与逐词等权](statistics-bridge.md#denominator)可能给出不同的困惑度。

## 四、用网页 Python 复现

先点“运行 Python”，核对二元模型的四条计数。再把 <code>order</code> 改为 1 或 3，比较“茶”所在位置的概率。最后把 <code>sentence</code> 改为 <code>"我 泡 茶"</code>，观察哪一处先无法得到正概率。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day7-editor">N-gram 词序列评分代码</label>
  <textarea id="day7-editor" class="cl-code-editor" data-text-code spellcheck="false">
from collections import Counter
from math import log2

# 每个空格已经标出一个词的边界。
corpus = [
    "我 喝 茶", "我 喝 茶", "我 喝 水", "你 喝 水", "你 泡 茶",
]
sentence = "我 喝 茶"
order = 2  # 1 = Unigram，2 = Bigram，3 = Trigram
START, END = "&lt;s&gt;", "&lt;/s&gt;"

if order &lt; 1:
    raise ValueError("N 至少为 1")

context_counts, ngram_counts = Counter(), Counter()


def sequence_events(text):
    tokens = [START] * (order - 1) + text.split() + [END]
    for index in range(order - 1, len(tokens)):
        history = tuple(tokens[index - order + 1:index])
        yield history, tokens[index]


for text in corpus:
    for history, word in sequence_events(text):
        context_counts[history] += 1
        ngram_counts[history, word] += 1

probabilities = []
for history, word in sequence_events(sentence):
    prefix = " ".join(history) or "无"
    total = context_counts[history]
    matches = ngram_counts[history, word]
    if total == 0:
        probabilities.append(0.0)
        print(f"上下文 {prefix} 未出现，无法估计 {word} 的条件概率")
    else:
        probabilities.append(matches / total)
        print(f"上下文 {prefix} → {word}：{matches}/{total} = {matches / total:.4f}")

if all(probabilities):
    negative_log = -sum(log2(value) for value in probabilities)
    print(f"序列概率：{2 ** (-negative_log):.6g}")
    print(f"平均损失：{negative_log / len(probabilities):.4f} bit/预测位置")
    print(f"困惑度：{2 ** (negative_log / len(probabilities)):.4f}")
else:
    print("至少一个预测位置无法得到正概率，未平滑模型无法给出有限困惑度。")
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

1. <code>sequence_events</code> 逐个产生“上下文、目标词”对。调高 <code>order</code> 后，对应的上下文会变长。
2. 两个 <code>Counter</code> 分别保存分母和分子。用编辑器逐行打印的计数，可以回到五句语料里核对。
3. “我 泡 茶”的词在词表里都出现过，但训练中没有“我 泡”。二元模型对这个转移给零概率。若上下文本身从未出现，例如三元模型遇到“我 泡”，分母为零，条件概率无法直接由频率估计。两种情况都会阻断这次未平滑评分。下一讲会用平滑处理这些缺失计数。

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/probability/ngram_lab.py)

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A">
    <h4>1. 在 Bigram 模型中，预测“我 喝”之后的词时，用哪个上下文？</h4>
    <button type="button" data-option="A">喝</button><button type="button" data-option="B">我 喝</button>
    <p class="cl-explanation" hidden>Bigram 包含一个上下文词和一个预测词。</p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>2. 在示例 Bigram 中，计算“喝”之后接“水”的条件概率，分母是多少？</h4>
    <button type="button" data-option="A">2</button><button type="button" data-option="B">4</button>
    <p class="cl-explanation" hidden>分母是所有以“喝”为上下文的预测位置数，其中两次接水、两次接茶。</p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>3. 词表里已有“我”和“泡”。未平滑 Bigram 对“我”后接“泡”分配多少概率？</h4>
    <button type="button" data-option="A">1/3</button><button type="button" data-option="B">0</button>
    <p class="cl-explanation" hidden>“我”出现三次，但从来没有接“泡”，所以概率为 0/3。</p>
  </section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 3</p>
</div>

[课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/07-ngram-language-model.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/07-ngram-language-model.md) · [上一讲](06-information-theory.md) · [下一讲](08-language-model-smoothing.md)
