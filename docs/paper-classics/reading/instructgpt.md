---
hide:
  - navigation
search:
  boost: 0.4
---

# InstructGPT：偏好两条回答中的一条，怎样成为训练信号？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Training language models to follow instructions with human feedback*

Long Ouyang 等 · NeurIPS 2022 · [正式发表版](https://proceedings.neurips.cc/paper_files/paper/2022/hash/b1efde53be364a73914f58805a001731-Abstract.html) · [英文 PDF](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf)

[手算原文式 (1) 的一对回答](#pairwise){ .paper-jump }

<span class="paper-scope">原文短句对读与中文精讲，非全文译稿。页码和式号按 NeurIPS 正式版。流程图、教学例句与演算为课程自制。</span>

</div>

**批改一份摘要，你可以替学生重写一遍，也可以只圈出两份里写得更好的一份。** 哪一种反馈告诉他该写什么？哪一种只告诉他两份答案谁更好？InstructGPT 把两种反馈都用上了，但它们并不交给同一个模型、做同一道题。

## 摘要 · 预测下一个词和听懂要求之间差了什么？ { #motivation }

<div class="cl-parallel-pair" id="intent">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=1">原文短引 · 第 1 页</a></p>
<p>Making language models bigger does not inherently make them better at following a user’s intent.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">对应中译</p>
<p>增大语言模型的规模，并不会自然地让它们更善于遵循用户意图。</p>
</div>
</div>

假设要求是：“用一句话概括通知，不要补充日期。通知：因维修，阅览室暂停开放。” 可能得到：

- **甲**：阅览室因维修暂停开放。
- **乙**：阅览室因维修暂停开放，下周一恢复开放。

乙在文体上很像一则完整通知，可“下周一”没有依据，且违反了明确约束。预训练关心什么文字很可能接在前文后面，用户关心的却是有没有按要求办事。论文要做的是收集能表达后一个区别的训练信号。

## §3.1 · 区分示范、排序和奖励 { #three-steps }

[看第 4 页原图 2](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=4)，再读[第 5 页三步方法](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=5)。沿着“人要做什么、哪个模型会更新”这两条线看：

<div class="paper-lesson paper-mlm">
<div class="lesson-label">课程自绘 · 用同一条通知走过三步</div>
<div class="flow">
<div class="flow-start"><strong>① 示范</strong><span>人写出理想答案甲 → 微调生成模型 SFT</span></div>
<div class="flow-arrow">↓ 让模型产生多个候选</div>
<div class="flow-start"><strong>② 比较</strong><span>人判断甲优于乙 → 训练奖励模型 RM</span></div>
<div class="flow-arrow">↓ 奖励模型给新回答打分</div>
<div class="flow-end"><strong>③ 优化</strong><span>用 PPO 更新生成策略，并约束它偏离 SFT 的程度</span></div>
</div>
</div>

第一步，人写的是**完整答案**，模型练习照着写。第二步，人交的是**候选之间的相对次序**，奖励模型学着打分，不负责在对话框中替用户写摘要。第三步，负责写摘要的模型才依据这种打分更新。上图为教学连贯使用同一提示；论文的示范、排序和策略训练数据并不要求逐条相同。

### 追踪甲后面的那个句号 { #supervision }

设甲和乙写到“暂停开放”为止完全相同。下一步，甲写句号，乙写逗号补日期。为便于手算，把两种标点各当作一个词元。在**监督微调**里，甲是示范；写到这里时，正确的下一词元就是句号。若模型原先给句号的概率是 0.25，这一格的负对数损失为 $-\ln(0.25)\approx1.386$；假如后来升到 0.75，损失便降至约 0.288。模型在示范的每个回答位置都能得到这样的训练信号。这里不需要先写出错误答案乙。

但若人只在两篇长摘要间选了甲，他**没有指出**哪个位置最关键，更没有逐个标出乙中哪些字不该写。于是第二步另练一个打分器。对照[§3.4 第 6 页](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=6)：论文的奖励模型用 60 亿参数，输入是提示和一份完整回答，输出是**一个数**。1750 亿参数的生成模型并不需要搭配同样大小的打分器。

## §3.4 · 只知道甲比乙好，不知道好几分，怎么训练？ { #pairwise }

[原文式 (1) · 第 6 页](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=6)。令 $x$ 为提示，$y_w$ 是人偏好的回答，$y_l$ 是另一条。奖励模型给出标量分数 $r_\theta$。把式 (1) 里的一对比较拆开，先算分差：

$$
\Delta=r_\theta(x,y_w)-r_\theta(x,y_l).
$$

再用 sigmoid 把分差变成模型预测的偏好概率，用负对数衡量这一次判断的损失：

$$
P(y_w\succ y_l\mid x)=\frac{1}{1+e^{-\Delta}},
\qquad \ell=-\log P.
$$

下表全是**课程假设值**，取自然对数。人始终选甲，变化的是奖励模型打出的分数。

| 甲分 | 乙分 | 分差 | 模型预测人选甲的概率 | 这一对的损失 |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0.500 | 0.693 |
| 2 | 0 | 2 | 0.881 | 0.127 |
| 0 | 2 | −2 | 0.119 | 2.127 |

第三行模型很有把握却与人相反，损失最大。把第二行的 2、0 改成 102、100，结果一点不变。可见训练信号首先约束同一提示下的相对分差，**奖励 2 不是一个可以跨题解释的绝对质量等级**。

原文让标注者在同一提示下对 $K=4$ 到 $9$ 条回答排序。四条回答可拆成 $4\times3/2=6$ 对。按一题的全部比较求平均，就相当于把六项损失加起来再除以 6。六对共享提示和候选，并不等于六个互相独立的用户意见。

<details><summary>人把甲排第一、乙排第二、丙排第三、丁排第四，甲究竟提供几对比较？</summary><p>甲贡献三对：甲胜乙、甲胜丙、甲胜丁。另外是乙胜丙、乙胜丁、丙胜丁。没有任何一对规定甲必须多得两分。若打分器总是给较短的回答高分，这一题碰巧会奖对；下一题应加入“简短却漏掉维修原因”的候选，才能检验它有没有走捷径。</p></details>

## §3.4 · 训练出奖励模型后，谁还需要学习？ { #ppo }

奖励模型给出评价，生成模型仍须学会更常产生高分回答。论文从监督微调得到的策略出发，用近端策略优化（PPO）更新它，同时在每个词元上约束新策略与监督微调策略的偏离。只追逐代理分数，可能让模型利用评分漏洞。

**先弄清奖励从哪里来。** [§3.2 第 5 页](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=5)把第三步的数据单列出来：给生成模型一条提示，不再附人写的理想摘要。模型自己写完，固定住的奖励模型读完整段后给分。若这次输出比在相同前缀下预期的回报好，策略更新就倾向于提高产生这些选择的概率。这里的“预期”由另一个估计回报的函数帮助判断，不能把整句的原始分数直接当成每个字的好坏。

**再看为什么要留一份旧模型。** 设在“暂停开放”之后只准选句号或逗号。下面是课程自拟的二选一分布，不是论文实测。

| 选择 | 监督微调参照 $q$ | 当前策略 $p$ |
| --- | ---: | ---: |
| 句号 | 0.50 | 0.80 |
| 逗号 | 0.50 | 0.20 |

若只看到句号，你会算得 $\ln(0.8/0.5)\approx0.470$；若抽到逗号，则是 $\ln(0.2/0.5)\approx-0.916$。单次抽样的对数比可正可负。按当前策略的概率做加权平均，才是这一位置两个完整分布的 KL 散度：

$$
D_{\mathrm{KL}}(p\Vert q)=\sum_a p(a)\ln\frac{p(a)}{q(a)}.
$$

代入得 $0.8\times0.470+0.2\times(-0.916)\approx0.193$。如果两列完全一样，每项都是 0。可以把这一步理解为：在提高预期奖励的同时，偏离原来写法太多要付代价。**KL 约束的是分布变化，不能替我们查证“下周一”有没有来源。**

<details><summary>进阶：PPO 的“近端”和上面的 KL 惩罚是同一件事吗？</summary><p>不是。按常见的 PPO-Clip 来看，假如收集这一批样本时句号概率是 0.60，更新时成了 0.80，概率比是 1.33。若这次选择的优势为正、示例裁剪幅度为 0.2，那么这项替代目标超过 1.2 的部分不再额外奖励。它比较的是此次更新与采样时的策略，不是永远固定在 0.50 的监督微调参照。裁剪也不保证实际概率比一定不超过 1.2。这是算法教学例，并非复现论文超参数。</p></details>

原文还区分 PPO 与 **PPO-ptx**：后者混入预训练任务的梯度，意在缓解部分公共任务上的退步。除非特别说明，论文中的 InstructGPT 指后者。这与[GPT-3 的上下文示范](gpt3.md#three-prompts)恰好相反：这里确实发生了参数更新。

## §4.1 · 85% 和 71% 的对手不一样 { #results }

先看[第 2 页原图 1](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=2)和[第 7 页原图 3、§4.1](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=7)。图上的共同参照是 **175B 的监督微调模型**；正文还给出直接比较，不能把两种读法混成同一个胜率：

| 读哪一处 | 比较对象 | 应怎样表述 |
| --- | --- | --- |
| 图 1、图 3 | 共同参照为 175B SFT | 看每个模型与同一基准相比的偏好胜率 |
| §4.1 正文 | 175B InstructGPT 对 GPT-3 | 标注者偏好前者的比例为 85% ± 3% |
| §4.1 正文 | 175B InstructGPT 对少样本提示的 GPT-3 | 偏好前者的比例为 71% ± 4% |

如果把后两行的数相减得到 14 个百分点，它并不是“换了提示后 GPT-3 自己的准确率提高 14 个百分点”。这是两个不同对手与同一模型的配对偏好结果，评价单位是**哪份回答更受偏好**，不是每句中事实正确的个数。

**如果关心的是乙多编了一句，应该看哪张图？** 回到[第 7 页图 4](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=7)，找到“遵守显式约束”和“编造信息”两列。前一项希望升高，后一项希望降低。这里展示的是跨模型规模的平均行为，不能把某根柱子直接当作 1750 亿参数版本的事实准确率。

还可以看[第 8 页图 5b](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=8)：灰色只要求真实，彩色同时要求真实和有信息量。“我不知道”有时避免了胡编，却没有完成解释。论文也报告 13 亿参数的 PPO-ptx 在这个比较上略逊于同规模 GPT-3。读到偏好胜率提高，应追问自己关心的具体行为是否也改善了。

## §4.3、§5 · 顺从错前提，也可能答错 { #limitations }

<div class="cl-parallel-pair" id="simple-mistakes">
<div class="cl-parallel-pane" lang="en">
<p class="cl-parallel-label" lang="zh-CN"><a href="https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=9">原文短引 · 第 9 页</a></p>
<p>InstructGPT still makes simple mistakes.</p>
</div>
<div class="cl-parallel-pane" lang="zh-CN">
<p class="cl-parallel-label">对应中译</p>
<p>InstructGPT 仍会犯简单的错误。</p>
</div>
</div>

在[第 9 页 §4.3](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=9)，作者提醒模型有时会照单全收错误前提。把课首提示改成“请概括这条下周一恢复开放的通知”，但通知正文仍只说暂停开放。此时一句流畅地承诺恢复日期的话，可能是在顺从问题里的暗示，而没有核实原文。

<details><summary>自检：如果多数人偏好甲，能说它的事实精确率一定更高吗？</summary><p>不能。偏好还会受简洁程度、语气和遵守指令影响。要检验事实精确率，必须另定证据源，拆开断言再逐条核验。例如“因维修暂停开放”有文本支持，“下周一恢复”则没有。后者并不因此被证明在现实中一定为假。</p></details>

[第 5 页 §3.2](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=5)还说明，这项工作中的提示超过 96% 为英语。把结果推广到中文学术写作之前，至少应对中文提示另作检验，并说清由哪一群读者判断“更好”。

## 做一次自己的配对评审 { #rating-practice }

仍以原通知为证据，把三项分开：**保留维修原因、说明暂停开放、不捏造日期**。现在加入丙“阅览室暂停开放”和丁“阅览室因维修暂停开放，恢复时间未提及”。不要先打总分，给四份摘要逐项勾选，再说哪两份最难排序。

<details><summary>核对：偏好排序能否唯一确定？</summary><p>按这三项，甲和丁都通过；乙未通过第三项，丙漏了第一项。甲更简洁，丁主动消除对日期的误会。若不约定简洁和解释哪个优先，两名认真评审仍可能选出不同的第一名。决定收集谁的偏好、用怎样的题目和准则，本身就在决定模型要学什么。</p></details>

**延伸阅读。** 对照 [OpenAI 的原团队解说](https://openai.com/index/instruction-following/)看为什么要另收用户提示；用 [Hugging Face 的 RLHF 图解](https://huggingface.co/blog/rlhf)分清生成模型与奖励模型；若只想弄清两份“旧策略”的区别，读 [Spinning Up 的 PPO-Clip 算例](https://spinningup.openai.com/en/latest/algorithms/ppo.html)。这些资料解释通用机制，论文的具体训练设置仍以 §3.4 为准。

[返回 20 篇经典论文](../index.md)
