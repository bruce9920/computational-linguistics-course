---
description: 从抽样、标注和划分数据入手构建语料库，手算 Cohen’s κ，识别代表性不足和来源泄漏。
---

# 第三讲：语料库语言学与语言数据的构建

<div class="cl-lesson-hero">
  <div class="cl-eyebrow">DAY 03 · MODULE 01</div>
  <h2>语言材料如何成为可信的研究数据？</h2>
  <p>目标总体、抽样与代表性、标注一致性、数据泄漏和可复现性。</p>
  <div class="cl-meta"><span>40–45 分钟</span><span>理论 · 互动 · Python 实验</span><span>先修：Day 01–02</span></div>
</div>

## 本课学习目标

学完后，你应能：区分**目标总体、抽样框、样本**；解释为何大语料不必然有代表性；计算观察一致率与 Cohen's κ；识别来源泄漏；制定初步的对照语料收集方案。

| 学习环节 | 时间 |
|---|---:|
| 语料库与抽样 | 12 分钟 |
| 标注及一致性 | 10 分钟 |
| 数据质量与分组划分 | 6 分钟 |
| 实践和测验 | 12–17 分钟 |

## 一、语料库不等于一个巨大的文本文件

**语料库（corpus）** 是为了明确目标系统收集、组织和记录的语言材料集合，可以是文字、转写语音或其他语言数据。语料往往含文体、作者、来源、时间、采集和标注等元数据。

例如比较两家图书馆在通知中使用“请”的频率。甲馆样本全是闭馆公告，乙馆样本全是活动邀请。图书馆和通知类型同时变化，即使观察到频率差异，也难以判断各自的影响。

![从语言研究问题到语料分析的流程](assets/images/day3-pipeline.svg)

一套可靠的语料研究至少要回答：研究对象是谁？哪些材料有机会被采集？为什么这些材料可以支持结论？如何复核采集和处理过程？

## 二、目标总体、抽样框与样本

| 概念 | 含义 | 图书馆公告示例 |
|---|---|---|
| 目标总体 | 希望将结论推广至的对象 | 某市公共图书馆一年内发布的公告 |
| 抽样框 | 实际有机会被抽中的材料 | 可检索的图书馆官网公告档案 |
| 样本 | 实际进入分析的材料 | 按月份和公告类型抽取的 300 条公告 |

即使在数据库里随机抽样，也不能自动代表**数据库之外**的材料。抽样框的覆盖偏差无法仅靠增大样本量解决。

### 三类抽样思路

- **便利抽样**：优先选择易获取的材料，便捷但可能系统性偏倚。
- **简单随机抽样**：在明确的抽样框中让抽样单位有相同概率入样。
- **分层抽样**：按体裁、学科、年代等分层，在层内抽取。

分层抽样又分为**等额分层**与**按比例分层**。前者方便分析小类别，后者在抽样框内更接近层级比例。要据等额分层样本估计总体比例，常需按照入样概率加权。

### 互动实验：保持样本量，改变抽样方案

教学设定：抽样框里有新闻 12 篇、学术 6 篇、社交 6 篇，每次抽样 12 篇。以下只是用于展示比例的确定性示例，**不是实际随机采样结果**。

<span id="sampling-demo"></span>

<div class="cl-widget" data-cl-widget="day3-sampling">
  <div class="cl-widget-heading">比较三种抽样构成</div>
  <label for="day3-sample-mode" class="cl-field-label">选择抽样策略</label>
  <select id="day3-sample-mode" class="cl-input" data-cl-sample-choice>
    <option value="convenience">便利抽样（全部来自新闻）</option>
    <option value="proportional">按抽样框比例分层</option>
    <option value="balanced">等额分层</option>
  </select>
  <div data-cl-sample-bars class="cl-sampling-bars"></div>
  <p data-cl-sample-result class="cl-feedback" aria-live="polite"></p>
  <p class="cl-muted">等额文档数 ≠ 等额词数 ≠ 对总体具有代表性。</p>
</div>

![同一样本量下的不同体裁构成示意](assets/images/day3-sampling.svg)

## 三、确定分析单位与元数据

“每种体裁 100 篇文章”不等于“每种体裁 10 万字”。不同文章长度悬殊，按文档数量平衡的语料，按字词数量计算仍可能不平衡。

研究前必须说明**分析单位**：文档、句子、词、作者还是说话人？同一作者写出的一百句话，也不能简单当作一百位独立作者的数据。

建议最少记录以下字段：

| 字段 | 作用 |
|---|---|
| doc_id | 唯一文档编号，检测重复 |
| source_id | 来源或文档群组，避免交叉泄漏 |
| genre | 文本体裁，支持分层比较 |
| collected_at | 采集时间，跟踪语料版本 |
| text | 文本内容（注意授权和隐私） |
| annotation | 标注结果及标注指南版本 |

真实研究还应保存文本许可、来源、清洗日志和必要的数据版本信息。

## 四、标注不是简单地贴标签

**语言标注（annotation）** 将语言现象操作化为明确类别。词性、词边界、实体、句法关系、情感和篇章关系都可以成为标注对象。

一个可用的标注方案应有：标签定义、典型例子、边界反例、不可判定情形、双人试标与争议仲裁。标注者不一致，有时说明指南需要修订，并不只是“其中一人做错了”。

![独立双标与分歧仲裁过程](assets/images/day3-annotation.svg)

### 观察一致率与 Cohen's κ

两位标注者的观察一致率：

$$
P_o=\frac{\text{标注一致的项目数}}{\text{标注项目总数}}
$$

对两个名义类别（本例为 POS / NEG），基于各自标签边际频率的偶然预期一致率是：

$$
P_e=p_A(\mathrm{POS})p_B(\mathrm{POS})+
p_A(\mathrm{NEG})p_B(\mathrm{NEG})
$$

Cohen's κ 定义为：

$$
\kappa=\frac{P_o-P_e}{1-P_e}
$$

κ 考虑了类别边际分布所预测的偶然一致，但**较高的 κ 值并不意味着标注结果一定正确**，它反映的是两位标注者之间超出偶然预期的一致程度，而不是标注结果本身的真实性。

需要注意一种特殊情况：如果两位标注者对所有项目都只使用同一个类别（例如，两人均将全部项目标记为 POS），那么 $P_e=1$，此时 κ 公式的分母 $1-P_e=0$，Cohen's κ 无法定义。若两位标注者分别将所有项目标记为不同类别，则 $P_e=0$，κ 仍然可以计算。

### 互动：亲自调整两位标注者的标签

以下 8 条演示文本是人工构造的课堂材料，**不是某个真实标注实验的结果**。点击 POS 或 NEG 可以切换标签，实时观察三项指标如何变化。

<div class="cl-widget" data-cl-widget="day3-agreement">
  <div class="cl-widget-heading">标注一致性计算器</div>
  <div data-cl-agreement-table class="cl-agreement-table"></div>
  <div class="cl-agreement-results">
    <div><small>观察一致率 Po</small><strong data-cl-po>—</strong></div>
    <div><small>偶然一致率 Pe</small><strong data-cl-pe>—</strong></div>
    <div><small>Cohen's κ</small><strong data-cl-kappa>—</strong></div>
  </div>
  <p class="cl-feedback" data-cl-agreement-notice aria-live="polite"></p>
  <button type="button" class="cl-button" data-cl-agreement-reset>恢复初始标签</button>
</div>

当标签高度不平衡时，κ 的变化可能与你对“八条中有几条一致”的直觉不同。对有序标签、多标注者或跨度标注，应考虑不同的测量设计和一致性指标。

## 五、数据泄漏：训练集与测试集不独立

假设把同一篇论文拆成十个句子后按句子随机分配训练/测试集。模型可能在训练集见过相同作者、相同术语和近似表达，因而取得看似很高的测试分数。

如果研究目的是**泛化到未见作者**，应按作者分组；泛化到未见来源则可按来源分组；时间预测任务可能需要时间分割。

本课 Python 实验演示按照 source_id 进行训练/测试划分，它只减少这种特定泄漏风险，不保证彻底排除所有数据泄漏。

## 六、编程实践：读取、抽样、计算 κ、划分数据

本课提供 12 条**人工编写的演示文本**，新闻、学术、社交各 4 条。示例标签不应被当成真实情感标注的金标准。

- [演示 CSV 数据](https://github.com/bruce9920/computational-linguistics-course/blob/main/datasets/day03_demo.csv)
- [完整 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/corpus/corpus_lab.py)
- [Jupyter Notebook](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/03-corpus-lab.ipynb)

在项目根目录运行：

~~~bash
python src/corpus/corpus_lab.py
~~~

程序会检查字段和重复 ID、固定随机种子实施**每体裁 2 条**的等额分层抽样、计算 κ、按 source_id 拆分数据，并验证组别没有交叉。


### 可复现实验：从真正的演示 CSV 抽取文档 ID

前面的条形图是固定体裁比例示意，不涉及真正的随机抽取。这里使用仓库中 12 条**人工编写的教学文档**，在每个体裁中不放回抽取。调整数量和种子后，观察入选文档的变化。

<div class="cl-widget" data-cl-widget="day3-draw">
  <div class="cl-widget-heading">分层随机抽样模拟器</div>
  <div class="cl-button-row">
    <label class="cl-field-label" for="cl-draw-count">每层抽取</label>
    <select class="cl-input cl-compact-select" id="cl-draw-count" data-cl-draw-count>
      <option value="1">1 篇</option><option value="2" selected>2 篇</option>
      <option value="3">3 篇</option><option value="4">4 篇</option>
    </select>
    <label class="cl-field-label" for="cl-draw-seed">随机种子</label>
    <input class="cl-input cl-compact-select" id="cl-draw-seed" type="number" min="0" max="999999" step="1" value="2026" data-cl-draw-seed>
    <button type="button" class="cl-primary" data-cl-draw-run>重新抽样</button>
  </div>
  <div class="cl-result" data-cl-draw-results aria-live="polite">点击“重新抽样”查看各层文档。</div>
  <p class="cl-muted">这里的 JavaScript 和 Python 使用不同随机数算法，**即使种子相同，也不保证抽中相同的文档 ID**。固定种子在同一演示程序中可重现结果。</p>
</div>

## 七、课堂测验

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B">
    <h4>1. 从某数据库随机抽取 500 篇文章，能保证代表所有中文文章吗？</h4>
    <button type="button" data-option="A">A. 能，因为用了随机抽样</button>
    <button type="button" data-option="B">B. 不一定，抽样框可能没有覆盖目标总体</button>
    <button type="button" data-option="C">C. 能，因为超过 100 篇</button>
    <button type="button" data-option="D">D. 不能，因为语料不适合随机抽样</button>
    <p class="cl-explanation" hidden>随机化通常无法修正抽样框外材料完全没有入选机会的问题。</p>
  </section>
  <section class="cl-question" data-correct="C">
    <h4>2. 每种体裁各采集 100 篇文章，真正保证了什么？</h4>
    <button type="button" data-option="A">A. 各类总词数相等</button>
    <button type="button" data-option="B">B. 完全符合目标总体比例</button>
    <button type="button" data-option="C">C. 各类文档数量相同</button>
    <button type="button" data-option="D">D. 不存在作者偏差</button>
    <p class="cl-explanation" hidden>文档数量、文本长度、作者数量和总体比例是不同的量。</p>
  </section>
  <section class="cl-question" data-correct="D">
    <h4>3. 两位标注者有 80% 一致，为何还要考察 κ？</h4>
    <button type="button" data-option="A">A. 因为一致率无法计算</button>
    <button type="button" data-option="B">B. 因为 κ 能证明标签正确</button>
    <button type="button" data-option="C">C. 因为 80% 不能作为统计量</button>
    <button type="button" data-option="D">D. 因为一致率没有修正边际标签分布导致的预期一致</button>
    <p class="cl-explanation" hidden>κ 引入偶然预期一致率，仍要结合类别比例与任务特点解释。</p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>4. 同一作者的文章随机出现在训练集和测试集，可能导致什么？</h4>
    <button type="button" data-option="A">A. 训练必然失败</button>
    <button type="button" data-option="B">B. 作者相关信息泄漏，测试表现可能虚高</button>
    <button type="button" data-option="C">C. 模型一定预测作者姓名</button>
    <button type="button" data-option="D">D. 文本越多越不会泄漏</button>
    <p class="cl-explanation" hidden>若目标是泛化到未见作者，必须将同一作者的数据作为一个分组。</p>
  </section>
  <section class="cl-question" data-correct="C">
    <h4>5. 比较两家图书馆的闭馆通知，哪种抽样方式更能控制闭馆原因？</h4>
    <button type="button" data-option="A">A. 甲馆只取节假日闭馆，乙馆只取设备维修闭馆</button>
    <button type="button" data-option="B">B. 只增加乙馆通知数量</button>
    <button type="button" data-option="C">C. 按同一节假日配对抽取两馆的闭馆通知</button>
    <button type="button" data-option="D">D. 比较两个网站的加载时间</button>
    <p class="cl-explanation" hidden>以同一节假日配对，可以控制闭馆原因和日期。还可以记录发布渠道与通知模板。</p>
  </section>
  <div class="cl-quiz-actions"><button type="button" class="cl-primary" data-cl-check>检查答案</button><button type="button" class="cl-button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 5</p>
</div>

## 八、课后研究题

设计一个“两家图书馆的闭馆通知语料库”，用 150–250 字写出：研究问题、目标总体、抽样框、分析单位、配对规则、元数据、混杂控制和数据划分方式。

**一个关键追问**：如果某家图书馆只存档官网通知，另一家同时保留公众号通知，你会怎样记录渠道并处理重复发布？

## 推荐阅读

- Biber, D. (1993). *Representativeness in Corpus Design*. Literary and Linguistic Computing, 8(4), 243–257.
- Cohen, J. (1960). *A Coefficient of Agreement for Nominal Scales*. Educational and Psychological Measurement, 20(1), 37–46.
- [Universal Dependencies Annotation Guidelines](https://universaldependencies.org/guidelines.html)。

[上一课](02-formalization.md) · [系统学与试学都接这里：第 4 讲 · 分词与计数](04-text-computing.md) · [24 周课程大纲](course-outline.md)
