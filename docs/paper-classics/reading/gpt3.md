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

**把“打球／打伞 → 否”和“打鼓／打锣 → 是”对调一下，模型会不会改答案？** 纸面上给的信息没变。如果它改口了，能不能说它刚才根本没学会？带着这道汉语题，先看论文把哪些东西固定下来，再去找一项与标题的乐观印象不完全一致的结果。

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

从[第 17 篇的 Transformer 翻译模型](transformer.md#architecture)走到 GPT-3，要把图上的两条路换成一条。GPT-3 采用自回归的 Transformer 架构，提示、示范、待答题和输出排成同一串。预测答案时，前面的示范也是可读的左文，不需要另一个编码器把它们送进来。[正式版第 3 页 §2.1](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=3)还交代了两个容易被省略的设计：稠密注意力与局部带状稀疏注意力交替使用；作者从 1.25 亿到 1750 亿参数训练了八种规模，才能比较规模与示范效果的关系。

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

这里少样本用两条示范只是为了看清结构。“打鼓／打锣”按“敲击乐器”这个义项记为同义；若按固定搭配而非义项来判，题目的标准就变了。原文不少任务用了 10–100 例，具体数量受任务和上下文长度制约。那两个“打电话”的句子虽然有两句，合起来却是**一道待答题**，并不算两个示范。

把已经给出标签的**有序**示范序列写成 $D_K$，待答题为 $x$，候选标签为 $y$。用课程记号表示，模型比较的是：

$$
p_{\theta}(y\mid D_K,x).
$$

参数 $\theta$ 不变，条件 $D_K$ 变了，概率当然可以不同。若把带标签的示范用于反向传播、更新 $\theta$，再用更新后的模型答题，才是另一种做法。**判断标准不是示范数量，而是示范去了哪里。**

<details><summary>假如单样本提示只答“否”，能推断模型不懂词义吗？</summary><p>不能。唯一一条示范也许只是诱导它重复最后一个标签。可以换成一条正例，再让两条示范对调次序。保持题目、标签和解码设置不变，记录每组结果。这样才能初步分辨语义判断、标签偏好和次序效应。</p></details>

## 同一组参数，为什么答案能翻转？ { #two-labels }

留意最后一格。在“答案：”后面接什么，取决于模型读到这里时的表示 $h$。示范位置变了，左文中的位置编码和可见关系也变了；即使所有投影矩阵原封不动，得到的 $h$ 仍可能变。为了把这句话算清，假设我们只允许输出“是”和“否”，二者各占一个词元。再把隐藏向量压成两维，固定一个把两维分别当作两个标签分数的输出层。

<div class="paper-lesson paper-mlm">
<div class="lesson-label">课程自绘 · 两条提示共用一套输出层</div>
<div class="flow">
<div class="flow-many" style="grid-template-columns:repeat(2,minmax(0,1fr))">
<div><strong>甲：先否后是</strong><span>最后一格 h = (2, 1)</span><span>是、否的分数为 2、1</span></div>
<div><strong>乙：先是后否</strong><span>最后一格 h = (1, 2)</span><span>是、否的分数为 1、2</span></div>
</div>
<div class="flow-arrow">↓ 只在两个候选里归一化</div>
<div class="flow-end">甲选“是”，乙选“否”。变的是这次计算出的表示，不是输出层。</div>
</div>
</div>

甲给“是”的条件概率是 $e^2/(e^2+e^1)\approx0.731$，乙给它的概率是 $e^1/(e^1+e^2)\approx0.269$。这是一个**设定了两种隐藏表示的反例**，只说明固定参数不保证回答不变；并没有测量 GPT-3，也没证明它一定随最后一个标签走。若开放整个词表，分母还应包含其他候选；若答案跨多个词元，还得逐个计算条件概率。

<details><summary>反过来想：如果交换顺序后答案没变，模型一定没利用示范吗？</summary><p>也不能这样推断。两个概率可能从 0.91 变到 0.55，最高分标签仍是“是”。即便概率没变，也可能两种顺序都传递了有用的分类标准。还需要无示范的对照。</p></details>

## §2.4、§3 · 一条示范有时比没有更糟 { #results }

[第 4 页表 3.1](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=4)的 LAMBADA 要求在一段上下文后预测最后一个词。[第 5 页表 3.2](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=5)的 TriviaQA 考查事实问答。下面按论文各自的准确率列摘数，最后一列是课程复算。

| 基准 | 零样本 | 单样本 | 少样本 | 单样本减零样本 |
| --- | ---: | ---: | ---: | ---: |
| LAMBADA | 76.2% | 72.5% | 86.4% | −3.7 个百分点 |
| TriviaQA | 64.3% | 68.0% | 71.2% | +3.7 个百分点 |

**先记下两次减法为什么一负一正。** 若把两列变化简单平均，恰好是 0。这个人造平均数会让人以为“一条例子什么也没改变”。实际上同一套示范策略在不同任务上的效果可能相反，况且任务本身也换了。原文为末词预测采用填空式提示，并提出一个可能解释：单个示范还不足以让模型辨认这种格式。作者在这里提出的是解释，不是已经控制变量证明的机制。也不能从另一列的困惑度直接减去准确率，两种指标连“越大越好”都不相同。

再读[§2.4 的取样说明](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=4)。作者通常从相应任务的训练集抽示范；LAMBADA 没有可用的监督训练集，于是从开发集抽，放到测试题前。这解释了为什么论文里可以同时出现“用了训练集样本”和“没有更新参数”。样本是被读进提示的。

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

**动手读图。** 把手指固定在图 1.1 的同一个模型规模上，比较不同示范数的结果；再固定示范数，比较模型规模。前者在问“同一个模型多看几例如何”，后者才在问“扩大模型如何”。图里的 32 指每项任务放 32 个例子，不是把整个 SuperGLUE 的 256 个例子拼进一道题。再回表 3.5：少样本 GPT-3 的综合分 71.8 高于微调 BERT-Large 的 69.0，WiC 上却低了 $69.6-49.4=20.2$ 个百分点。**在这里选模型做词义判断，先看任务列，比照着综合榜选更有根据。**

## §4 · 零样本就意味着从没见过题吗？ { #leakage }

[第 7 页 §4](https://proceedings.neurips.cc/paper_files/paper/2020/file/1457c0d6bfcb4967418bfb8ac142f64a-Paper.pdf#page=7)另做了污染检查。即使这次提示没有示范，预训练网页仍可能含有评测题。正文用 13-gram 作概括：把一串连续 13 个词当成一个比对单位，看训练材料里能否找到同样的一串。这里的 13 指词数，不是字母数，也不是示范数。

[长版附录 C，第 43–44 页](https://arxiv.org/pdf/2005.14165#page=43)把两次操作分得更细：训练前曾尝试按连续 13 个词过滤，忽略大小写和标点，按空白切词；事后检查测试集重合时，窗口长度随数据集调整，非合成任务用 8 至 13 个词。两份材料也可能只是引用了同一句话，因此还要比较排除重合样本前后的得分。多数任务分数变化小，支持“这个筛查没发现普遍的大幅影响”，不支持“每道题都绝对没被见过”。

## 复做：总正确数不变，算稳定吗？ { #order-probe }

用开头的两条示范，固定模型版本、解码设置和判义标准，每题都从空白上下文开始。除了无示范这一组，再做先否后是、先是后否两组。**只比后两组**，才是单独调换顺序。下面是一份虚构记录，用来练习统计；词组是对完整语境的简写。

| 目标词“打”的语境 | 参考 | 先否后是 | 先是后否 |
| --- | --- | --- | --- |
| 打电话／打个电话 | 是 | 是 | 否 |
| 打水／打毛衣 | 否 | 是 | 否 |
| 打哈欠／打了个哈欠 | 是 | 是 | 是 |
| 打车／打牌 | 否 | 否 | 否 |

<details><summary>分别算准确率和翻转率。哪一项能暴露问题？</summary><p>两组都答对 3/4，准确率都是 75%。但第一题由对变错，第二题由错变对，翻转率是 2/4＝50%。调换次序带来的两次变化在总分里抵消了。正式做时要增加题目和示范组合，保留每次输出；如果解码带随机性，还要重复同一个提示，估计不换顺序时本来会翻转多少。</p></details>

**延伸阅读。** [Jay Alammar 的 GPT-3 可视化](https://jalammar.github.io/how-gpt3-works-visualizations-animations/)适合追踪前文如何进入下一词预测。想把课首的猜想变成研究问题，读 [Zhao 等的提示校准实验](https://proceedings.mlr.press/v139/zhao21c.html)和 [Lu 等的示范顺序实验](https://aclanthology.org/2022.acl-long.556/)。这是 2021、2022 年的后续研究，不能把它们的结论写回 2020 年的原论文。

下一篇 [InstructGPT](instructgpt.md) 则把人的示范与排序送进训练，真正改变参数。

[返回 20 篇经典论文](../index.md)
