# 第十一讲 · 计算句法学

**建议 85–105 分钟。** 第二讲用规则表示短语。本讲把规则变成分析算法：输入已经分词的句子，程序在文法许可的范围内寻找结构。然后用同一句话对照成分树与依存树。

## 一、同一句话的两个结构

*I saw the student with a telescope* 可以是“我用望远镜看见学生”，也可以是“我看见带着望远镜的学生”。歧义来自介词短语 *with a telescope* 附着到哪儿。前一种分析把它接到动词短语 VP，后一种把它接到名词短语 NP。

<figure class="cl-linguistics-figure"><div class="cl-linguistics-diagram" role="img" aria-label="介词短语的两种附着位置。甲树附着到 VP，乙树附着到宾语 NP。"><ul class="cl-linguistics-tree"><li><span>甲 · 附着到 VP</span><ul><li><span>S</span><ul><li><span>NP · I</span></li><li><span>VP</span><ul><li><span>VP · saw the student</span></li><li><span>PP · with a telescope</span></li></ul></li></ul></li></ul></li><li><span>乙 · 附着到 NP</span><ul><li><span>S</span><ul><li><span>NP · I</span></li><li><span>VP</span><ul><li><span>V · saw</span></li><li><span>NP</span><ul><li><span>NP · the student</span></li><li><span>PP · with a telescope</span></li></ul></li></ul></li></ul></li></ul></li></ul></div><figcaption>介词短语的两种附着位置。左树附着到 VP，右树附着到宾语 NP。</figcaption></figure>

成分树描述词如何组成短语。依存树记录每个词的中心词和关系标签。以近似 UD 的两种分析为例，*I* 在两种分析里都通过 <code>nsubj</code> 指向 *saw*，*student* 通过 <code>obj</code> 指向 *saw*，而 *telescope* 的中心词可能是 *saw* 或 *student*。

| 当望远镜属于… | telescope 的中心词 | 关系 |
|---|---|---|
| “看见”事件的工具 | saw | obl |
| “学生”名词的修饰语 | student | nmod |

## 二、把文法写成可以计算的规则

上下文无关文法可以用四元组表示，其中 $N$ 是非终结符集合，$\Sigma$ 是终结符集合，$R$ 是规则集合，$S$ 是起始符号。这里的词位于终结符层，NP、VP 等是内部类别。

$$
G=(N,\Sigma,R,S)
$$

实验用二元规则和词汇规则，例如 $S\rightarrow NP\ VP$、$NP\rightarrow Det\ N$，以及把 *student* 归为 N 的词汇规则。每条非词汇规则的右侧都有两个类别，便于 CKY 分两半组合。附着到 VP 与附着到 NP 分别使用不同的递归规则。

## 三、手填 CKY 表的一角

给词从 0 编号，用半开区间 $[i,j)$ 表示包含第 $i$ 个词、不含第 $j$ 个词的片段。对跨度 $[i,j)$ 试遍中间切点 $k$。如果左格含 $B$、右格含 $C$、文法有 $A\rightarrow BC$，则把 $A$ 填入当前格，并保存推导。

$$
A\in T[i,j]\quad\text{if}\quad
B\in T[i,k],\ C\in T[k,j],\ A\rightarrow BC
$$

在默认句里，*the* 位于 2，*student* 位于 3。对 $[2,4)$，在 3 处切开，把 Det 与 N 合成 NP。再把 $[1,2)$ 的 V 和 $[2,4)$ 的 NP 合成 $[1,4)$ 的 VP。随着跨度增大，程序找到两条能覆盖全句的 S 推导。

??? note "去掉 with a telescope 之后，有几种完整分析？"
    课堂文法下只有一种。剩下的句子还能用 NP 与 VP 合成 S，已经没有 PP 可以附着。

## 四、运行两棵树，并计算评价指标

先运行完整句，再把输入改成 *I saw the student*。观察短句的完整分析数和 CKY 非空区间。也可以试 *I the student*，看看句子为什么不能覆盖成 S。这个练习用小词表和二元规则执行真正的自底向上分析。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day11-editor">可编辑的 Python 实验</label>
  <textarea id="day11-editor" class="cl-code-editor" data-text-code spellcheck="false">
from collections import defaultdict

sentence = "I saw the student with a telescope"
lexicon = {
    "I": "NP", "saw": "V", "the": "Det", "a": "Det",
    "student": "N", "telescope": "N", "with": "P",
}
rules = [
    ("S", "NP", "VP"), ("VP", "V", "NP"), ("NP", "Det", "N"),
    ("PP", "P", "NP"), ("VP", "VP", "PP"), ("NP", "NP", "PP"),
]


def cky(words):
    # 区间右端点不包含在内。一个类别可以对应多棵子树。
    chart = defaultdict(lambda: defaultdict(list))
    for index, word in enumerate(words):
        if word not in lexicon:
            raise ValueError(f"词表没有“{word}”")
        category = lexicon[word]
        chart[index, index + 1][category].append(f"({category} {word})")

    for width in range(2, len(words) + 1):
        for left in range(len(words) - width + 1):
            right = left + width
            for middle in range(left + 1, right):
                for parent, first, second in rules:
                    for a in chart[left, middle].get(first, []):
                        for b in chart[middle, right].get(second, []):
                            chart[left, right][parent].append(f"({parent} {a} {b})")
    return chart


words = sentence.split()
if not 1 &lt;= len(words) &lt;= 12:
    raise ValueError("输入须有 1 至 12 个已分好边界的词")
chart = cky(words)
trees = chart[0, len(words)].get("S", [])
print(f"完整 S 分析：{len(trees)} 种")
for tree in trees:
    print(tree)
print("非空区间与可用类别：")
for (left, right), categories in sorted(chart.items()):
    if categories:
        print(f"[{left}, {right}) {' '.join(words[left:right])}：{', '.join(categories)}")
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

在固定分词和评价范围后，**UAS** 计数中心词正确的词，**LAS** 计数中心词和关系标签都正确的词。例如评价 6 个词，5 个中心词正确且其中 4 个关系标签也正确，则 UAS 为 5/6，LAS 为 4/6。成分分析则常比较预测树与参考树的带标签跨度，并报告精确率、召回率和 F1。两个任务的评价单位不同。

[延伸阅读 · UD 关系标签与 CoNLL-U 格式](https://universaldependencies.org/format.html)

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B"><h4>望远镜修饰 student 时，PP 附着在哪里？</h4><button type="button" data-option="A">VP</button><button type="button" data-option="B">NP</button><p class="cl-explanation" hidden>望远镜在这个解释中描述学生。</p></section>
  <section class="cl-question" data-correct="A"><h4>中心词正确但关系错，这个词计入哪个指标？</h4><button type="button" data-option="A">只计入 UAS</button><button type="button" data-option="B">同时计入 UAS 和 LAS</button><p class="cl-explanation" hidden>LAS 要求两项都正确。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/syntax_lab.py) · [课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/11-computational-syntax.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/11-computational-syntax.md)

[上一讲](10-morphology.md) · [下一讲](12-computational-semantics.md)
