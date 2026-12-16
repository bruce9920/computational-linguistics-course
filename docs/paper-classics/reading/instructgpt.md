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

## §3.4 · 训练出奖励模型后，谁还需要学习？ { #ppo }

奖励模型给出评价，生成模型仍须学会更常产生高分回答。论文从监督微调得到的策略出发，用近端策略优化（PPO）更新它，同时在每个词元上约束新策略与监督微调策略的偏离。只追逐代理分数，可能让模型利用评分漏洞。

原文还区分 PPO 与 **PPO-ptx**：后者混入预训练任务的梯度，意在缓解部分公共任务上的退步。除非特别说明，论文中的 InstructGPT 指后者。这与[GPT-3 的上下文示范](gpt3.md#three-prompts)恰好相反：这里确实发生了参数更新。

## §4.1 · 85% 和 71% 的对手不一样 { #results }

先看[第 2 页原图 1](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=2)和[第 7 页原图 3、§4.1](https://proceedings.neurips.cc/paper_files/paper/2022/file/b1efde53be364a73914f58805a001731-Paper-Conference.pdf#page=7)。图上的共同参照是 **175B 的监督微调模型**；正文还给出直接比较，不能把两种读法混成同一个胜率：

| 读哪一处 | 比较对象 | 应怎样表述 |
| --- | --- | --- |
| 图 1、图 3 | 共同参照为 175B SFT | 看每个模型与同一基准相比的偏好胜率 |
| §4.1 正文 | 175B InstructGPT 对 GPT-3 | 标注者偏好前者的比例为 85% ± 3% |
| §4.1 正文 | 175B InstructGPT 对少样本提示的 GPT-3 | 偏好前者的比例为 71% ± 4% |

如果把后两行的数相减得到 14 个百分点，它并不是“换了提示后 GPT-3 自己的准确率提高 14 个百分点”。这是两个不同对手与同一模型的配对偏好结果，评价单位是**哪份回答更受偏好**，不是每句中事实正确的个数。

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

[返回 20 篇经典论文](../index.md)
