---
description: 用汉语短语和句子动手推演有限状态自动机、上下文无关文法和递归，理解语言怎样变成可计算的结构。
---

# 第二讲：语言的形式化表示

<div class="cl-lesson-hero">
  <div class="cl-eyebrow">DAY 02 · MODULE 01</div>
  <h2>把语言转化为可计算的结构</h2>
  <p>形式语法、乔姆斯基层级、有限状态自动机、CFG、递归与分布式表示。</p>
  <div class="cl-meta"><span>35–45 分钟</span><span>理论 · 交互 · Python 实践</span><span>先修：Day 01</span></div>
</div>

## 本节学习目标

学完以后，你应该能够：

1. 解释形式语法四元组及产生式推导。
2. 区分正则语言与上下文无关语言的表达能力。
3. 说明有限状态自动机的状态、转移与接受条件。
4. 理解 CFG 的递归和结构歧义。
5. 区分符号表示、one-hot 与分布式表示。

## 1. 什么是语言的形式化？

**形式化（Formalization）** 是以明确定义的符号、规则和数学结构描述研究对象及其规律。它不仅是把文字转换为数字，还要求研究者决定哪些语言属性需要保留、哪些属性暂时忽略。

例如，汉语主谓宾句可以用一组简化产生式描述：

```text
S  → NP VP
VP → V NP
NP → N
N  → 学生 | 论文
V  → 阅读
```

S 表示句子，NP 表示名词短语，VP 表示动词短语，N 表示名词，V 表示动词。

![学生阅读论文的短语结构示意](assets/images/day2-phrase-structure.svg)

形式化选择本身包含理论假设：我们决定用哪些单位和关系来描述语言。

## 2. 形式语法与乔姆斯基层级

形式语法可以表示为四元组：

$$
G=(N,\Sigma,P,S)
$$

其中：

- $N$：非终结符集合，如 S、NP、VP。
- $\Sigma$：终结符集合，如“学生”“阅读”“论文”。
- $P$：产生式规则集合。
- $S$：起始符号。

推导示例：

```text
S ⇒ NP VP ⇒ N VP ⇒ 学生 VP
  ⇒ 学生 V NP ⇒ 学生 阅读 NP
  ⇒ 学生 阅读 N ⇒ 学生 阅读 论文
```

### 乔姆斯基层级

![乔姆斯基层级及其对应的计算模型](assets/images/day2-chomsky-hierarchy.svg)

| 类型 | 语言类 | 对应计算模型 |
|---|---|---|
| Type 0 | 递归可枚举语言 | 图灵机 |
| Type 1 | 上下文有关语言 | 线性有界自动机 |
| Type 2 | 上下文无关语言 | 下推自动机 |
| Type 3 | 正则语言 | 有限状态自动机 |

包含关系：

$$
\text{Regular}\subsetneq\text{Context-Free}\subsetneq\text{Context-Sensitive}\subsetneq\text{Recursively Enumerable}
$$

这是对**形式语言表达能力**的分类，不是自然语言复杂程度的分类。

## 3. 有限状态自动机（Finite-State Automaton）

有限状态自动机（FSA）可以用五元组 `M = (Q, Σ, δ, q₀, F)` 表示。

$$
M=(Q,\Sigma,\delta,q_0,F)
$$

其中 $Q$ 为状态集合，$\Sigma$ 为输入字母表，$\delta$ 为状态转移函数，$q_0$ 为初始状态，$F$ 为接受状态集合。

下面是一个识别有限词干集合及其可选复数后缀的简化自动机。为便于展示，整个词干（cat、dog、book）被视为一个词汇输入符号；它不是字符级英语形态分析器。

![词干加可选后缀 s 的有限状态自动机](assets/images/day2-fsa.svg)

### 互动实验：一步步运行自动机

输入 cat、cats、dog、dogs 或一个错误字符串，观察状态如何变化。

<div class="cl-widget" data-cl-widget="fsa">
  <label class="cl-field-label" for="cl-fsa-input">输入一个字符串</label>
  <input id="cl-fsa-input" class="cl-input" data-cl-fsa-input value="cats" spellcheck="false" autocomplete="off">
  <div class="cl-button-row"><button type="button" class="cl-primary" data-cl-fsa-step>执行下一步</button><button type="button" class="cl-button" data-cl-fsa-reset>重置</button></div>
  <div class="cl-state-track"><span data-cl-state="q0" class="is-current">q₀ 初始</span><span data-cl-state="q1">q₁ 词干已识别</span><span data-cl-state="q2">q₂ 后缀已读取</span></div>
  <p class="cl-feedback" data-cl-fsa-feedback aria-live="polite">当前状态：q₀。等待读取词干。</p>
  <p class="cl-muted">尝试输入 <code>cat</code>、<code>cats</code>、<code>dogss</code>，比较接受与拒绝的过程。</p>
</div>

有限状态自动机可以处理任意长输入，但不能保存无上界的匹配计数。例如：

$$
L=\{a^nb^n\mid n\geq 1\}
$$

包含 ab、aabb、aaabbb 等字符串。有限状态自动机无法识别这个完整语言，因为它无法记录任意大的 a 数量并在后面逐一匹配 b。该结论可以由抽引引理（Pumping Lemma）严格证明。

有限状态方法在计算语言学中常用于词法分析、形态分析、词典匹配和部分分词任务。

## 4. 上下文无关文法（CFG）

上下文无关文法（Context-Free Grammar）的每条产生式左边只有一个非终结符。例如：

$$
NP\rightarrow NP\ \text{的}\ NP
$$

$$
NP\rightarrow N
$$

这里的 `NP → NP 的 NP` 属于递归产生式，但它本身还不足以生成完整的所属短语：文法必须同时有可终止的 `NP → N`，并在终结符集合中提供名词词项。两条规则配合，才可以反复展开并最终停止，生成任意有限深度的所属结构。这是递归（Recursion）的一种形式。


### 动手推导：递归如何生成不同的层级结构？

使用三条规则：NP → NP 的 NP；NP → N；N → 老师、学生、论文、书籍、观点。相同的词串可能对应不同的**句法分组**。

<span id="np-recursion"></span>

<div class="cl-widget" data-cl-widget="day2-recursion">
  <div class="cl-widget-heading">NP 递归与结构歧义互动实验</div>
  <div class="cl-recursion-controls">
    <div class="cl-recursion-field">
      <label for="cl-recursion-count" class="cl-field-label">名词数量</label>
      <select id="cl-recursion-count" class="cl-input" data-cl-recursion-count>
        <option value="2">2 个</option>
        <option value="3" selected>3 个</option>
        <option value="4">4 个</option>
        <option value="5">5 个</option>
      </select>
    </div>
    <div class="cl-recursion-field">
      <label for="cl-recursion-branch" class="cl-field-label">结合方向</label>
      <select id="cl-recursion-branch" class="cl-input" data-cl-recursion-branch>
        <option value="left">左结合</option>
        <option value="right">右结合</option>
      </select>
    </div>
  </div>
  <div class="cl-result" aria-live="polite">
    <div class="cl-result-label">表面词序</div>
    <div class="cl-result-title" data-cl-recursion-surface>老师的学生的论文</div>
    <div class="cl-result-label">层级分组（方括号为结构标记）</div>
    <pre class="cl-derivation-output" data-cl-recursion-group>[[老师 的 学生] 的 论文]</pre>
    <p data-cl-recursion-steps>使用 2 次递归产生式、3 次 NP → N 和 3 次词汇替换。</p>
  </div>
</div>

改变结合方向，不会改变表面字词顺序，却会改变生成树的结构。这是短语结构语法区别于纯字符串匹配的关键。

[配套 Python：生成两种递归结构](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/grammar/recursive_np.py) · [递归 Notebook](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/02-recursive-np.ipynb)

### 结构歧义

“漂亮的老师的女儿”可以有两种结构：

![漂亮的老师的女儿的两种句法层级分析](assets/images/day2-syntax-ambiguity.svg)

- `[[漂亮的老师]的女儿]`：漂亮修饰老师。
- `[漂亮的[老师的女儿]]`：漂亮修饰女儿。

线性词序相同，层级结构不同，解释也不同。这说明自然语言不是单纯的线性序列，还具有层级组织关系。

CFG 能描述大量短语结构，但单纯 CFG 不一定能判断哪种分析在具体语境中更合理。概率上下文无关文法（PCFG）为产生式赋予概率，可以对候选分析进行排序。

## 5. 从符号表示到向量表示

![符号表示、one-hot 与分布式表示的示意比较](assets/images/day2-representations.svg)

| 表示 | 示例 | 特点 |
|---|---|---|
| 符号表示 | 苹果 / Noun | 显式类别与规则 |
| One-hot | [0, 0, 1, 0, 0, 0] | 编码词汇身份，不直接反映语义相似性 |
| 分布式表示 | 多维实数向量 | 多维共同编码从数据中学习的统计特征 |

分布假说（Distributional Hypothesis）认为，分布环境相近的词往往具有相近的语言属性。分布式表示通常由数据学习，单个维度不一定可以直接解释。

现代神经语言模型使用向量表示，但生成合语法句子并不足以证明模型内部采用了显式 CFG 规则。外部行为与内部机制不是一一对应的。

## 6. 编程实践：微型 CFG 生成器

下面的程序使用产生式规则递归展开非终结符。它是一个教学用玩具文法，不是完整的汉语生成器。

<div class="cl-widget" data-cl-widget="cfg">
  <div class="cl-widget-heading">运行微型语法生成器</div>
  <p class="cl-muted">点击按钮，按照当前文法随机生成 5 个句子。</p>
  <div class="cl-button-row"><button type="button" class="cl-primary" data-cl-cfg-generate>生成句子</button><button type="button" class="cl-button" data-cl-cfg-clear>清空</button></div>
  <ol class="cl-generated-list" data-cl-cfg-output aria-live="polite"><li>点击“生成句子”开始实验。</li></ol>
</div>

完整 Python 实现：

```python
import random

grammar = {
    "S": [["NP", "VP"]],
    "NP": [["N"], ["ADJ", "N"]],
    "VP": [["V", "NP"]],
    "N": [["学生"], ["老师"], ["论文"], ["书籍"]],
    "V": [["阅读"], ["研究"]],
    "ADJ": [["优秀的"], ["年轻的"]]
}

rng = random.Random(42)

def generate(symbol):
    if symbol not in grammar:
        return symbol
    production = rng.choice(grammar[symbol])
    return "".join(generate(s) for s in production)

for _ in range(10):
    print(generate("S"))
```

观察“论文阅读学生”一类输出。它符合当前玩具文法，却通常不符合语义选择限制。需要区分：

- **合语法性（Grammaticality）**：是否符合某套语法规则。
- **可接受性（Acceptability）**：语言使用者是否认为表达自然。
- **语义合理性（Semantic Plausibility）**：句子的意义是否符合语义关系和常识。

符合玩具文法并不自动意味着符合真实汉语语法。

[打开完整 Jupyter Notebook](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/02-formal-grammar.ipynb)

## 7. 互动测验

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B">
    <h4>1. 为什么递归产生式可以生成任意深度的所属结构？</h4>
    <button type="button" data-option="A">A. N 包含所有可能词汇</button>
    <button type="button" data-option="B">B. 产生式右侧再次出现 NP，可以反复展开</button>
    <button type="button" data-option="C">C. 有限状态自动机具有无限记忆</button>
    <button type="button" data-option="D">D. 每次推导都会增加新的规则</button>
    <p class="cl-explanation" hidden>右侧再次出现 NP，因此可以反复应用产生式，生成任意有限深度的嵌套结构。</p>
  </section>
  <section class="cl-question" data-correct="C">
    <h4>2. 有限状态自动机不能识别完整的 aⁿbⁿ 语言，原因是？</h4>
    <button type="button" data-option="A">A. 不能读取重复字符</button>
    <button type="button" data-option="B">B. 不能读取长字符串</button>
    <button type="button" data-option="C">C. 无法记录无上界的匹配计数</button>
    <button type="button" data-option="D">D. 不允许循环</button>
    <p class="cl-explanation" hidden>有限状态自动机可以通过循环读取任意长字符串，但无法保存无上界的计数并逐一匹配。</p>
  </section>
  <section class="cl-question" data-correct="D">
    <h4>3. 同一句话在 CFG 下有两棵合法分析树意味着什么？</h4>
    <button type="button" data-option="A">A. 文法一定设计错误</button>
    <button type="button" data-option="B">B. 句子一定不合语法</button>
    <button type="button" data-option="C">C. 计算机无法分析这个句子</button>
    <button type="button" data-option="D">D. 该句子在此文法下存在结构歧义</button>
    <p class="cl-explanation" hidden>同一字符串存在不同合法结构，需要语境、概率或语义信息帮助消歧。</p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>4. 分布式表示相对于 one-hot 的重要优势是什么？</h4>
    <button type="button" data-option="A">A. 保证每个维度都有明确语言学意义</button>
    <button type="button" data-option="B">B. 能通过学习形成反映词语统计关联的向量空间</button>
    <button type="button" data-option="C">C. 能彻底消除语言歧义</button>
    <button type="button" data-option="D">D. 不再需要训练语料</button>
    <p class="cl-explanation" hidden>分布式表示能够编码从数据中学习的关联，但不保证每个维度都可解释，也不能自动消除歧义。</p>
  </section>
  <section class="cl-question" data-correct="C">
    <h4>5. 模型能生成合语法句子，足以证明内部采用 CFG 吗？</h4>
    <button type="button" data-option="A">A. 足以证明，输出正确意味着机制相同</button>
    <button type="button" data-option="B">B. 足以证明，只要样本足够大</button>
    <button type="button" data-option="C">C. 不足以证明，不同机制可能产生相似行为</button>
    <button type="button" data-option="D">D. 不足以证明，因为神经网络不可能学习句法</button>
    <p class="cl-explanation" hidden>外部行为与内部机制不是一一对应的，需要受控实验、表征分析或因果干预等证据。</p>
  </section>
  <div class="cl-quiz-actions"><button type="button" class="cl-primary" data-cl-check>检查答案</button><button type="button" class="cl-button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 5</p>
</div>

## 8. 研究型思考

比较：

- 老师批改了论文。
- 老师批改了学生写的论文。
- 老师批改了昨天来访的学生写的论文。

若模型准确率随嵌套深度增加而下降，能否证明它没有掌握递归？如何控制句长、词汇频率、语义合理性、依存距离和任务提示等混杂因素？

这些示例仅用于展示结构差异，不是已经控制变量的实验材料。

## 推荐阅读

- Jurafsky & Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/)，正则表达式与句法分析相关章节。
- Chomsky, N. (1956). *Three Models for the Description of Language*.

[下一讲：语料库语言学与语言数据的构建](03-corpus-design.md)
