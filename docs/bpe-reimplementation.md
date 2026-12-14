# 论文方法复现 · BPE 怎样切开没见过的词？

**第 22–23 讲之间的选做实验 · 25 分钟。** 同一页论文上，算法框和示意图各给了一份词表。如果你照着算法框写程序，再拿示意图检查，可能会冤枉一段完全正确的代码。先找出两份词表的差别，再动手重写核心步骤。

## 一、先确认要复现的对象

打开 Sennrich、Haddow 与 Birch（2016）[第 3.2 节，第 1718 页](https://aclanthology.org/P16-1162.pdf#page=4)。第 22 讲为了让大家先学会数相邻对，暂时省略了词尾符。这里把它加回来。用 <code>&lt;/w&gt;</code> 表示词尾，图里写成一个点。

| 对照位置 | 训练材料 | 本实验要核对什么 |
|---|---|---|
| Algorithm 1 | low × 5、lower × 2、newest × 6、widest × 3 | 独立统计词内相邻对，学出 10 条合并规则 |
| Figure 1 | low、lowest、newer、wider | 直接使用图中展示的 4 条规则，检查对 lower 的切分 |

**先判断：lower 在哪个例子里是未见词？** 算法框里有 lower，图中的训练词表却没有。图中也没列出各词频次，不能假设它们等频，由此反推论文的十轮输出。本页只重实现分词算法；没有重新训练神经翻译系统，也没有复算翻译质量。

## 二、手算并列的第一轮

论文把压缩算法 BPE 用于子词切分。起点是字符与词尾符；一次合并后的新符号可继续参加下一轮。每一轮都要对**当前**符号序列重新计数。词频为 6 的词里若某对出现两次，就贡献 12。不同词之间没有相邻对。

1. 把 newest 和 widest 分别写成字符序列，补上词尾符。哪三对都得 9 次？
2. 对照 low 和 lower，计算 <code>l + o</code> 的次数。是先把它们合并，还是先处理上一步的并列对？
3. 固定规则：按算法框列词顺序，每个词从左往右找，在并列最高频的对中取**最先遇到的那一对**。手写前两轮的赢家和新序列，再打开答案。

??? note "为什么第一轮不能同时把三对都合并？"
    <code>e + s</code>、<code>s + t</code>、<code>t + &lt;/w&gt;</code> 各有 6 + 3 = 9 次，<code>l + o</code> 有 5 + 2 = 7 次。按本页约定，第一轮合并 e、s 后，newest 变成 <code>n e w es t &lt;/w&gt;</code>，原来的 s 已经不能再单独参加合并。第二轮选择 <code>es + t</code>，仍为 9 次。论文没有把并列顺序当作理论结果；这里固定输入顺序和并列约定，方便逐轮复核。

## 三、按顺序学习，再把规则用到新词上

程序分开做两件事：<code>learn</code> 只看训练词频；<code>encode</code> 只按学好的顺序应用规则，不拿测试词重算频次。第一次保持 10 轮，第二次只把 <code>steps</code> 改成 4。先预测哪个词的切分会变，哪一行输出应当保持不变。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
<label for="paper-bpe-editor">可编辑实验：比较规则学习和固定规则回放</label>
<textarea id="paper-bpe-editor" class="cl-code-editor" data-text-code spellcheck="false">
"""Reimplement the word-internal merges of Sennrich et al. (2016), Algorithm 1."""
from collections import Counter

END = "&lt;/w&gt;"
# 论文 Algorithm 1 的四个词及其频数。保留原顺序，便于复查并列。
TRAIN = [("low", 5), ("lower", 2), ("newest", 6), ("widest", 3)]
# Figure 1 的四步演示。把图中的词尾点号写成与上面相同的标记。
FIGURE_RULES = [("r", END), ("l", "o"), ("lo", "w"), ("e", "r" + END)]


def symbols(word):
    if not isinstance(word, str) or not word or any(ch.isspace() for ch in word) or END in word:
        raise ValueError("请输入单个词，不含空白或预留的词尾标记")
    return tuple(word) + (END,)


def merge(seq, pair):
    # 同一位置不能用两次：a a a 中的两对可计数，但只合并左侧一对。
    out = []
    i = 0
    while i &lt; len(seq):
        if seq[i:i+2] == pair:
            out.append(pair[0] + pair[1])
            i += 2
        else:
            out.append(seq[i])
            i += 1
    return tuple(out)


def learn(rows, steps):
    if type(steps) is not int or steps &lt; 0:
        raise ValueError("合并轮数应为非负整数")
    words = []
    for word, freq in rows:
        if type(freq) is not int or freq &lt; 1:
            raise ValueError("词频应为正整数")
        words.append((symbols(word), freq))
    if not words:
        raise ValueError("需要至少一个训练词")
    history = []
    for _ in range(steps):
        counts = Counter()
        for seq, freq in words:
            for pair in zip(seq, seq[1:]):
                counts[pair] += freq
        if not counts:
            break
        # 并列取首次出现者：按词表行序，每行从左向右扫描。
        best = max(counts, key=counts.get)
        history.append((best, counts[best]))
        words = [(merge(seq, best), freq) for seq, freq in words]
    return history


def encode(word, rules):
    seq = symbols(word)
    for pair in rules:
        seq = merge(seq, pair)
    return seq


if __name__ == "__main__":
    steps = 10
    history = learn(TRAIN, steps)
    for n, ((left, right), count) in enumerate(history, 1):
        print(f"{n:02d}  {left} + {right} → {left}{right}  计数 {count}")
    rules = [pair for pair, count in history]
    for word in ("lowest", "lower"):
        print("算法 1 训练规则", word, "→", " / ".join(encode(word, rules)))
    print("图 1 给定规则 lower →", " / ".join(encode("lower", FIGURE_RULES)))
</textarea>
<button type="button" class="cl-primary" data-text-run>运行 Python</button>
<pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

[离线下载：BPE 方法重实现](assets/labs/bpe-reimplementation.py) · Python 3.8 及以上，无第三方依赖。

??? note "逐轮复核与两个测试词"
    前三轮依次得到 <code>es</code>、<code>est</code>、<code>est&lt;/w&gt;</code>，频数均为 9。第四、五轮得到 <code>lo</code> 和 <code>low</code>，各 7 次。接着依次得到 <code>ne</code>、<code>new</code>、<code>newest&lt;/w&gt;</code>（各 6 次）、<code>low&lt;/w&gt;</code>（5 次）、<code>wi</code>（3 次）。

    使用这十条规则，训练中没有的 lowest 可切成 <code>low / est&lt;/w&gt;</code>，训练中出现过的 lower 仍为 <code>low / e / r / &lt;/w&gt;</code>。只学四轮时，前一个片段 low 会分成 lo 和 w。Figure 1 的四条规则从未随轮数改变，回放结果一直是 <code>low / er&lt;/w&gt;</code>。因此，“图和算法对不上”本身不能证明程序有错。

## 四、提出一个能失败的检验

原始合并规则不改变字符顺序。删掉最后的词尾标记、拼回所有片段，应当恰好得到输入词。再试一个更细的检查：<code>a a a</code> 中相邻的 <code>a + a</code> 能数到两次，执行一次从左往右的合并时，却只能得到 <code>aa / a</code>，不能重复用中间的 a。

**提交一张对照表。** 保持训练词频不变，交换两行词的顺序；列出第一个不同的合并轮次、两侧计数及一个受影响的测试词。若十轮内没有差异，照实写“未观察到”。另构造一个必然受顺序影响的并列例子。

??? note "如何造一个能区分两种顺序的例子？"
    只训练 ab 和 cd，各一次，限合并一步。以 ab 开头时最先遇到 a、b，以 cd 开头时最先遇到 c、d。对同一个 ab，前者能合并为一个片段，后者仍是两个字符；两边都保留词尾。这验证的是并列选择，不是语言学上的词素边界。

[回到论文阅读](22-paper-reading.md) · [进入第 23 讲：经典研究复现](23-replication.md)
