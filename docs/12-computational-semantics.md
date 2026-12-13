# 第十二讲 · 计算语义学

**建议 75–95 分钟。** 本课处理三个层次：一个词在句中的义项、两个词的上下文分布是否相似、一个事件有哪些参与者。三个任务分别需要不同的表示和评价。

| 对照句 | 谁交出钥匙 | 谁收到钥匙 |
|---|---|---|
| 小周把钥匙交给小林 | 小周 | 小林 |
| 小林把钥匙交给小周 | 小林 | 小周 |

将两句都按“小周／把／钥匙／交给／小林”的粒度切分，先预测词频向量能否区分两个交付事件。

## 一、用语境线索选择词义

“苹果很甜”和“苹果发布了新手机”里的“苹果”指向不同类别。先定义义项集合，再把语境转成可计数的线索。这个实验对水果义和电子品牌义各列一小组线索。只数当前句命中了几个不同线索，有唯一最大值时选其义项，并列或全零时报告待判定。

| 句子 | 可用线索 | 课堂基线的预测 |
|---|---|---|
| 我 吃 苹果 | 吃 | 水果 |
| 苹果 发布 手机 | 发布、手机 | 电子品牌 |
| 我 看见 苹果 | 无已登记的线索 | 待判定 |

词义消歧的评价应基于人工标注的新句子。若有拒答，应同时报告覆盖率和已作答准确率。例如 10 条里回答 8 条、答对 6 条，覆盖率是 8/10，已作答准确率是 6/8。

## 二、从共现表到向量

分布式方法用词周围的用法信息表示词。可以先固定分词和窗口，在大语料里统计不同上下文维度的次数。下面的三维频数是自拟数据，用于演示运算。真实建模还需要说明窗口范围、最低计数与权重方案。

| 词 | 水果 | 甜 | 手机 |
|---|---:|---:|---:|
| 苹果 | 2 | 1 | 1 |
| 梨 | 3 | 1 | 0 |
| 手机 | 0 | 0 | 3 |

余弦相似度用两个向量的点积除以长度的乘积。先逐维相乘求和，再用各维平方和的平方根求长度。

$$
\cos(u,v)=\frac{\sum_i u_i v_i}{\sqrt{\sum_i u_i^2}\sqrt{\sum_i v_i^2}}
$$

“苹果”与“梨”的点积为 $2\times3+1\times1+1\times0=7$，长度乘积为 $\sqrt{6}\sqrt{10}$，余弦约为 0.904。与“手机”的余弦约为 0.408。零向量没有可定义的余弦。本表使用非负频数，因而分数在 0 和 1 之间。相似度反映这一表示下的共现方向，实际语料中近义词、反义词和同话题词都有可能出现在相似上下文里。

??? note "如果把“梨”的所有计数都乘以 2，余弦会怎样？"
    保持原值。点积和“梨”的长度同时乘以 2，相除后抵消。

回看开头的对照句。按固定词表“小周、把、钥匙、交给、小林”计数，两句都得到 (1, 1, 1, 1, 1)，余弦相似度等于 1。计数保留了用词，交付方向在计数时丢失。

## 三、把句子表示成事件和角色

沿用开头的两句，将“交给”作为谓词、“钥匙”作为交付物，分别填交出者和接收者。交换这两个角色后，事件记录随之改变。词义消歧则是另一个判断，例如同一个词在不同语境中选哪个义项。

在“小林把钥匙交给小周”中，先找谓词“交给”，再识别各参与者。**语义角色**描述词在事件中的作用，施事是执行者，转移物是被交付的物体，接收者取得该物体。换成“小周从小林那里收到钥匙”，句法主语改变，人物在同一次转移事件里的对应关系仍可用来比较。

<figure class="cl-linguistics-figure"><div class="cl-linguistics-diagram" role="img" aria-label="交给事件及其三个参与者"><ul class="cl-linguistics-tree"><li><span>事件 · 交给</span><ul><li><span>施事 · 小林</span></li><li><span>转移物 · 钥匙</span></li><li><span>接收者 · 小周</span></li></ul></li></ul></div><figcaption>交给事件及其三个参与者</figcaption></figure>

可以用谓词加参数的形式写出这个例子。下面按“施事、转移物、接收者”的顺序排列参数。

$$
\mathrm{give}(a,t,r)
$$

实际的角色标注系统还要处理多谓词、跨短语边界及省略。课内实验靠实际词位置匹配一个固定句式，用来核对输出含义。

## 四、在线对照三种输出

先运行默认例。把 <code>sentence</code> 改为 <code>"苹果 发布 手机"</code>，再改成 <code>"我 看见 苹果"</code>。两次修改都会影响语境义项，静态共现向量仍由表里的计数决定。最后把 <code>delivery</code> 改成 <code>"小周 把 钥匙 交给 小林"</code>，检查接收者位置是否正确。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day12-editor">可编辑的 Python 实验</label>
  <textarea id="day12-editor" class="cl-code-editor" data-text-code spellcheck="false">
from collections import Counter
from math import sqrt

# 每行是“目标词、上下文线索、出现次数”。以下数据为自拟。
cooccurrences = {
    "苹果": {"水果": 2, "甜": 1, "手机": 1},
    "梨": {"水果": 3, "甜": 1},
    "手机": {"手机": 3},
}
target = "苹果"
sentence = "我 吃 苹果"
sense_cues = {
    "水果": {"吃", "甜", "水果"},
    "电子品牌": {"手机", "系统", "发布"},
}
delivery = "小林 把 钥匙 交给 小周"


def cosine(first, second):
    length_a = sqrt(sum(n * n for n in first.values()))
    length_b = sqrt(sum(n * n for n in second.values()))
    if not length_a or not length_b:
        return None
    product = sum(value * second.get(key, 0) for key, value in first.items())
    return product / (length_a * length_b)


vector = cooccurrences.get(target, {})
for term, other in cooccurrences.items():
    if term != target:
        value = cosine(vector, other)
        print(f"{target} 与 {term}：", "无可比向量" if value is None else f"{value:.4f}")

# 线索计数基线。并列或全零时输出待判定。
words = set(sentence.split())
scores = Counter({sense: len(words &amp; cues) for sense, cues in sense_cues.items()})
highest = max(scores.values())
winners = [sense for sense, score in scores.items() if score == highest and score]
print("义项线索：", dict(scores))
print("义项预测：", winners[0] if len(winners) == 1 else "待判定")

# 受限句式的角色抽取。用固定槽位展示谓词和参与者的区别。
tokens = delivery.split()
if len(tokens) == 5 and tokens[1] == "把" and tokens[3] == "交给":
    print(f"谓词 交给／施事 {tokens[0]}／转移物 {tokens[2]}／接收者 {tokens[4]}")
else:
    print("该句式未覆盖，未抽取角色")
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

[延伸阅读 · Jurafsky 与 Martin 的向量语义章节](https://web.stanford.edu/~jurafsky/slp3/5.pdf)

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="A"><h4>把同一非零向量的每一维都乘以正数，余弦如何变化？</h4><button type="button" data-option="A">保持相同</button><button type="button" data-option="B">一定增大</button><p class="cl-explanation" hidden>分子和长度因子同时放缩。</p></section>
  <section class="cl-question" data-correct="A"><h4>收到钥匙的人在转移事件中是什么角色？</h4><button type="button" data-option="A">接收者</button><button type="button" data-option="B">转移物</button><p class="cl-explanation" hidden>钥匙是转移物。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[本地 Python 脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/semantics_lab.py) · [课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/12-computational-semantics.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/12-computational-semantics.md)

[上一讲](11-computational-syntax.md) · [下一讲](13-pragmatics-discourse.md)
