# 第二十三讲 · 经典研究复现

**建议 45 分钟。** 上一讲能从表中复算分差，这次要从语料出发，自己算出表里该填的数。我们复现[校园通知语言模型项目](ngram-project.md)中的经典 N-gram 对照实验，再问一句：**测试通知没有逐字重复，模型看到的序列就一定是新的吗？**

## 一、先把“复现”说清楚（5 分钟）

| 本讲约定 | 实际动作 | 能检验什么 |
|---|---|---|
| 原程序重跑 | 固定数据、代码和参数，再运行一次 | 报告的数值能否重现 |
| 方法重实现 | 对照协议另写计数和评价代码 | 独立实现与原程序是否一致 |
| 新材料重复检验 | 预先规定方法，另取一批材料 | 原来的发现能否推广到新样本 |

先在项目页运行原程序，或在仓库根目录运行 <code>python projects/ngram_project.py</code>。保存运行日期、代码版本、验证集选择和测试分数。本页后半段是同一课程实验的第二种实现；没有训练上一讲论文里的神经翻译系统。

**承接第 22 讲。** 若要重实现原论文的一项方法，可另做 [Algorithm 1 的 BPE 合并实验](bpe-reimplementation.md)。本讲下面的 N-gram 对照使用课程自拟语料。

## 二、重建实验协议（8 分钟）

16 条通知已按空格分词，训练、验证、测试分别有 9、2、5 条。词表只从训练集提取。训练频次低于 2 的词和未见词都记作 <code>&lt;UNK&gt;</code>。句首只作条件，句末也是一个预测目标。同一模型遍历三个加法平滑系数 0.1、0.5、1.0，选验证集困惑度最低者；并列时选小者。最后两种模型在相同的测试位置上比较。

令 $V$ 为含未知符与句末符的预测词表，$T$ 为训练目标位置数，$C(h)$ 为前词 $h$ 作条件的次数。加法平滑给出：

$$
P_1(w)=\frac{C(w)+\alpha}{T+\alpha |V|},\qquad
P_2(w\mid h)=\frac{C(h,w)+\alpha}{C(h)+\alpha |V|}
$$

每条通知原有 3 个词，加上句末，训练共 36 个目标。保留的普通词为“阅览室、体育馆、讲座、开放、闭馆、举行、下午”，故 $|V|=9$。评估时，先对 $N$ 个目标的负对数概率取平均，再取指数：

$$
\mathrm{PPL}=\exp\left(-\frac{1}{N}\sum_{i=1}^{N}\ln p_i\right)
$$

困惑度越低，表示模型给实际目标的几何平均概率越高。不能先算每句话的困惑度，再直接取算术平均。

## 三、先查一个反常位置（6 分钟）

测试通知“阅览室 下午 闭馆”三个词都在词表里。训练时，“阅览室”出现 3 次，“下午”出现 2 次，但二者一次也没相邻出现。固定 $\alpha=0.1$，手算两个模型给“下午”的概率，再算“下午”之后的“闭馆”。猜一猜：增加一个前词条件，是否每次都有利？

??? note "逐项核对分母"
    Unigram 给“下午”和“闭馆”的概率都是 2.1 ÷ 36.9 ≈ 0.0569。Bigram 给前一位置的概率为 0.1 ÷ 3.9 ≈ 0.0256，后一位置为 0.1 ÷ 2.9 ≈ 0.0345。这两个相邻组合在训练中均为零次。整体分数更好的模型，也可能在具体位置上更差。

## 四、独立计数，并审查输入（16 分钟）

下面把通知按集合直接写出，不依赖原程序的计数函数。先预测有几条测试通知在替换低频词后会与训练序列相同。运行，再检查每个匹配项。若与原程序对不上，按**词表大小 → 位置数 → 单个概率 → 验证集选参 → 测试困惑度**的次序查，先别动测试数据。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
<label for="day23-editor">重实现：两种模型共用词表和预测位置</label>
<textarea id="day23-editor" class="cl-code-editor" data-text-code spellcheck="false">
from collections import Counter
from math import exp, log

train = ["阅览室 周一 开放", "阅览室 周二 开放", "体育馆 周三 闭馆",
         "体育馆 周四 闭馆", "讲座 周五 举行", "展览 周六 开幕",
         "阅览室 上午 开放", "体育馆 下午 开放", "讲座 下午 举行"]
dev = ["阅览室 周日 开放", "展览 上午 举行"]
test = ["体育馆 周六 闭馆", "体育馆 周日 闭馆", "讲座 上午 举行",
        "校车 周五 停运", "阅览室 下午 闭馆"]
unk, end, start = "&lt;UNK&gt;", "&lt;/s&gt;", "&lt;s&gt;"
freq = Counter(w for row in train for w in row.split())
vocab = {w for w in freq if freq[w] &gt;= 2} | {unk, end}

def encode(row):
    return tuple(w if w in vocab else unk for w in row.split())

def events(rows):
    pairs = []
    for row in rows:
        seq = (start,) + encode(row) + (end,)
        pairs.extend(zip(seq, seq[1:]))
    return pairs

tr, va, te = map(events, (train, dev, test))
print("词表大小和三组目标数：", len(vocab), len(tr), len(va), len(te))
seen = {encode(s) for s in train}
for row in test:
    print(row, "→", " ".join(encode(row)), "训练同形", encode(row) in seen)

# 一元模型把所有条件都折叠成 None，二元模型保留前词。
for order in (1, 2):
    def context(h):
        return h if order == 2 else None

    joint = Counter((context(h), w) for h, w in tr)
    total = Counter(context(h) for h, w in tr)

    def ppl(pairs, a):
        loss = 0.0
        for h, w in pairs:
            c = context(h)
            p = (joint[c, w] + a) / (total[c] + a * len(vocab))
            loss -= log(p)
        return exp(loss / len(pairs))

    scores = [(ppl(va, a), a) for a in (0.1, 0.5, 1.0)]
    _, best = min(scores)
    known = [(h, w) for h, w in te if w not in (unk, end)]
    print(order, "元：α", best, "全部", round(ppl(te, best), 4))
    if known:
        print("已知非句末", len(known), "个，分数", round(ppl(known, best), 4))
</textarea>
<button type="button" class="cl-primary" data-text-run>运行 Python</button>
<pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

??? note "复现记录与诊断"
    词表大小 9，三组目标数分别为 36、8、20。两种模型都选 0.1。Unigram 测试困惑度为 7.3992，Bigram 为 4.1283。另取 9 个目标词已知且非句末的位置，两者分别为 15.4321、6.8844。这里仅筛目标词，前词仍可为未知符，概率不重新归一化。这个事后切片有助于检查排序，不替代全部位置的主结果。

**选读。** 20 个计分位置来自 5 条通知，能当成 20 个独立样本吗？[分清预测位置与独立来源](statistics-bridge.md#paired)。

## 五、数值对了，结论也对了吗？（10 分钟）

“体育馆 周三 闭馆”和“体育馆 周六 闭馆”分属训练集与测试集。两句都变成了 <code>体育馆 &lt;UNK&gt; 闭馆</code>。另一个更极端的例子是“展览 周六 开幕”和“校车 周五 停运”：含义相去甚远，编码后却都只剩三个未知符。

五条测试通知中，有 **4 条**编码后与某条训练通知完全相同。分母是通知条数，重复出现的测试形式逐条计入。词表由训练集决定，并没有用测试数据拟合；问题出在“原句未见”和“表示未见”是两件事。现有结果支持 Bigram 在这批编码序列上的平均预测表现较好，无法单独证明它能迁移到新模板。

**交一份复现记录。** 先列原值、重算值和容差（四位小数一致即可），再附一处相邻词计数与一对编码后重合的原句。最后设计一个新实验，目标改为“未知通知模板上的表现”。

??? note "怎样留出新模板？"
    另收集多组通知，先定义模板，例如把“体育馆 周三 闭馆”和“体育馆 周六 闭馆”归为同一模板，再按整组划分。只用训练集建词表，用验证集选参，冻结后报告测试集未知词比例与编码重合率。模板分组并不保证编码零重合。若词表随划分而变化，优先比较同一划分内两模型的表现，不把跨词表的原始困惑度差解释为能力变化。

**下一步：** 遇到样本数很少的对照实验，可参考[第 24 讲延伸：按组删除的配对分析](group-sensitivity.md)，检查结论是否依赖某一组材料。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A"><h4>两条不同的通知替换低频词后相同，直接说明什么？</h4><button type="button" data-option="A">模型可用的表示丢失了一部分区别</button><button type="button" data-option="B">训练程序一定读取了测试答案</button><p class="cl-explanation" hidden>即使词表只由训练集构建，也可能出现编码重合。</p></section>
  <section class="cl-question" data-correct="B"><h4>想检验未见模板上的表现，优先改哪一步？</h4><button type="button" data-option="A">调大平滑系数直到测试分数降低</button><button type="button" data-option="B">先按模板分组，再整组留出</button><p class="cl-explanation" hidden>先改变划分使它与问题一致，再检查编码重合率。测试集不能用来调参。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[原项目与评分标准](ngram-project.md) · [上一讲](22-paper-reading.md) · [下一讲：独立研究项目](24-independent-research.md)

**离线实验：** [Python 源码](assets/labs/23-replication.py)。下载后用本地 Python 3 运行，无需第三方库。
