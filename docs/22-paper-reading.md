# 第二十二讲 · 计算语言学论文阅读

**建议 40 分钟。** 有人读完一篇论文，把结论写成“子词模型更擅长翻译生词”。你在表里却发现，换了子词模型，有一列分数反而低了。应该改笔记，还是质疑论文？这一讲从这个问题开始，最后交一张能让同伴找到原始证据的阅读卡。

这是一堂读论文的方法课。想换一篇练习，去[论文导读专题](paper-library.md)，每篇都标出可直接核对的原文位置。

## 一、第一遍：把“生词”拆成两个问题（6 分钟）

打开 Sennrich、Haddow 和 Birch 的 [Neural Machine Translation of Rare Words with Subword Units](https://aclanthology.org/P16-1162/)（ACL 2016）。先看摘要和[表 2，第 1720 页](https://aclanthology.org/P16-1162.pdf#page=6)，暂时跳过看不懂的算法符号。论文研究的是：神经机器翻译系统的词表有限，遇到生僻的复合词和人名，能否通过更小的单位来翻译？

想象训练文本里有“读书”“读者”“研讨会”，却没有“读书会”。“读者”出现一次，“读书会”一次也没有。若把两者都叫生词，就无法分清系统遇到的是**证据稀少**还是**从未见过整词**。这是中文类比；论文实际做的是英语译德语、英语译俄语。

| 表中列名 | 作者的操作定义 | 读表时容易犯的错 |
|---|---|---|
| rare | 不在训练语料频次最高的 50,000 个词之内 | 把它等同于“出现恰好一次” |
| OOV | 在训练文本中没有出现过的词 | 把它等同于“在模型词表之外的词” |

一个词在训练语料中出现过，仍可能因为频率低而进不了模型词表。论文第 4.2 节脚注 12 专门区分了这两层。表中两个子集存在包含关系，不能把两列样本数相加，声称得到了生词总数。

## 二、第二遍：把方法变成一个能动手做的动作（8 分钟）

**基线**是用来判断改动有没有帮助的参照系统。WDict 按词处理，遇到词表外的形式时借助后备词典。BPE-J90k 在两种语言的词汇材料上联合学习子词合并规则。词被拆成若干可复用的符号后，系统才有可能利用在别处学到的片段。能拼出一个形式，仍不保证能把它翻译正确。

按[论文第 3.2 节](https://aclanthology.org/P16-1162.pdf#page=3)的思路手算一步。下表是自拟材料，省略词尾标记，只在词内数相邻符号对，按词频加权。

| 初始表示 | 频次 |
|---|---:|
| 读 书 会 | 3 |
| 读 书 人 | 2 |
| 读 者 | 4 |

先列出每个相邻对的计数。如果只允许合并一次，哪个符号对先合并？合并后，测试词“读书节”怎样表示？假定“节”是已知字符。

??? note "核对合并过程"
    “读 书”出现 3 + 2 = 5 次，“书 会”3 次，“书 人”2 次，“读 者”4 次。先合并“读 书”，测试词变为“读书 / 节”。这里的合并准则是频率。一次碰巧得到词素边界，不能证明 BPE 在进行形态分析。

**选做 · 从论文到代码。** [用算法框的词表重实现 BPE](bpe-reimplementation.md)，再解释同一页示意图为什么给出了另一种切分。

## 三、第三遍：固定对照，再算差值（12 分钟）

只比同一测试集 newstest2015 上的八模型集成结果。BLEU 是依据译文与参考译文的多阶片段匹配并考虑长度惩罚的语料级分数；unigram F1 则关注单词重合的精确率与召回率。两者回答的问题不同。

| 英译德 · 表 2 | BLEU（ens-8） | 低频词 unigram F1（%） | 未见词 unigram F1（%） |
|---|---:|---:|---:|
| WDict | 24.2 | 36.8 | 36.8 |
| BPE-J90k | 24.7 | 41.8 | 33.6 |

每列都取“新系统减基线”。F1 按百分数列示，所以差值用**百分点**；BLEU 直接报分差。先算英译德，再打开[表 3，第 1722 页](https://aclanthology.org/P16-1162.pdf#page=8)，独立核对英译俄。如果只摘论文摘要中的最大增幅，能准确说出哪一个系统在什么条件下胜出吗？

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
<label for="day22-editor">读表复核：先预测各列正负，再运行</label>
<textarea id="day22-editor" class="cl-code-editor" data-text-code spellcheck="false">
# 数值依次是八模型集成 BLEU、低频词 F1、未见词 F1。
# 从原表抄录；这里计算行差，不是在本机训练翻译系统。
rows = {
    "英译德": ((24.2, 36.8, 36.8), (24.7, 41.8, 33.6)),
    "英译俄": ((22.8, 26.5, 6.6), (24.1, 29.7, 18.3)),
}
for direction, (base, new) in rows.items():
    print(direction)
    for name, x, y in zip(("BLEU 分", "低频词 F1 百分点", "未见词 F1 百分点"), base, new):
        print(name, f"{y-x:+.1f}")
</textarea>
<button type="button" class="cl-primary" data-text-run>运行 Python</button>
<pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

??? note "哪一句结论经得住检查？"
    英译德的差值依次为 +0.5 分、+5.0 和 −3.2 个百分点；英译俄依次为 +1.3 分、+3.2 和 +11.7 个百分点。两组的低频词 F1 都上升，未见词 F1 的变化方向却不同。表 2 中相对 WDict 提高 1.1 BLEU 的是 C2-50k（25.3），不是这里比较的 BPE-J90k。

## 四、用反例检验解释（8 分钟）

回到原文第 4.2 和 5.1 节。作者提到，遇到未见人名，直接复制原文在英译德时往往可行；英译俄时常要转写。这个解释值得检验。只比较两个语言方向还不够，因为语料、人名构成和其他语言差异也跟着变了。

**写一个能推翻自己解释的预测。** 在同一语言方向内，先让标注者只看源语和参考译文，将未见人名分成“可原样复制”和“需改写”两组，再比较两个系统。先写出预期在哪一组里子词系统的相对优势更大，再想一个不符合预测的结果。

??? note "一种回答"
    如果复制策略确实解释了部分差异，子词系统相对 WDict 的优势应在需改写组更大。若两组样本足够、判定标准稳定，却持续得到相反排序，就要重查解释。还要检查两组人名长度和出现语境是否可比。这个分组实验是课堂设计，不能写成作者报告的结果。

## 五、独立提交：六行阅读卡（6 分钟）

换用表 2 的 **C2-50k 与 WDict** 两行。限六行：研究问题；系统差别；数据、语言方向及模型数；两项指标和原始分数；包含一条反例的结论；一项可验证的替代解释。每个数都标页码、表号和列名。

??? note "交卡前检查"
    英译德八模型集成：低频词 F1 从 36.8% 到 40.5%，未见词 F1 从 36.8% 到 30.9%。若笔记写成“所有生词都获益”，读者只需查最后一列就能提出异议。表格只给点估计，不能据此宣称差异达到统计显著。

**选读。** 如果拿到两套系统的逐句译文，请保留相同原句的配对和文档编号。[先分清计分与抽样的单位](statistics-bridge.md#paired)。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B"><h4>英译德的低频词 F1 上升，能否直接断定未见词 F1 也上升？</h4><button type="button" data-option="A">能，两者都是生词</button><button type="button" data-option="B">不能，须单查未见词列</button><p class="cl-explanation" hidden>子集的变化方向可以和整体不同。表 2 中这两列恰好相反。</p></section>
  <section class="cl-question" data-correct="A"><h4>要复核原文的八模型集成 BLEU 分差，应该选哪两格？</h4><button type="button" data-option="A">同语言方向、同一测试集的两行 ens-8</button><button type="button" data-option="B">基线的 single 和新方法的 ens-8</button><p class="cl-explanation" hidden>后一种比较同时改变了模型数量，不能回答原来的问题。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[上一讲](21-llm-language-research.md) · [返回模块](modules/module-06.md) · [选一篇原典](paper-library.md#paths) · [下一讲：经典研究复现](23-replication.md)

**离线实验：** [Python 源码](assets/labs/22-paper-reading.py)。下载后用本地 Python 3 运行，无需第三方库。
