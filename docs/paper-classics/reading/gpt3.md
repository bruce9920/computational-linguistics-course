---
hide:
  - navigation
search:
  boost: 0.4
---

# GPT-3：看了几个例子，究竟“学”到了什么？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Language Models are Few-Shot Learners*

Tom B. Brown 等 · NeurIPS 2020 · [正式发表版](https://proceedings.neurips.cc/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html) · [英文 PDF](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf)

[用同一道词义题比较三种提示](#three-prompts){ .paper-jump }

<span class="paper-scope">原文短引对读与中文精讲，非全文译稿。图表编号及页码按 NeurIPS 正式版，课程图由本站绘制。</span>

</div>

## 摘要 · 把“学会”和“训练”暂时拆开 { #no-gradient }

<div class="cl-parallel-pair" id="frozen">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=1">原文短引 · 第 1 页</a></p>
<p>GPT-3 is applied without any gradient updates or fine-tuning</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">对应中译</p>
<p>应用 GPT-3 时，不进行任何梯度更新或微调。</p>
</div>
</div>

读这半句时，别漏掉 *applied*。作者已经预训练了一个拥有 1750 亿参数的自回归语言模型。现在要问的是：**换到具体任务后，能否不再改参数，单凭输入里的例子改变回答？** “没有更新”限定的是这个阶段，并不表示模型从未训练。

## §2 · 只改示范，不改待答题 { #three-prompts }

[第 3 页四种设置](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=3)把微调单列为参照。其余三种设置的区别，是做题前看到了多少完整示范。课程把论文的设置换成一个汉语词义判断任务：

> 判断两句中的“打”是否同义，只回答“是”或“否”。
>
> ① 他打了一个电话。② 她给我打了个电话。

<div class="paper-lesson paper-mlm">
<div class="lesson-label">课程自绘 · 三个独立上下文，同一组参数</div>
<div class="flow">
<div class="flow-start">下面各列先给不同数量的示范，再放上面同一题</div>
<div class="flow-arrow">↓</div>
<div class="flow-many">
<div><strong>零样本</strong><span>不给示范</span></div>
<div><strong>单样本</strong><span>打球／打伞 → 否</span></div>
<div><strong>少样本</strong><span>打球／打伞 → 否</span><span>打鼓／打锣 → 是</span></div>
</div>
<div class="flow-arrow">↓</div>
<div class="flow-end">三次都要预测待答题的标签，示范不参与参数更新</div>
</div>
</div>

这里少样本用两条示范只是为了看清结构。原文不少任务用了 10–100 例，具体数量受任务和上下文长度制约。那两个“打电话”的句子虽然有两句，合起来却是**一道待答题**，并不算两个示范。

把已经给出标签的示范集合写成 $D_K$，待答题为 $x$，候选标签为 $y$。用课程记号表示，模型比较的是：

$$
p_{\theta}(y\mid D_K,x).
$$

参数 $\theta$ 不变，条件 $D_K$ 变了，概率当然可以不同。若把带标签的示范用于反向传播、更新 $\theta$，再用更新后的模型答题，才是另一种做法。**判断标准不是示范数量，而是示范去了哪里。**

<details><summary>假如单样本提示只答“否”，能推断模型不懂词义吗？</summary><p>不能。唯一一条示范也许只是诱导它重复最后一个标签。可以换成一条正例，再让两条示范对调次序。保持题目、标签和解码设置不变，记录每组结果。这样才能初步分辨语义判断、标签偏好和次序效应。</p></details>

## §2.4、§3 · 一条示范有时比没有更糟 { #results }

[第 4 页表 3.1](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=4)的 LAMBADA 要求在一段上下文后预测最后一个词。[第 5 页表 3.2](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=5)的 TriviaQA 考查事实问答。下面按论文各自的准确率列摘数，最后一列是课程复算。

| 基准 | 零样本 | 单样本 | 少样本 | 单样本减零样本 |
| --- | ---: | ---: | ---: | ---: |
| LAMBADA | 76.2% | 72.5% | 86.4% | −3.7 个百分点 |
| TriviaQA | 64.3% | 68.0% | 71.2% | +3.7 个百分点 |

相同大小、方向相反。原文为末词预测采用填空式提示，并提出一个可能解释：单个示范还不足以让模型辨认这种格式。作者在这里提出的是解释，不是已经控制变量证明的机制。也不能从另一列的困惑度直接减去准确率，两种指标连“越大越好”都不相同。

## §3.4 · 为什么要单独回看词义判断？ { #wic }

<div class="cl-parallel-pair" id="wic-result">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=7">原文短引 · 第 7 页</a></p>
<p>WiC is a notable weak spot with few-shot performance equivalent to random chance.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">对应中译</p>
<p>WiC 是一个明显的弱项，其少样本表现与随机猜测相当。</p>
</div>
</div>

在[第 7 页表 3.5](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=7)中找 WiC 的 *Accuracy* 列：少样本 GPT-3 为 49.4，微调过的 BERT-Large 为 69.6。WiC 要辨认同一个词在两个语境中是否同义，和本页的汉语例题属于一类问题。请注意：49.4 来自论文的英语基准，**不是**我们刚才两句汉语的实验结果。它也不能单独证明 BERT 的双向结构更好，因为训练方式、模型和数据都不同。

[第 2 页图 1.1](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=2)里一条上升的平均曲线很容易盖住这个例外。图中的 GPT-3 结果取自开发集，而表 3.5 报告测试集；图中参考线与曲线的关系，应当按图注限定来读。

## §4 · 零样本就意味着从没见过题吗？ { #leakage }

[第 7 页 §4](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=7)另做了污染检查。即使这次提示没有示范，预训练网页仍可能含有评测题。作者用与训练材料共享连续片段等规则筛出潜在重合样本，再比较过滤前后的得分。多数任务分数变化小，支持“这个筛查没发现普遍的大幅影响”，不支持“每道题都绝对没被见过”。

**留一道可复做的小题。** 取十组你自己造的词义例句，预先写好判断标准和标签。每题分别做零样本、正例在前、负例在前三次测试；后两次只换次序。先记录哪几题因次序而翻转，再看总正确数。总分相同不代表答错的是同一批题。

下一篇 [InstructGPT](instructgpt.md) 则把人的示范与排序送进训练，真正改变参数。

[返回 20 篇经典论文](../index.md)
