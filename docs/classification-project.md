# 综合项目 · 校园通知分类：分组检验与误差分析

**建议在[第十四讲](14-text-classification.md)后用 75–90 分钟完成。** 你负责提醒同学哪项服务会停办。假设只多写了一个“会”，下面两条通知应该推给同学吗？

> 甲：补卡不暂停。
>
> 乙：补卡不会暂停。

人读起来，两句话都说可以办。假如一个系统把甲判为“不推送”，把乙判为“推送”，你怎样查明它看到了什么？本项目既要比较三种方法，也要把一次误判追到具体的特征上。

## 一、先定标签，再看分组（15 分钟）

一条通知只讨论一项服务。**1＝中止**，即宣布既有服务正在或将要停止，包括停运、中断和临时闭馆。**0＝其他**，包括照常、增开、恢复，以及撤销一项停办决定。判断依据是当前有效的安排。“取消运行”和“取消暂停运行的安排”不能只看“取消”两个字。遇到信息不足、互相冲突的真通知，应另记待定，不要默认标 0。

本项目的[教学语料 v1](https://github.com/bruce9920/computational-linguistics-course/blob/main/datasets/campus_notices.csv)完全自拟，随仓库按 [MIT 许可](https://github.com/bruce9920/computational-linguistics-course/blob/main/LICENSE)提供。服务名和句式用来构造例子，不代表真实学校的安排。CSV 用 UTF-8 编码，字段依次为集合、事件号、模板号、标签、已分词正文。程序用内置模板生成相同的 120 行，不需要联网取数。

每个块由两个事件和两种写法交叉组成。例如，块 01 有四条：

| 事件 | T01A | T01B |
|---|---|---|
| E011 补卡 | 因检修临时暂停补卡 | 补卡暂停办理一天 |
| E012 退费 | 因检修临时暂停退费 | 退费暂停办理一天 |

如果把第一行放训练集、第二行放测试集，虽然事件不同，句式却完全见过。按列切也不行：同一事件换种写法就进了另一个集合。因此把整个块放在同一侧。**先写下**：逐条随机划分时，可能被高估的是哪种能力？

| 固定划分 | 块号 | 事件数 | 模板数 | 0 类 / 1 类 | 用途 |
|---|---|---:|---:|---:|---|
| train | 01–18 | 36 | 36 | 44 / 28 | 建词表、估计参数 |
| dev | 19–24 | 12 | 12 | 12 / 12 | 选择特征 |
| test | 25–30 | 12 | 12 | 12 / 12 | 固定方案后检验 |

词语和服务名允许复现；同一事件、同一模板和重复正文不得跨集合。程序检查编号和原样模板，不能自动认出意思相近的改写。这里按**通知条数**计分，24 条测试通知只来自 6 个块，不能当作 24 次独立抽样。

## 二、让三种方法做同一道题（20 分钟）

只把正文交给分类器。候选特征有两套：只记单词是否出现；在单词之外，再记相邻的有序词对。每个特征至少出现在 **3 条训练通知**中才保留。重复出现只记一次，未入表的特征一律忽略。事件号、模板号、划分和标签不能成为输入。

1. **多数类基线。** 总猜训练集中较多的类别。这里是 0。
2. **伯努利朴素贝叶斯。** 用第十四讲的加一平滑。出现和缺席都给出证据；把概率取对数相加，避免几十个小数相乘。选得分高的类别。
3. **逻辑回归。** 直接学习每个特征的权重。把线性得分 $z=b+\sum_j w_jx_j$ 换成正类概率 $p=1/(1+\exp(-z))$。当 $p>0.5$ 时推送，等价于 $z>0$。所有方法在类别得分相同时都选 0。

逻辑回归从全零权重和截距开始。预测太大时，误差 $p_i-y_i$ 为正，减去它能压低相应权重。程序最小化平均二元交叉熵加上 $\lambda\sum_j w_j^2/2$，每轮用全部 $N$ 条训练通知更新一次：

$$
w_j \leftarrow w_j-\eta\left(\frac{1}{N}\sum_i(p_i-y_i)x_{ij}+\lambda w_j\right)
$$

截距 $b$ 只减去学习率乘平均误差，不加惩罚。固定学习率 $\eta=0.4$、惩罚系数 $\lambda=0.02$，运行 150 轮。这里比较的是两套特征，不另外搜索这些参数。

**手算一轮。** 训练中有 12 条正类、4 条负类包含“暂停”。分别求贝叶斯的两个条件概率，再算逻辑回归第一轮更新后的“暂停”权重和截距。权重为正，是否足以让系统推送？

??? note "核对方向和分母"
    贝叶斯得到正类下 13/30、负类下 5/46。逻辑回归最初所有预测都是 0.5。“暂停”的平均梯度为 (4 × 0.5 − 12 × 0.5) / 72 = −4/72，权重变为约 0.0222。截距更新后为 −0.4 × (36 − 28) / 72 ≈ −0.0444。若只有“暂停”激活，第一轮后总分仍为负。模型最后的判断还受其他特征和后续更新影响。

## 三、先开发，后测试（20 分钟）

把每个类别轮流当作正类，分别算精确率、召回率与 F1。**主指标**为两类 F1 的算术平均，即宏 F1。准确率和误报、漏报数用来解释代价。分母为零的指标显示“未定义”；F1 直接从计数算，任一类 F1 未定义时不报宏平均。

1. 保持 <code>RUN_TEST = False</code>，运行程序。分别为两个学习模型选择开发集宏 F1 较高的特征，按未舍入分数比较，同分选只用单词。多数类不调参。记录选择，再核对开头两句的诊断结果；它们不加入评分。
2. 记下你预计哪种方法会少漏报、哪种会少误报。锁定特征和阈值，不合并开发集重新训练。将开头的 <code>RUN_TEST</code> 改为 <code>True</code>，只在此时查看测试明细。
3. 数据和参考标签为教学而公开。开关只分开报告步骤，不会隐藏源码中的答案。若已据测试结果改过模型，请把这些材料视作开发集，另外收集新的检验组。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
<label for="classification-project-editor">可编辑实验：首次只报告开发集，改动首段开关再运行最终检验</label>
<textarea id="classification-project-editor" class="cl-code-editor" data-text-code spellcheck="false">
"""项目 03：自拟校园通知 v1。标准库；运行前先确定是否进入最终测试。"""
from collections import Counter, namedtuple
from math import exp, log
from sys import argv

RUN_TEST = False
# 集合、块号、标签、两个服务名 | 写法 A | 写法 B；@ 处代入服务名。
DATA = """train 01 1 补卡 退费 | 因 检修 临时 暂停 @ | @ 暂停 办理 一天
train 02 1 借书 还书 | 明天 起 暂停 @ | @ 服务 将 暂停
train 03 1 北线校车 南线校车 | @ 因 施工 停运 | 本周 @ 临时 停运
train 04 1 阅览室 游泳馆 | @ 临时 关闭 | 检修 期间 @ 不 开放
train 05 1 供水 供电 | 今晚 将 中断 @ | 因 施工 @ 中断 两 小时
train 06 1 挂号 体检 | @ 暂停 到 周五 | 本周 不 再 办理 @
train 07 1 打印 复印 | 维护 期间 暂停 @ | @ 服务 临时 中断
train 08 0 图书馆 体育馆 | @ 照常 开放 | 施工 期间 @ 正常 开放
train 09 0 缴费 补卡 | @ 不 暂停 | 检修 期间 仍 可 办理 @
train 10 0 借书 还书 | @ 恢复 办理 | 即日 起 恢复 @ 服务
train 11 0 北线校车 东线校车 | 明天 @ 恢复 运行 | @ 本周 增开 一 班
train 12 0 供电 供水 | 施工 期间 不 中断 @ | 今晚 @ 正常
train 13 0 挂号 体检 | 周五 照常 办理 @ | @ 服务 不 暂停
train 14 0 游泳馆 操场 | @ 不 关闭 | @ 今晚 延长 开放 时间
train 15 0 复印 扫描 | @ 服务 恢复 正常 | 今日 可 办理 @
train 16 0 退费 领证 | 增开 @ 临时 窗口 | @ 仍 可 正常 办理
train 17 0 南线校车 西线校车 | @ 不 停运 | 施工 期间 @ 照常 运行
train 18 0 美术馆 博物馆 | @ 明天 恢复 开放 | @ 即日 起 正常 开放
dev 19 1 领证 充值 | @ 因 检修 暂停 | 暂停 办理 @ 两 天
dev 20 1 展厅 档案馆 | @ 本周 关闭 | 周五 @ 暂不 开放
dev 21 1 打印 装订 | 今晚 @ 服务 中断 | @ 窗口 即日 起 停办
dev 22 0 补卡 退费 | 维护 期间 @ 不 暂停 | @ 可 照常 办理
dev 23 0 东线校车 西线校车 | @ 今晚 不 停运 | 仍 可 正常 乘坐 @
dev 24 0 供水 供气 | @ 中断 现 已 结束 | @ 明天 恢复 正常
test 25 1 校园网 无线网 | @ 服务 因 维护 临时 中断 | 周五 暂停 @ 服务
test 26 1 夜班校车 周末班车 | @ 明天 停运 | 施工 期间 @ 取消 运行
test 27 1 自习室 球馆 | @ 因 检修 不 开放 | @ 临时 闭馆 一天
test 28 0 开票 缴费 | @ 不 会 暂停 | 施工 期间 不 暂停 @ 服务
test 29 0 复印 扫描 | 取消 暂停 @ 的 安排 | @ 服务 仍 正常 提供
test 30 0 南门 北门 | @ 临时 关闭 的 通知 已 撤销 | @ 本周 照常 开放"""

Notice = namedtuple("Notice", "split event template label text")

def corpus(data):
    seen, blocks = {}, set()
    for line in data.splitlines():
        meta, a, b = line.split("|")
        split, block, label, one, two = meta.split()
        if block in blocks or one == two or label not in ("0", "1"):
            raise ValueError("块号不能重复，两个服务须不同，标签须为 0 或 1")
        blocks.add(block)
        for suffix, pattern in zip("AB", (a, b)):
            template = "T" + block + suffix
            if pattern.split().count("@") != 1:
                raise ValueError("模板须有且仅有一个独立的 @")
            key = "".join(pattern.split())
            if seen.setdefault(key, template) != template:
                raise ValueError("同一模板有不同编号")
            for i, service in enumerate((one, two), 1):
                text = " ".join(pattern.replace("@", service).split())
                yield Notice(split, "E" + block + str(i), template, int(label), text)

def split_data(rows):
    parts = {"train": [], "dev": [], "test": []}
    owners, labels, seen = {}, {}, set()
    for r in rows:
        if r.split not in parts or r.label not in (0, 1) or not r.text.strip():
            raise ValueError("检查集合、标签和正文")
        for key in (r.event, r.template):
            if owners.setdefault(key, r.split) != r.split:
                raise ValueError("事件或模板跨集合：" + key)
        if labels.setdefault(r.event, r.label) != r.label:
            raise ValueError("同一事件标签冲突")
        key = "".join(r.text.split())
        if key in seen:
            raise ValueError("重复正文：" + key)
        seen.add(key)
        parts[r.split].append(r)
    for rows in parts.values():
        if {r.label for r in rows} != {0, 1}:
            raise ValueError("本项目每个集合都须含两类")
    return parts

def features(text, pairs):
    words = text.split()
    feats = {(w,) for w in words}
    if pairs:
        feats.update(zip(words, words[1:]))
    return feats

def vocabulary(train, pairs):
    df = Counter(f for r in train for f in features(r.text, pairs))
    return sorted(f for f, count in df.items() if count &gt;= 3)

def vector(text, vocab, pairs):
    present = features(text, pairs)
    return [int(f in present) for f in vocab]

def fit_bayes(xs, ys):
    params = []
    for c in (0, 1):
        rows = [x for x, y in zip(xs, ys) if y == c]
        p = [(sum(col) + 1) / (len(rows) + 2) for col in zip(*rows)]
        params.append((log(len(rows) / len(ys)), p))

    def predict(x):
        scores = [prior + sum(log(q if bit else 1 - q) for bit, q in zip(x, p))
                  for prior, p in params]
        return int(scores[1] &gt; scores[0])
    return predict

def fit_logistic(xs, ys, steps=150, rate=0.4, penalty=0.02):
    # 每轮先对全部训练样本求梯度，再统一更新；不惩罚截距。
    w, b = [0.0] * len(xs[0]), 0.0
    def score(x):
        return b + sum(weight * bit for weight, bit in zip(w, x))

    for _ in range(steps):
        errors = [1 / (1 + exp(-score(x))) - y for x, y in zip(xs, ys)]
        grad = [sum(e * bit for e, bit in zip(errors, col)) / len(ys)
                for col in zip(*xs)]
        w = [v - rate * (g + penalty * v) for v, g in zip(w, grad)]
        b -= rate * sum(errors) / len(ys)
    return lambda x: int(score(x) &gt; 0)

def ratio(num, den):
    return num / den if den else None

def evaluate(gold, pred):
    if not gold or len(gold) != len(pred) or not set(gold + pred) &lt;= {0, 1}:
        raise ValueError("需要等长、非空、只含 0/1 的参考与预测")
    matrix = [[0, 0], [0, 0]]
    for y, p in zip(gold, pred):
        matrix[y][p] += 1
    scores = []
    for c in (0, 1):
        tp = matrix[c][c]
        fp, fn = matrix[1-c][c], matrix[c][1-c]
        scores.append((ratio(tp, tp + fp), ratio(tp, tp + fn),
                       ratio(2 * tp, 2 * tp + fp + fn)))
    f0, f1 = scores[0][2], scores[1][2]
    macro = None if None in (f0, f1) else (f0 + f1) / 2
    return matrix, scores, macro

def fmt(n):
    return "未定义" if n is None else f"{n:.4f}"

def select(train, dev):
    y = [r.label for r in train]
    majority = int(sum(y) &gt; len(y) / 2)
    systems = {"多数类": lambda text: majority}
    for name, fit in (("贝叶斯", fit_bayes), ("逻辑回归", fit_logistic)):
        best = -1
        for pairs in (False, True):
            vocab = vocabulary(train, pairs)
            xs = [vector(r.text, vocab, pairs) for r in train]
            model = fit(xs, y)
            def predict(text, model=model, vocab=vocab, pairs=pairs):
                return model(vector(text, vocab, pairs))
            _, _, macro = evaluate([r.label for r in dev], [predict(r.text) for r in dev])
            mode = "词+相邻词对" if pairs else "词"
            print(name, mode, "维数", len(vocab), "开发集宏 F1", fmt(macro))
            if macro &gt; best:  # 同分保留先试的单词特征
                best, chosen, feature = macro, predict, mode
        systems[name + "·" + feature] = chosen
    return systems

def report(name, predict, rows):
    pred = [predict(r.text) for r in rows]
    matrix, scores, macro = evaluate([r.label for r in rows], pred)
    acc = (matrix[0][0] + matrix[1][1]) / len(rows)
    print("\n", name, "准确率", fmt(acc), "宏 F1", fmt(macro))
    print("行=参考 0/1，列=预测 0/1", matrix)
    for c, (p, r, f) in enumerate(scores):
        print("类别", c, "精确率", fmt(p), "召回率", fmt(r), "F1", fmt(f))
    for row, p in zip(rows, pred):
        if row.label != p:
            print("误报" if p else "漏报", row.event, row.template, row.text)

def run(data, run_test):
    parts = split_data(corpus(data))
    train, dev = parts["train"], parts["dev"]
    print("训练集、开发集条数", len(train), len(dev))
    systems = select(train, dev)
    if not run_test:
        for probe in ("补卡 不 暂停", "补卡 不 会 暂停"):
            print("诊断句（不计分）", probe, {k: f(probe) for k, f in systems.items()})
    split = "test" if run_test else "dev"
    print("本轮明细", split, len(parts[split]), "条")
    for name, predict in systems.items():
        report(name, predict, parts[split])

if __name__ == "__main__":
    run(DATA, RUN_TEST or "--test" in argv[1:])
</textarea>
<button type="button" class="cl-primary" data-text-run>运行 Python</button>
<pre class="cl-code-output" data-text-output aria-live="polite">首次在浏览器运行需联网加载 Python 环境。</pre>
</div>

**离线复算。** [打开独立脚本](https://github.com/bruce9920/computational-linguistics-course/blob/main/projects/classification_project.py)，仅使用 Python 3 标准库。在仓库根目录先运行 <code>python projects/classification_project.py</code>，锁定方案后再运行 <code>python projects/classification_project.py --test</code>。CSV 是便于查阅的副本；要改材料，请改脚本里的 <code>DATA</code>。

??? note "开发集：相邻词对何时有用？"
    词表有 39 维，加词对后有 47 维。贝叶斯宏 F1 从 0.6667 变为 0.7483；逻辑回归两次均为 0.6571，按约定留下单词版。多数类从不推送，正类精确率未定义，但给定 12 个正例，召回率与正类 F1 都是 0。

    检查“补卡 不 暂停”和“补卡 不 会 暂停”。“会”未入训练词表，插入后两个新词对也未入表，只有特征“不 暂停”从 1 变为 0。它在训练负类出现 4 次，在正类从未出现。贝叶斯由 0 改判 1；只看单词的逻辑回归两次都判 0。这个对照能定位一次判断变化，不能证明系统掌握了否定的作用范围。

## 四、把分数还原成读者会遇到的错误（15 分钟）

矩阵的行是真实类别，列是预测类别，顺序均为 0、1。右上角是误报，左下角是漏报。自己从矩阵复算一类 F1。按事件号和模板号对齐两种学习模型的错例，各找一条共同错误和一条判断不同的通知。原文的哪个片段决定了参考标签？模型的特征里有没有保留它？

??? note "完成最终检验后再打开：测试集与误差实例"
    多数类矩阵为 [[12, 0], [12, 0]]，宏 F1 为 0.3333。贝叶斯为 [[6, 6], [2, 10]]，两类 F1 分别为 12/20 和 20/28，宏 F1 为 0.6571。逻辑回归为 [[8, 4], [6, 6]]，宏 F1 为 0.5804。贝叶斯相对逻辑回归少漏 4 条，但多误报 2 条。

    两个模型都把 E291、T29A“取消 暂停 复印 的 安排”误报为中止。“取消”作用于停办安排，训练词表却没有“取消”。E281、T28A“开票 不 会 暂停”只有贝叶斯误报。要考察是否因为“不”和“暂停”被隔开，可回到开发阶段的诊断句做最小改动，不应直接按这一条测试错误写补丁再重报分数。

## 五、提交与评分（10–20 分钟）

提交一页报告、可重跑脚本和一份错例表。最后写一个反事实问题：若按块而非按通知评估不确定性，哪一个结论最值得复查？可参考[逐组留一实验](group-sensitivity.md)。本结果只描述自拟通知和指定划分，不能据此估计真实校园的误报率。

| 评分项 | 分值 | 可复查的证据 |
|---|---:|---|
| 任务与分组 | 20 | 标签边界、分组理由、集合规模和泄漏检查 |
| 计算与建模 | 25 | 条件概率、一次梯度更新、两个诊断句的特征差异 |
| 对照与复算 | 30 | 开发集记录、固定方案、三张矩阵、各类指标及宏 F1 |
| 错误与结论 | 25 | 原文和编号、误报与漏报的取舍、新数据验证方案 |

[回到第十四讲](14-text-classification.md) · [综合项目](projects.md)
