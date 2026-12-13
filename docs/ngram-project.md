# 综合项目 · 校园通知的语言模型比较

第 8 讲后完成，建议 60–90 分钟。研究问题是，在未见过的校园通知上，前一个词是否能提高对下一个词的预测概率？

## 材料与实验协议

下方程序包含 16 条自拟、预分词的校园通知。每行依次写集合、通知组编号和词序列。以整条通知为划分单位，同一组的近重复通知留在同一集合。训练集估计计数，验证集在 0.1、0.5、1.0 中为每个模型选择加法平滑参数，同分选较小者。测试集用于最终比较。

词表只从训练集构建。频次低于 2 的词和未登录词统一映射为 <code>&lt;UNK&gt;</code>。句首符只用作上下文，句末符计入预测目标。两个模型评估完全相同的目标位置，包括句末。

## 先预测，再手算

先读训练材料，写下一个你预计受前词帮助的位置，以及一个会因计数稀少而变差的位置。选一条验证通知，固定平滑参数为 0.5，用训练计数列出每个位置的两种概率。对 Unigram，分母中的计数是训练目标总数。对 Bigram，它是该上下文在训练中出现的次数。两者都加上平滑参数乘预测词表大小。

$$
\mathrm{PPL}=\exp\left(-\frac{1}{N}\sum_{i=1}^{N}\ln p_i\right)
$$

这里的 $N$ 是计入句末符的预测位置数，$p_i$ 是模型在第 $i$ 个位置给实际目标词的概率。用同一个短句核对两个模型的逐词概率与困惑度。

## 运行对照

先查看验证集各候选的分数，再记录两套选定的参数和测试困惑度。逐词表中，Bigram 概率较高表示该位置损失下降。保留测试集作为最终对照，把额外试验放在验证集上。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
<label for="ngram-project-editor">可编辑的 Python 实验</label>
<textarea id="ngram-project-editor" class="cl-code-editor" data-text-code spellcheck="false">
from collections import Counter
from math import exp, log

# 每行：集合、通知组 ID、已分词的通知。语料为课程自拟。
DATA = """train A 阅览室 周一 开放
train A 阅览室 周二 开放
train B 体育馆 周三 闭馆
train B 体育馆 周四 闭馆
train C 讲座 周五 举行
train D 展览 周六 开幕
train E 阅览室 上午 开放
train F 体育馆 下午 开放
train G 讲座 下午 举行
dev H 阅览室 周日 开放
dev I 展览 上午 举行
test J 体育馆 周六 闭馆
test J 体育馆 周日 闭馆
test K 讲座 上午 举行
test L 校车 周五 停运
test M 阅览室 下午 闭馆"""
splits = {name: [] for name in ("train", "dev", "test")}
groups = {}
for line in DATA.splitlines():
    split, group, *words = line.split()
    if groups.setdefault(group, split) != split:
        raise ValueError("同一通知组跨集合")
    splits[split].append(words)

frequency = Counter(word for row in splits["train"] for word in row)
vocab = {word for word, count in frequency.items() if count &gt;= 2}
vocab.update(("&lt;UNK&gt;", "&lt;/s&gt;"))


def events(rows):
    for row in rows:
        targets = [word if word in vocab else "&lt;UNK&gt;" for word in row]
        targets.append("&lt;/s&gt;")
        yield from zip(["&lt;s&gt;"] + targets[:-1], targets)


training = list(events(splits["train"]))
words = Counter(word for _, word in training)
contexts = Counter(prev for prev, _ in training)
pairs = Counter(training)


def probability(order, alpha, prev, word):
    if order == 1:
        count, total = words[word], len(training)
    else:
        count, total = pairs[prev, word], contexts[prev]
    return (count + alpha) / (total + alpha * len(vocab))


def perplexity(order, alpha, sample):
    losses = [-log(probability(order, alpha, prev, word)) for prev, word in sample]
    return exp(sum(losses) / len(losses))


validation = list(events(splits["dev"]))
test = list(events(splits["test"]))
chosen = {}
for order in (1, 2):
    scores = [(perplexity(order, alpha, validation), alpha)
              for alpha in (0.1, 0.5, 1.0)]
    chosen[order] = min(scores)[1]
    print(f"{order}-gram 验证集 (困惑度, α)：{scores}")

for order, alpha in chosen.items():
    print(f"{order}-gram 测试集困惑度：{perplexity(order, alpha, test):.4f}")

print("上下文｜目标词｜Unigram｜Bigram")
for row in splits["test"]:
    print("原文：", " ".join(row))
    for prev, word in events([row]):
        first = probability(1, chosen[1], prev, word)
        second = probability(2, chosen[2], prev, word)
        print(f"{prev}｜{word}｜{first:.4f}｜{second:.4f}")
</textarea>
<button type="button" class="cl-primary" data-text-run>运行 Python</button>
<pre class="cl-code-output" data-text-output aria-live="polite">运行后查看验证集结果和测试逐词概率。</pre>
</div>

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/projects/ngram_project.py)

## 交付与评分

提交一页报告及可重跑脚本，附一张逐词手算表。报告写清结果依据，并回答换成图书馆借阅说明时，需要收集什么材料才能检验结论。

| 评分项 | 分值 | 达标证据 |
|---|---:|---|
| 假设与手算 | 25 | 提前写出两项预测，逐词概率可核对 |
| 公平比较 | 30 | 组间隔离、训练词表、验证调参、同一测试位置 |
| 误差分析 | 30 | 各找两个改善与变差的位置，用计数解释，某类不足时如实记录 |
| 结论与复现 | 15 | 报告所用参数与分数，说明适用范围和新材料验证方案 |
