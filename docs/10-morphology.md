# 第十讲 · 词法与形态分析

**建议 70–90 分钟。** 第四讲处理词的边界，第九讲为词序列分配标签。本讲把词拆到更细，分清**词形、词素、词元与词性**，再做一个能解释输出的形态分析器。

## 一、四个层次分别回答什么

| 术语 | 要回答的问题 | 示例 |
|---|---|---|
| 词形 form | 文本里实际写了什么？ | cities |
| 词素 morpheme | 哪些最小单位贡献了词义或语法信息？ | city 与复数标记 |
| 词元 lemma | 把不同词形归到哪个词典条目？ | city |
| 词性 POS | 这个词在句子里属于哪一类？ | NOUN |

<figure class="cl-linguistics-figure"><div class="cl-linguistics-diagram" role="img" aria-label="同一个词形可以同时得到形态分析、词元和词性"><div class="cl-linguistics-flow"><div><strong>书写词形</strong><span>cities</span></div><div><strong>词素</strong><span>city ＋ 复数后缀</span></div><div><strong>词元</strong><span>city</span></div><div><strong>上下文标签</strong><span>NOUN · Number=Plur</span></div></div></div><figcaption>同一个词形可以同时得到形态分析、词元和词性</figcaption></figure>

英文 *cities* 的拼写分析要处理 *y → ies*，语法上表达名词复数。*went → go* 则需要词典中的不规则映射。词干提取常按表面规则缩短字符串，词元还原意在恢复词典形式，因而会用到词性与例外词典。中文可以用“桌椅”理解复合构词，用“现代化”观察构词成分。汉语名词的数量信息常由数词、量词和语境表达，也可以在一定条件下使用“们”。分析目标和边界应按具体语言与标注规范定义。

## 二、区分屈折、派生和复合

- **屈折**为同一个词元表达语法特征。例如 *walked* 的过去时与 *cities* 的复数。
- **派生**形成新的词项，可能改变词类。例如 *teach* 加 *-er* 形成名词 *teacher*。
- **复合**组合词根或词项。例如 *bookshop* 和“桌椅”。

??? note "先判断：books 和 bookstore 都能分出 book，它们属于同一种构词过程吗？"
    books 在这里是 book 的屈折形式。bookstore 由 book 和 store 构成一个复合词。共同的字串边界不直接决定形态类别。

## 三、从候选分析到上下文选择

用“词典精确查找＋后缀规则”产生候选。对 *cities*，尝试把 *-ies* 换回 *-y*，得到 *city*。检查 *city* 是否在名词词表内，通过后才给这个候选标复数。对 *saw*，词典同时列出 *see* 的过去时和名词 *saw*。前面是 *they* 时，实验基线优先选动词。前面是 *the* 时，优先选名词。真实句法中限定词后还可以有形容词等成分，因此应测量规则的覆盖和错误。

如果需要处理更长的上下文，可以沿用上一讲的序列标注模型。先在训练语料上估计或学习参数，再在留出的语料上计算准确率。

$$
\mathrm{Accuracy}=\frac{\text{标签正确的词数}}{\text{受评估的词数}}
$$

例如 10 个词标对 8 个，词性准确率是 0.8。如果有 2 个词的词性正确但词元错误，词元正确性要单独记录。还可以按“未登录词、形态例外、上下文歧义”做错误归因。

## 四、运行在线分析器

先运行默认句 *they saw cities*。再把输入改为 *the saw*，比较“saw”的词元和词性。第三次输入 *they saw boxes*，检查候选如何由后缀恢复。最后输入词典里没有的 *mice*，观察规则如何报告未知词。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day10-editor">可编辑的 Python 实验</label>
  <textarea id="day10-editor" class="cl-code-editor" data-text-code spellcheck="false">
from collections import Counter

# 输入已经分词。标签借用 UD 的 UPOS，词典和规则是教学用的。
sentence = "they saw cities"
lexicon = {
    "they": [("they", "PRON", "")],
    "the": [("the", "DET", "")],
    "city": [("city", "NOUN", "Number=Sing")],
    "box": [("box", "NOUN", "Number=Sing")],
    "cat": [("cat", "NOUN", "Number=Sing")],
    "saw": [("see", "VERB", "Tense=Past"), ("saw", "NOUN", "Number=Sing")],
    "went": [("go", "VERB", "Tense=Past")],
    "sleep": [("sleep", "VERB", "")],
}
# 后缀规则产生候选。已知词根验证可以排除部分伪切分。
suffix_rules = (("ies", "y"), ("es", ""), ("s", ""))


def candidates(token):
    forms = list(lexicon.get(token, []))
    for suffix, ending in suffix_rules:
        if token.endswith(suffix):
            lemma = token[:-len(suffix)] + ending
            if any(tag == "NOUN" for _, tag, _ in lexicon.get(lemma, [])):
                forms.append((lemma, "NOUN", "Number=Plur"))
    return forms or [(token, "X", "")]


def analyze(text):
    previous_tag = ""
    rows = []
    for word in text.lower().split():
        options = candidates(word)
        preferred = {"DET": "NOUN", "PRON": "VERB"}.get(previous_tag)
        selected = next((row for row in options if row[1] == preferred), options[0])
        lemma, previous_tag, features = selected
        rows.append((word, lemma, previous_tag, features or "_"))
    return rows


print("词形\t词元\t词性\t特征")
for row in analyze(sentence):
    print("\t".join(row))

# 三句教学对照例，参考标签由人工写定。
gold = [("they saw cities", ["PRON", "VERB", "NOUN"]),
        ("the saw", ["DET", "NOUN"]),
        ("they sleep", ["PRON", "VERB"])]
results = Counter()
for text, tags in gold:
    for row, tag in zip(analyze(text), tags, strict=True):
        results["正确" if row[2] == tag else "错误"] += 1
print(f"教学对照集词性准确率：{results['正确']}/{sum(results.values())}")
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

教学对照集用于检查规则的预期输出。若要评价真实泛化能力，应另取同一标注规范下的语料，分别计算词元准确率与词性准确率。

[延伸阅读 · UD 形态标注指南](https://universaldependencies.org/u/overview/morphology.html)

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A"><h4>哪个例子是屈折变化？</h4><button type="button" data-option="A">walk → walked</button><button type="button" data-option="B">teach → teacher</button><p class="cl-explanation" hidden>过去时改变语法特征。</p></section>
  <section class="cl-question" data-correct="A"><h4>词性对而词元错，会怎样？</h4><button type="button" data-option="A">词性指标记对，词元指标记错</button><button type="button" data-option="B">两个指标都记对</button><p class="cl-explanation" hidden>词性与词元是不同预测目标。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/morphology_lab.py) · [课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/10-morphology.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/10-morphology.md)

[上一讲](09-sequence-labeling.md) · [下一讲](11-computational-syntax.md)
