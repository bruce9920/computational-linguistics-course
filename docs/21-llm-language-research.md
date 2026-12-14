# 第二十一讲 · 大模型语言研究：答案、事实与引用

**建议 40–45 分钟。** 上一讲给定前缀“图书馆 / 周六”，算出模型续写“闭馆 / 。”的条件概率是 0.27。这不是图书馆周六实际闭馆的概率。本讲要核实一项更具体的说法：**哪一座馆、哪一天、几点闭馆，引用的文字能证明吗？** 读完两则自拟公告，就能手工完成一轮小型评价。本课不调用在线模型。

## 一、先把问题和证据固定下来

假设今天是周五，下面两份公告说的是同一周，均为本次练习的有效材料。文中的回答为人工编写，不能用来评价某款产品。

> **材料 A｜总馆公告。** 本周六总馆 9:00 开放，17:00 闭馆，当天不延时。
>
> **材料 B｜少儿馆公告。** 因设备检修，少儿馆本周六全天闭馆，周日恢复开放。

| 问题 | 待评价的回答 |
|---|---|
| Q1：总馆本周六几点闭馆？ | 总馆本周六开放〔A〕。总馆当天 20:00 闭馆〔B〕。入总馆须预约〔A〕。 |
| Q2：本周六少儿馆开放吗？ | 少儿馆本周六闭馆〔A〕。周日恢复开放。 |

在看回答前，先单独写出每个问题的参考答案，并列出允许的改写。例如“下午五点”和“17:00”等价，“下午”不够具体。若回答把两个不相容的时间都报出来，也不算答对。这样可以减少看到模型输出后临时放宽标准的风险。

## 二、一条答案有三种不同的检查单位

**整题。** 每道题先评核心问题是否答对。本例只问闭馆时刻和是否开放，额外信息另行核查。若任务要求所有附加说明也正确，应另设“整段无误”指标。不要悄悄更换口径。

**原子断言。** 一次只判断一件可核查的事。把代词、日期和地点补全，避免将“周日恢复开放”误记成总馆的安排。对照**全部指定材料**，标为支持（S）、矛盾（C）或证据不足（U）。划分规则如下：

| 情形 | 标签 | 核查动作 |
|---|---|---|
| 材料明确写出，或按上下文可以推出 | S | 摘出能支撑该断言的最小证据 |
| 材料对同一对象、时段和条件作出相反说明 | C | 写清冲突发生在哪个字段 |
| 材料未说明，或缺少推出结论所需的一环 | U | 指出还应查什么，不能直接判为假 |

**断言与引文的配对。** 另看回答**实际标出的来源**能否独立支持这条断言。材料真实存在、内容相关、能够证明结论，是三个不同要求。这里约定引文只对应紧挨着它的前一句，每个断言至多一个引文；没有引用时记为缺失。

## 三、手算：为什么一个分数不够

示范第 1 条：“总馆本周六开放”。材料 A 的开放时刻足以说明这一点，所以标 S，给出的 A 也支持它。第 2 条“总馆本周六 20:00 闭馆”与 A 的 17:00 冲突，所以标 C；引用 B 只涉及少儿馆，不能支持这条断言。

**独立标注。** 把下面三行抄到纸上，先遮住引文给断言判 S/C/U，再揭开引文核对支持关系。两轮判断相互独立。

| 编号 | 断言 | 实际引文 | 全部材料下的标签 | 该引文支持吗 |
|---|---|---|---|---|
| 3 | 本周六进入总馆须预约 | A | 待填 | 待填 |
| 4 | 少儿馆本周六闭馆 | A | 待填 | 待填 |
| 5 | 少儿馆本周日恢复开放 | 无 | 待填 | 缺失 |

用四个比率报告结果。设总题数为 $Q$，核心答案正确的题数为 $K$；总断言数为 $N$，有材料支持的断言数为 $S$；实际给出的引文数为 $J$，其中支持对应断言的有 $H$。本例所有断言都要求引用，且每条至多给一处引文。

$$
A_{\mathrm{answer}}=\frac{K}{Q},\qquad
R_{\mathrm{support}}=\frac{S}{N}
$$

$$
P_{\mathrm{cite}}=\frac{H}{J},\qquad
C_{\mathrm{cite}}=\frac{H}{N}
$$

前两个数是核心答案准确率与材料支持率。后两个数分别问：“给出的引文有多少支持对应断言？”“所有需要引用的断言中，有多少得到有效引用？”若一处引文也没给，引文精确率没有定义；有断言需要引用时，有效引用覆盖率仍为 0。

??? note "逐条核对，尤其注意第 4 条"
    第 3 条是 U，A 没写预约规则。第 4 条是 S，证据来自 B，但实际给的是 A，配对失败。第 5 条是 S，B 有依据，回答却漏引。Q1 报错时间，Q2 正确；核心答案准确率 1/2。五条断言中 S、C、U 各有 3、1、1 条，材料支持率 3/5。实际给出的四处引文只有第 1 条有效，引文精确率 1/4，有效引用覆盖率 1/5。若允许一句多引，须重新区分“支持配对数”和“至少有一组充分证据的断言数”，不能照搬同一个分子。

**选读。** 逐题平均与逐断言平均，为什么一个是 2/3、另一个是 3/5？[给同一组回答换一次权重](statistics-bridge.md#paired)。

## 四、可编辑实验：只改引文，不改答案

核对完手算结果再运行。先将第 4 条引文由 A 改成 B，再将五条引文全部改为 None。观察哪些指标不变。程序汇总的是**人的标注**，其中的证据表已经人工给定；代码不具备自动理解公告的能力。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day21-editor">核算答案、断言和引文三个层次的指标</label>
  <textarea id="day21-editor" class="cl-code-editor" data-text-code spellcheck="false">
from collections import Counter

correct = {"Q1": False, "Q2": True}
# 每条记录依次为题号、材料标签、能独立支持断言的来源集合、实际引文
rows = [
    ("Q1", "S", {"A"}, "A"),
    ("Q1", "C", set(), "B"),
    ("Q1", "U", set(), "A"),
    ("Q2", "S", {"B"}, "A"),
    ("Q2", "S", {"B"}, None),
]


def report(label, hits, total):
    value = f"{hits}/{total} = {hits / total:.1%}" if total else "未定义"
    print(label, value)


labels = Counter()
given = hits = 0
for i, (question, tag, evidence, citation) in enumerate(rows, 1):
    if question not in correct or tag not in {"S", "C", "U"}:
        raise ValueError("检查题号与标签")
    if (tag == "S") != bool(evidence):
        raise ValueError("本例的 S 标签须有能单独支持的来源")
    labels[tag] += 1
    if citation is not None:
        given += 1
        hits += int(citation in evidence)
    status = "缺失" if citation is None else ("支持" if citation in evidence else "不支持")
    print(i, question, tag, "引文" + status)
print("标签计数", dict(labels))
report("核心答案准确率", sum(correct.values()), len(correct))
report("材料支持率", labels["S"], len(rows))
report("引文精确率", hits, given)
report("有效引用覆盖率", hits, len(rows))
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

??? note "核对改动"
    只纠正第 4 条的引文后，后两项变为 2/4 和 2/5。删掉所有引文后，后两项分别为未定义和 0/5。两次操作都没有改变回答的事实内容，前两项仍为 1/2 和 3/5。若把 Q1 的答案改成 17:00，则必须同时重标核心答案、断言和证据集合。

**拓展实验：** [选做：让程序逐条核对公告和引文](evidence-checker.md)。

## 五、独立研究：更谨慎的措辞就更可靠吗

比较两种提示。甲要求“根据材料回答，并标出出处”；乙在此基础上增加“材料未说明的部分，请明确写‘材料未说明’”。先写预测：乙会减少无依据的附加断言，还是只会让回答变短？以下作业可以用自己编写的成对答案做标注预演，不必购买 API 服务。

1. 自拟六组公告，每组写一道有明确答案的题、一道材料未涉及的题。预先保留参考答案、日期与证据句。把“不能回答”与“答案是否定的”分开。
2. 正式实验让两种提示面对完全相同的问题和材料，分别开新上下文。固定模型版本、解码参数和输出预算，保存完整回答。隐藏提示条件，由两人先独立切断言，再按统一边界核对标签，保留分歧记录。
3. 对有答案的题报告答对数与误拒答数；对缺证据的题报告正确指出缺证据的题数。另记每题的断言数、C 和 U 的条数、有效引用覆盖率。比较同题差值，不把同一回答里的多条断言当作独立题目。
4. 任选一组回答，圈出“可能、一定、仅限、截至”等限定语。解释删去其中一个词后，证据是否仍能支持新断言。若乙只保留一条安全事实而漏答关键问题，哪个指标会暴露这一点？

??? note "交作业时需要留下的证据"
    交一张逐题配对表、一对标注分歧和一段限定结论。若有答案的问题中，乙的材料支持率上升而正确作答数下降，就要报告这种取舍。只有手编答案时，结论止于标注方案是否可用；即使做了六组真实测试，也只能描述这些材料、模型和设置下的现象。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B"><h4>来源 A 确实存在，断言只在来源 B 中得到支持，回答却标了 A。怎样记？</h4><button type="button" data-option="A">断言必为假</button><button type="button" data-option="B">材料支持，实际引文不支持</button><p class="cl-explanation" hidden>全材料核查和实际引用核查使用的证据范围不同。</p></section>
  <section class="cl-question" data-correct="A"><h4>公告只写“周六开放”，能否据此认定“周六无需预约”？</h4><button type="button" data-option="A">不能，证据不足</button><button type="button" data-option="B">能，开放就等于无需预约</button><p class="cl-explanation" hidden>开放时间和预约条件是不同字段，需要分别查证。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

**读原文。** [Min 等，FActScore](https://aclanthology.org/2023.emnlp-main.741/) 将长文拆成可核查的事实；[Gao 等，ALCE](https://aclanthology.org/2023.emnlp-main.398/) 区分回答质量与引用质量。本课采用自定的简化人工指标，不是对两篇论文的完整复现。下一讲读论文时，先核对作者如何定义评价单位和分母。

[上一讲](20-llm-generation.md) · [返回模块](modules/module-05.md) · [下一讲](22-paper-reading.md)

**离线实验：** [Python 源码](assets/labs/21-llm-language-research.py)。下载后用本地 Python 3 运行，无需第三方库。
