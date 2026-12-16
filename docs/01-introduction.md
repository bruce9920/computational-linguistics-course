---
description: 用“乒乓球拍卖完了”比较两种分词与语义解释，了解计算语言学的研究对象。含浏览器互动、测验和可选 Python 实践。
---

# 第一讲：什么是计算语言学？

<div class="cl-lesson-hero">
  <div class="cl-eyebrow">DAY 01 · MODULE 01</div>
  <h2>从语言现象出发，理解计算模型</h2>
  <p>计算语言学的研究对象、学科定位、语言层次与基本研究范式。</p>
  <div class="cl-meta"><span>35–40 分钟</span><span>理论 · 案例 · 互动测验</span><span>先修：语言学概论</span></div>
</div>

<div class="cl-lesson-jumps" markdown="block">

**本讲任务**

[1. 了解研究对象](#lesson-goals) · [2. 切换语境](#try-ambiguity) · [3. 做互动测验](#lesson-quiz) · [4. 选择下一讲](#after-lesson)

</div>

<span id="lesson-goals"></span>

## 本节学习目标

学完以后，你应该能够：

1. 准确解释计算语言学的研究对象和学科定位。
2. 区分计算语言学与自然语言处理的侧重点。
3. 理解语言学理论如何转化为计算问题。
4. 描述一项基础计算语言学研究的主要步骤。

## 1. 计算语言学究竟研究什么？

假设我们给计算机输入一句话：

> 我昨天在图书馆看了一本关于人工智能的书。

计算机能够识别这句话中的汉字，但这不代表它已经理解了这句话。它还需要处理词语边界、词性、句法结构、语义角色、时间表达和上下文等信息。

**计算语言学（Computational Linguistics）** 是语言学、计算机科学、数学和认知科学等领域交叉形成的学科，研究自然语言的计算表示、计算模型及其分析与处理方法。

三个关键词：

- **自然语言**：社群在日常交流中形成和使用的语言，例如汉语、英语。
- **计算表示**：将语言现象转化为计算机可以处理的数据结构或形式系统。
- **计算模型**：利用数学、统计学和算法描述语言现象，并对语言进行分析或预测。

计算语言学不只是让计算机翻译、聊天或生成文章。它还可以研究语言是否具有统计规律、不同语言的句法结构有哪些共性、词义如何通过上下文体现，以及不同地区的人怎样称呼同一事物。

## 2. 计算语言学与 NLP

两者高度交叉，但关注重点有所不同。

| 比较 | 计算语言学 | 自然语言处理（NLP） |
|---|---|---|
| 英文 | Computational Linguistics | Natural Language Processing |
| 主要关注 | 语言的计算建模与分析 | 语言处理方法和系统 |
| 典型问题 | 某种语言现象如何计算表示？ | 如何实现文本分类或机器翻译？ |
| 研究方法 | 语言学、数学、统计与计算 | 算法、机器学习、深度学习 |
| 典型成果 | 语言模型、语言分析理论 | 翻译、搜索、问答系统 |

这只是侧重点的概括，不是严格的学科边界。ACL 等学术会议的研究经常同时涉及语言学问题与 NLP 技术。

## 3. 语言学如何转化为计算问题？

语言学中的不同分析层次可以对应不同计算任务。下图是一个概览。

![自然语言五个分析层次及对应计算任务](assets/images/day1-language-levels.svg)

| 语言学层次 | 研究内容 | 计算任务示例 |
|---|---|---|
| 语音与音系 | 语音、音位、声调 | 语音识别、语音合成 |
| 词汇与形态 | 词、词素、构词与词形 | 分词、词性标注、形态分析 |
| 句法 | 词语如何组织成短语与句子 | 成分句法、依存句法 |
| 语义 | 词语与句子的意义 | 词义消歧、语义角色标注 |
| 语用与篇章 | 语境、意图、指代与篇章 | 指代消解、对话、篇章分析 |

需要注意：语言学层次是理解语言的理论框架，但计算模型不一定按照这些层次逐级串行工作。例如，Transformer 可以直接从上下文中学习复杂关系，而不要求先运行一个传统句法分析器。

## 4. 案例：一句话为什么需要计算语言学？

来看一个中文歧义例子：

> **乒乓球拍卖完了。**

它至少可以有两种分析：

![“乒乓球拍卖完了”的两种切分与解释](assets/images/day1-ambiguity.svg)

- **解释 A：** “乒乓球拍”是名词短语，“卖完了”是谓语，意思是乒乓球拍已经售罄。
- **解释 B：** “乒乓球”是名词，“拍卖”是动词，“完了”表示事件结束，意思是乒乓球的拍卖活动已经结束。

<span id="try-ambiguity"></span>

### 互动：切换语境，观察解释

同一句“乒乓球拍卖完了”，请选择它出现的场景。

<noscript><p><strong>两种语境的解释：</strong>商店库存：乒乓球拍 / 卖完了。昨晚的活动：乒乓球 / 拍卖 / 完了。</p></noscript>

<div class="cl-widget" data-cl-widget="ambiguity">
  <div class="cl-widget-heading">选择一个语境</div>
  <div class="cl-button-row">
    <button type="button" class="cl-button is-active" data-cl-meaning="product" aria-pressed="true">商店库存</button>
    <button type="button" class="cl-button" data-cl-meaning="auction" aria-pressed="false">昨晚的活动</button>
  </div>
  <div class="cl-result" aria-live="polite">
    <div class="cl-result-label">当前解释</div>
    <div class="cl-result-title" data-cl-meaning-title>乒乓球拍已经售罄</div>
    <p data-cl-meaning-detail>“乒乓球拍 / 卖完了”：将“乒乓球拍”整体分析为名词短语。</p>
    <div class="cl-token-row" data-cl-token-row><span>乒乓球拍</span><span>卖完了</span></div>
  </div>
</div>

这类歧义至少涉及三个层面：

1. **词汇切分**：确定词语边界。
2. **句法分析**：判断词语如何组成句子结构。
3. **语义消歧**：结合上下文判断哪种解释更合理。

这说明自然语言理解不能只依赖词典，还需要考虑句法、语义和上下文。

## 5. 计算语言学的基本研究范式

一个完整的计算语言学研究通常包含以下环节。

![计算语言学研究流程：问题、假设、表示、语料、评价和解释](assets/images/day1-research-cycle.svg)

1. **提出语言学问题**：例如，不同语境是否影响词义理解？
2. **建立理论假设**：提出可以检验的预测。
3. **设计计算表示与模型**：确定变量、特征、算法与计算方法。
4. **收集语料与实验数据**：构建语料、标注数据、设计实验。
5. **计算分析与评价**：运行模型、统计结果、检验假设。
6. **解释语言现象**：回到语言学问题，讨论结果及其局限。

一个研究不能仅仅停留在“模型准确率达到 95%”。还要解释结果是否支持原假设、模型是否捕捉到有意义的语言规律，以及哪些因素可能影响实验结论。


<span id="genre-experiment"></span>

### 课堂实验：体裁混杂如何改变“总体差异”？

假设你想比较甲、乙两座博物馆官网的平均句长。每篇材料先计算句长均值，再按篇加权合并。下面的数值**全部为人工构造的教学数字**，不是实测结果。

| 文体 | 甲馆平均句长 | 乙馆平均句长 | 文体内差异 |
|---|---:|---:|---:|
| 展览介绍 | 24 字 | 26 字 | +2 字 |
| 参观须知 | 12 字 | 14 字 | +2 字 |

两种体裁内部，乙馆都只比甲馆多 2 字。如果乙馆的样本以展览介绍为主，甲馆的样本以参观须知为主，合并后的差值会扩大。

<div class="cl-widget" data-cl-widget="day1-design">
  <div class="cl-widget-heading">控制体裁分布前后，平均句长差异会如何变化？</div>
  <div class="cl-button-row cl-design-switch" role="group" aria-label="体裁分布对照方案">
    <button type="button" class="cl-button is-active" aria-pressed="true" data-cl-design="unmatched">体裁不匹配</button>
    <button type="button" class="cl-button" aria-pressed="false" data-cl-design="matched">体裁匹配</button>
  </div>
  <p class="cl-feedback" data-cl-design-counts aria-live="polite">甲馆：2 篇展览介绍 + 8 篇参观须知。乙馆：8 篇展览介绍 + 2 篇参观须知。</p>
  <div class="cl-agreement-results">
    <div><small>甲馆平均句长</small><strong data-cl-design-museum-a>14.4</strong></div>
    <div><small>乙馆平均句长</small><strong data-cl-design-museum-b>23.6</strong></div>
    <div><small>合并后差值</small><strong data-cl-design-diff>+9.2</strong></div>
  </div>
  <p data-cl-design-explain>两馆样本的体裁比例不同，合并后的差值扩大到了 9.2 字。</p>
</div>

**关键区分：** 一个指标可以用来描述观察差异，却不能单独证明差异的成因。研究者必须考虑体裁、题材、长度、来源及写作条件等潜在混杂因素。

[Python 复现：体裁不平衡与加权均值](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/genre_confounding.py)

<span id="lesson-quiz"></span>

## 6. 互动测验

请选择每题答案，再点击“检查答案”。提交后会显示得分和解析。

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B">
    <h4>第一题：哪一项最符合计算语言学的研究特点？</h4>
    <button type="button" data-option="A">A. 使用 Python 对大量文本进行词频统计</button>
    <button type="button" data-option="B">B. 研究自然语言现象，并建立计算模型进行分析和验证</button>
    <button type="button" data-option="C">C. 使用大语言模型开发一个聊天机器人</button>
    <button type="button" data-option="D">D. 训练一个准确率更高的文本分类器</button>
    <p class="cl-question-result" data-cl-question-result hidden></p>
    <p class="cl-explanation" hidden>计算语言学的关键是把语言现象转化为计算模型，并研究和解释语言。其他选项可以是工具或应用，但不必然构成语言学研究。</p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>第二题：分析“乒乓球拍卖完了”的两种解释，最直接涉及哪些任务？</h4>
    <button type="button" data-option="A">A. 仅仅是词频统计</button>
    <button type="button" data-option="B">B. 分词、句法分析和语义消歧</button>
    <button type="button" data-option="C">C. 仅仅是语音识别</button>
    <button type="button" data-option="D">D. 仅仅是文本分类</button>
    <p class="cl-question-result" data-cl-question-result hidden></p>
    <p class="cl-explanation" hidden>不同切分会形成不同句法结构，最终还需要结合语义和上下文判断解释。</p>
  </section>
  <section class="cl-question" data-correct="C">
    <h4>第三题：比较两馆官网文案中的礼貌表达，哪种研究设计更合理？</h4>
    <button type="button" data-option="A">A. 随便收集文章，只比较长度</button>
    <button type="button" data-option="B">B. 只挑各馆首页一条最醒目的文案</button>
    <button type="button" data-option="C">C. 按相同体裁和时期抽样，再按统一规则统计礼貌表达</button>
    <button type="button" data-option="D">D. 只比较两个网站的加载速度</button>
    <p class="cl-question-result" data-cl-question-result hidden></p>
    <p class="cl-explanation" hidden>体裁和时期相近的文案更便于比较。可以先定义“请”“欢迎”等表达的计数规则。</p>
  </section>
  <div class="cl-quiz-actions"><button type="button" class="cl-primary" data-cl-check>检查答案</button><button type="button" class="cl-button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 3</p>
</div>

## 7. Python 实践：用规则演示语境消歧

[在 GitHub 查看第 1 讲源码（供本地运行）](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/ambiguity_demo.py)。程序展示两个**人工指定的**切分方案，并使用明确的语境关键词选择解释。它不是训练出的分词器；目的在于区分“观察到歧义”和“设计消歧模型”两个步骤。

```bash
python src/linguistics/ambiguity_demo.py
```

想在浏览器里改代码？打开[第 4 讲的在线 Python 编辑器](04-text-computing.md#day4-editor)。它演示的是分词和词频，和本节脚本不是同一个实验。

## 8. 研究型思考

假设你想研究“校园公告与社区公告怎样提醒读者采取行动”：

1. 可以从哪些语言学层次进行比较？（词汇、句法、语义、语篇等）
2. 这些差异可以如何转化为可测量的指标？
3. 如果校园公告多是活动报名，社区公告多是停水提醒，你会怎样抽样，让两类公告的主题更可比？

建议尝试写出一个研究问题、一条可检验假设和至少三个候选指标。

## 推荐阅读

Jurafsky & Martin, *Speech and Language Processing*，第 1 章 Introduction。

[在线教材](https://web.stanford.edu/~jurafsky/slp3/)

<span id="after-lesson"></span>

## 学完后，选一条路

- **按大纲系统学：** [第 2 讲 · 语言的形式化表示](02-formalization.md)，把今天的切分和结构写成规则。
- **沿入门路线试学：** [第 3 讲 · 语料库与语言数据](03-corpus-design.md)，把一句话的观察扩展到一组样本。以后按大纲回补第 2 讲。

[查看完整学习路线](learning-guide.md#routes)
