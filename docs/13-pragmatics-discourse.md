# 第十三讲 · 语用学与篇章分析

**建议 75–95 分钟。** 句法和句义给出的是理解的起点。文本问答、摘要和对话还要跟踪上下文中的人物与对象，识别句子之间的关系，并区分字面内容与话语在特定场景中的作用。

## 一、从字面内容到话语行为

“窗户还开着”可以是对现场状态的报告，也可以是在冷风吹进来时对旁人的间接请求。要把这种推断变成计算任务，可以先明确输入里哪些线索已知，例如前一句话、说话人的角色、双方共享的信息，再明确输出标签和证据。语境不足时，标注“可能的解释或待判定”比强制指定唯一意图更可复核。

| 任务 | 需要考虑的信息 | 输出 |
|---|---|---|
| 话语行为 | 说话者、对话位置、前文 | 陈述、请求、提问等 |
| 指代消解 | 当前提及与先前候选、语义约束 | 先行项或共指簇 |
| 篇章关系 | 相邻分句、连接词、事件内容 | 关系及其方向 |

## 二、谁是“他”

读“小林走到打印机旁。他取出一张纸。”把“小林”和“打印机”都列为候选。打印机距离更近，但给“他”寻找指人先行项时，实验先用实体类别过滤，再按距离挑选。若还有另一位人物，距离能提供线索。动作是否合理、话题是谁、说话者视角也会影响判断。句子里省略了主语时，候选位置还要由任务定义。

<figure class="cl-linguistics-figure"><div class="cl-linguistics-diagram" role="img" aria-label="先建立文本中的实体，再用指代与篇章关系连接信息"><div class="cl-linguistics-flow"><div><strong>候选提及</strong><span>小林（人） · 打印机（物）</span></div><div><strong>代词</strong><span>“他”回指小林</span></div><div><strong>事件关系</strong><span>设备检修 → 课程改到图书馆</span></div></div></div><figcaption>先建立文本中的实体，再用指代与篇章关系连接信息</figcaption></figure>

用 $M$ 表示兼容的候选集合，$d(m)$ 表示候选 $m$ 的距离。这个最近距离基线可写为

$$
m^*=\arg\min_{m\in M}d(m)
$$

其中 $M$ 为空或最小距离并列时，程序输出待判定。多处提及还可能形成共指簇，例如“小林”“他”“这位读者”在具体语境中都可以指向同一人。完整系统需要把跨句链接统一起来。

## 三、句间关系及方向

“因为教室正在检修，所以课程改到图书馆”含有显式因果标记。前一分句给出原因，后一分句给出结果。“虽然下雨，但是展览照常开放”表达让步，前句提供背景，后句是主断言。如果改成“教室正在检修。课程改到图书馆。”，读者仍可能推断因果关系。此时没有显式标记，课堂规则会报告待判定。

??? note "同一个代词的先行项和两个分句的关系，是同一个任务吗？"
    指代消解的输出连接提及与实体。篇章关系的输出连接分句或篇章片段，同时记录关系类型或方向。

## 四、计算可核对的结果

先保持默认输入运行。把 <code>pronoun</code> 改成 <code>"它"</code>，查看类别过滤如何改变先行项。再令两个指人候选距离相同，检查拒答。最后把 <code>clauses</code> 改成 <code>("虽然 下雨", "但是 展览照常开放")</code>，再去掉连接词，比较程序在哪一步能给证据。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day13-editor">可编辑的 Python 实验</label>
  <textarea id="day13-editor" class="cl-code-editor" data-text-code spellcheck="false">
# 每条候选含提及、类别、距代词的词数。类别由教学数据提供。
mentions = [("小林", "人", 6), ("打印机", "物", 2)]
pronoun = "他"
clauses = ("因为 教室 正在检修", "所以 课程 改到 图书馆")


def resolve(candidates, anaphor):
    category = {"他": "人", "她": "人", "它": "物"}.get(anaphor)
    if category is None:
        return None
    compatible = [(name, distance) for name, kind, distance in candidates if kind == category]
    if not compatible:
        return None
    nearest = min(distance for _, distance in compatible)
    winners = [name for name, distance in compatible if distance == nearest]
    return winners[0] if len(winners) == 1 else None


def discourse(first, second):
    first, second = first.strip(), second.strip()
    if first.startswith("因为") and second.startswith("所以"):
        return f"原因：{first[2:].strip()}｜结果：{second[2:].strip()}"
    if first.startswith("虽然") and second.startswith("但是"):
        return f"让步背景：{first[2:].strip()}｜主断言：{second[2:].strip()}"
    return "待判定：本规则只覆盖两组显式标记"


print("代词先行项：", resolve(mentions, pronoun) or "待判定")
print("篇章关系：", discourse(*clauses))
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

## 五、选择评价单位

给每条代词提及预先标一个允许的先行项时，可以算先行项正确比例，并报告拒答率。若比较共指簇，可以用直观的**成对共指 F1**作为入门指标。把每个簇展开为无序的提及对，比较预测对和参考对。例如预测 4 对，参考 5 对，命中 3 对，精确率为 3/4，召回率为 3/5。

$$
F_1=\frac{2PR}{P+R}
$$

在该例中 $F_1=2/3$。篇章关系则需要提前确定是否同时评价两段边界、关系类型与论元方向。用显式连接词训练的简单规则，应在显式、隐式样本上分别记录错误，以便知道改进来自哪一类输入。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A"><h4>在基线里，最近的候选类别不兼容怎么办？</h4><button type="button" data-option="A">先排除，再比较兼容候选</button><button type="button" data-option="B">仍选最近的候选</button><p class="cl-explanation" hidden>距离仅用于兼容候选之间的排序。</p></section>
  <section class="cl-question" data-correct="B"><h4>去掉因果连接词后，课堂程序会怎样？</h4><button type="button" data-option="A">必然识别因果</button><button type="button" data-option="B">报告待判定</button><p class="cl-explanation" hidden>当前规则只覆盖显式模式。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/discourse_lab.py) · [课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/13-pragmatics-discourse.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/13-pragmatics-discourse.md)

[上一讲](12-computational-semantics.md) · [下一讲](14-text-classification.md) · [返回模块](modules/module-03.md)
