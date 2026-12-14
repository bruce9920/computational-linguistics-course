# 第八讲 · 语言模型平滑

**建议 75–90 分钟。** 第七讲用五句训练材料数出 N-gram。本讲继续用同一份语料，看看一个缺失的计数怎样让句子得零分，以及怎样为未见组合分配概率。

## 一、先分辨两种缺失计数

训练句是“我 喝 茶”两次，以及“我 喝 水”“你 喝 水”“你 泡 茶”各一次。句首标记只作上下文，句末标记也要预测。预测词表是“我、你、喝、泡、茶、水、句末标记”这七项。用 $h$ 表示上一个词，$w$ 表示要预测的词，$C(h,w)$ 是连在一起出现的次数，$C(h)$ 是该上下文的总数。

| 情况 | 例子 | 频率估计 |
|---|---|---|
| 上下文已见，组合未见 | 二元模型里的“我 → 泡” | 分母是 3，分子是 0 |
| 上下文未见 | 三元模型里的“我 泡 → 茶” | 分母是 0，条件概率无法估计 |

在第一种情况里，序列概率乘到零，计算平均负对数损失时就会发散。第二种情况要换一个概率估计方法，才有分数可用。还有一种情况是测试词根本没进词表。固定词表上的平滑只重新给已有候选分配概率。若任务需要处理词表外词，可以在训练和测试中约定统一的未知词标记。

## 二、从归一化推导加法平滑

给固定词表中的每个候选都增加 $k$ 个伪计数，其中 $k>0$。$V$ 表示词表大小。一共给 $V$ 项加了计数，所以分母也增加 $kV$，同一个上下文下的概率之和才仍为 1。

$$
P_k(w\mid h)=\frac{C(h,w)+k}{C(h)+kV}
$$

以“我”为上下文时，原来的三次转移都接“喝”。取 $k=1$，先得到新分母 $3+7=10$，再计算每一个目标。

| 接在“我”之后的词 | 原计数 | 加一后的概率 |
|---|---:|---:|
| 喝 | 3 | 4/10 |
| 泡 | 0 | 1/10 |
| 其余五个候选 | 各 0 | 各 1/10 |

七项相加是 1。“我 → 喝”的概率从 1 降为 0.4，为未见组合腾出了概率。在整个上下文都未见时，加法平滑会给各候选 $1/V$。加一法适合用来理解这一过程。语料较小时，它可能把大量概率分给实际罕见的组合。

把 $k$ 改为 0.5，试算“我”后接“喝”与“泡”的概率。

??? note "查看手算答案"
    把 k 改为 0.5，新分母是 3 + 0.5 × 7 = 6.5。“喝”的概率是 3.5/6.5 = 7/13，“泡”的概率是 0.5/6.5 = 1/13。

## 三、用短上下文补充长上下文

即使“我 泡”没有出现，语料里“泡”仍出现过一次，后面是“茶”。**回退**在高阶估计缺少证据时借用低阶估计。正式的回退模型还要控制剩余概率，保证归一化。**线性插值**则按权重混合两种概率。下面把二元估计和一元估计混在一起。

$$
P_{\mathrm{mix}}(w\mid h)=\lambda P_2(w\mid h)+(1-\lambda)P_1(w)
$$

当 $\lambda=0.75$ 时，“泡”的一元频率是 1/20，“我 → 泡”的二元估计为 0，因此混合概率是 0.0125。对训练中未见过的上下文，本课实验直接用一元分布。由于每种参与混合的分布之和为 1，混合后的概率之和也为 1。

## 四、改参数，再评价同一句

先运行默认例子“我 泡 茶”。找到“我 → 泡”这一行，比较频率估计、加法平滑和线性插值。将 <code>k</code> 改成 0.5，观察已见和未见转移的分数各往哪边移动。将 <code>bigram_weight</code> 改成 1，观察未见组合重新得到零概率。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day8-editor">可编辑的 Python 实验</label>
  <textarea id="day8-editor" class="cl-code-editor" data-text-code spellcheck="false">
from collections import Counter
from math import isfinite, log2

training = ["我 喝 茶", "我 喝 茶", "我 喝 水", "你 喝 水", "你 泡 茶"]
test_sentence = "我 泡 茶"
k = 1.0
bigram_weight = 0.75
START, END = "&lt;s&gt;", "&lt;/s&gt;"

if not isfinite(k) or k &lt;= 0:
    raise ValueError("k 必须是有限的正数")
if not 0 &lt;= bigram_weight &lt;= 1:
    raise ValueError("二元权重必须在 0 到 1 之间")

unigrams, histories, bigrams = Counter(), Counter(), Counter()
for sentence in training:
    tokens = [START, *sentence.split(), END]
    for history, word in zip(tokens, tokens[1:]):
        unigrams[word] += 1
        histories[history] += 1
        bigrams[history, word] += 1

vocabulary = set(unigrams)
if not set(test_sentence.split()) &lt;= vocabulary - {END}:
    raise ValueError("请输入训练词表中的词，并用空格标明边界")
token_total = sum(unigrams.values())


def add_k(history, word):
    numerator = bigrams[history, word] + k
    denominator = histories[history] + k * len(vocabulary)
    return numerator / denominator


def interpolate(history, word):
    lower = unigrams[word] / token_total
    if histories[history] == 0:
        return lower
    higher = bigrams[history, word] / histories[history]
    return bigram_weight * higher + (1 - bigram_weight) * lower


def mle(history, word):
    return bigrams[history, word] / histories[history] if histories[history] else None


tokens = [START, *test_sentence.split(), END]
print(f"预测词表大小：{len(vocabulary)}")
for label, score in [("频率估计", mle), ("加法平滑", add_k), ("线性插值", interpolate)]:
    print(f"\n{label}")
    probabilities = []
    for history, word in zip(tokens, tokens[1:]):
        probability = score(history, word)
        probabilities.append(probability)
        value = "未定义" if probability is None else f"{probability:.4f}"
        print(f"  {history} → {word}：{value}")
    if any(value is None for value in probabilities):
        print("  缺少上下文计数，无法计算困惑度")
    elif 0 in probabilities:
        print("  困惑度：无穷大")
    else:
        loss = -sum(log2(value) for value in probabilities) / len(probabilities)
        print(f"  困惑度：{2 ** loss:.4f}")
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

比较困惑度时，评估应使用相同的分词、测试句和句末计分规则。可以在独立的开发集上选 $k$ 或 $\lambda$，最后用留出的测试集评一次。若用同一个句子挑参数和报告结果，得到的分数容易偏乐观。这个实验用一条短句复核计算过程。

**选读。** 若模型遇到零概率位置，能只删去这一项再比较吗？[先固定哪些位置要计分](statistics-bridge.md#denominator)。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A">
    <h4>1. 加一平滑时，分母为什么增加词表大小？</h4>
    <button type="button" data-option="A">每个候选都加了 1 个伪计数</button><button type="button" data-option="B">只有实际出现过的候选才加 1</button>
    <p class="cl-explanation" hidden>分母要把词表里所有新增伪计数都加上。</p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>2. 插值中的二元权重为 1。已见上下文里的未见转移会怎样？</h4>
    <button type="button" data-option="A">得到正概率</button><button type="button" data-option="B">仍是零概率</button>
    <p class="cl-explanation" hidden>一元分布的权重为零，无法给未见转移补上概率。</p>
  </section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/probability/smoothing_lab.py) · [课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/08-language-model-smoothing.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/08-language-model-smoothing.md)

[延伸阅读 · Jurafsky 与 Martin 的 N-gram 章节](https://web.stanford.edu/~jurafsky/slp3/old_dec21/3.pdf) · [上一讲](07-ngram-language-model.md) · [下一讲](09-sequence-labeling.md)

## 课后综合项目

完成[校园通知上的语言模型比较](ngram-project.md)，在同一测试集上比较 Unigram 和 Bigram，并解释逐词预测差异。
