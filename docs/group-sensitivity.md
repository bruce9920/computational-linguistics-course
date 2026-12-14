# 小样本实验 · 删掉一组通知，结论会变吗？

**第 24 讲延伸 · 20 分钟。** 在[报名通知实验](24-independent-research.md)里，规则 B 比规则 A 多答对一句，正类 F1 却降低了 0.029。两条规则只在三句上意见不同。如果其中一句恰好来自一个少见的表达类型，结论有多稳？

## 一、保留配对，写出原始计数

仍以“必须报名”为正类。A 只看有没有“报名”；B 再排除“无需报名”“免报名”。下表沿用第 24 讲的八句自拟材料，按**表达形式**给例句分组，目的是检查对具体语言现象的依赖。分组是课堂示范，不能当成八条独立抽样的真实数据。

| 组 | 例句编号与线索 | 参考标签 | A | B |
|---|---|---:|---:|---:|
| 甲 | 01、05 · 须提前报名、必须报名 | 1、1 | 1、1 | 1、1 |
| 乙 | 02、04 · 无需报名、免报名 | 0、0 | 1、1 | 0、0 |
| 丙 | 03、07 · 在线登记、无须登记 | 1、0 | 0、0 | 0、0 |
| 丁 | 06 · 并非无需报名 | 1 | 1 | 0 |
| 戊 | 08 · 报名自愿 | 0 | 1 | 1 |

先按同一编号比较两条规则。**同对** 3 条、**只 B 对** 2 条、**只 A 对** 1 条、**同错** 2 条，合计 8 条；参考标签正、负各 4 条。以 B 替换 A 的准确率变化只取决于两种分歧：多修正 2 条，又新错 1 条，净增 1/8。若只有两条准确率，就看不出是哪些句子换了判定。

F1 还要知道正例落在哪些格子。给定正类真正例数 TP，分母也可以写成“参考正例数 + 预测正例数”：

$$
F_1=\frac{2TP}{2TP+FP+FN}=\frac{2TP}{n_{\mathrm{gold}+}+n_{\mathrm{pred}+}}.
$$

## 二、删一组，手算两次

先固定参考标签和两套预测。每轮只从原来的八句中拿掉**一整组**，保留其余句子，重新计算两套规则的正类 F1。下一轮先恢复全样本，不要累计删除。约定差值为 B 减 A。

1. 去掉乙组的两句免报名表达，B 还修正了几处错误？
2. 恢复乙组，改去掉丁组的双重否定。A 和 B 各命中了几个正例？哪条规则的正类 F1 更高？

??? note "用正例数和预测正例数验算"
    去乙组后剩 4 正、2 负，B 不再修正任何错误。A 的 F1 为 6/(4+4) = 0.750，B 为 4/(4+3) ≈ 0.571，差约 −0.179。去丁组后剩 3 正、4 负，A 和 B 各命中 2 个正例，预测正例数分别为 5 和 3。两者 F1 为 4/8 和 4/6，差约 +0.167。少一组就足以改变排序。

## 三、把所有组都检查一遍

代码直接使用冻结的逐句预测。每行同时保存编号、组别、人工标签和两条预测；同一条材料不可能只从 A 中删除。参考标签为待定（代码中写 <code>None</code>）的样本单列，不参与主比较；不要把未知标签改成 0。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
<label for="group-sensitivity-editor">可编辑实验：核对每轮的正负例数、分歧和 F1</label>
<textarea id="group-sensitivity-editor" class="cl-code-editor" data-text-code spellcheck="false">
"""Paired group-deletion sensitivity, using fixed predictions from lesson 24."""

# 编号、预设表达组、人工标签、规则 A 输出、规则 B 输出。
# 把同一行的两套预测绑在一起；删组后不重训、不重选规则。
ROWS = [
    ("01", "甲", 1, 1, 1), ("02", "乙", 0, 1, 0),
    ("03", "丙", 1, 0, 0), ("04", "乙", 0, 1, 0),
    ("05", "甲", 1, 1, 1), ("06", "丁", 1, 1, 0),
    ("07", "丙", 0, 0, 0), ("08", "戊", 0, 1, 1),
]


def binary(value):
    return type(value) is int and value in (0, 1)


def prepare(rows):
    seen, valid = set(), []
    for key, group, gold, a, b in rows:
        if not key or not group or key in seen:
            raise ValueError("编号和组别不能为空，编号不得重复")
        seen.add(key)
        if not (binary(a) and binary(b)):
            raise ValueError("两套预测必须是整数 0 或 1")
        if gold is None:
            continue
        if not binary(gold):
            raise ValueError("参考标签只能是整数 0、1 或待定值 None")
        valid.append((key, group, gold, a, b))
    if len({row[1] for row in valid}) &lt; 2:
        raise ValueError("至少要有两个包含可评分样本的组")
    return valid


def f1(rows, col):
    tp = sum(r[2] == r[col] == 1 for r in rows)
    den = sum(r[2] + r[col] for r in rows)
    return 2 * tp / den if den else None


def paired(rows):
    # 配对格：同对、修正（只 B 对）、新增错误（只 A 对）、同错。
    cells = [0, 0, 0, 0]
    for key, group, gold, a, b in rows:
        if a == b:
            cells[0 if a == gold else 3] += 1
        else:
            cells[1 if b == gold else 2] += 1
    return tuple(cells)


def deletions(rows):
    yield "全样本", rows
    for group in dict.fromkeys(r[1] for r in rows):
        yield "去" + group, [r for r in rows if r[1] != group]


def report(rows):
    valid = prepare(rows)
    print("待定 / 总条数:", len(rows) - len(valid), "/", len(rows))
    for group in dict.fromkeys(r[1] for r in rows):
        part = [r for r in valid if r[1] == group]
        pos = sum(r[2] for r in part)
        pending = sum(r[1] == group and r[2] is None for r in rows)
        print(group, "正/负/待定", (pos, len(part)-pos, pending), "配对", paired(part))
    print("样本  正/负  同对/修正/新增错误/同错  F1(A)  F1(B)  B−A")
    for name, keep in deletions(valid):
        pos = sum(r[2] for r in keep)
        a, b = f1(keep, 3), f1(keep, 4)
        d = None if a is None or b is None else b - a
        output = ["未定义" if v is None else f"{v:.3f}" for v in (a, b, d)]
        print(name, f"{pos}/{len(keep)-pos}", paired(keep), *output)
        if not pos:
            print("剩余样本无正例，不能评价正类召回。")


if __name__ == "__main__":
    report(ROWS)
</textarea>
<button type="button" class="cl-primary" data-text-run>运行 Python</button>
<pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

[离线下载：按组删除的配对分析](assets/labs/group-sensitivity.py) · Python 3.8 及以上，无第三方依赖。

??? note "写下结果再核对"
    全样本差值约 −0.029。依次去甲、乙、丙、丁、戊，差值约为 −0.333、−0.179、0、+0.167、0。每轮都从原始计数出发，最后才取三位小数。分母为零时报告“未定义”；没有参考正例时，不能评价找回正例的能力。

## 四、把结果写进自己的报告

这里测的是**固定结果对样本构成的敏感性**。不在剩余样本上重训，也不把被删组拿来打分，因而不是留一组交叉验证。各轮共享大量例句，差值范围既不是置信区间，也不是显著性检验。不能挑一个最有利的删法替代全样本结果。

试着写一句带证据的结论：“在八条教学句中，B 修正了两条免报名表达，却误判了一条双重否定。全样本正类 F1 差为 −0.029，删除双重否定组后变为 +0.167。现有例句不足以说明哪条规则在新通知中更好。”

**迁移到正式项目：** 在查看预测前按活动、来源或近重复模板预定分组，记录各组原始条数、正负例与待定数。先报全样本，再报各轮的修正和新增错误、差值及未定义的情形。若一组就改变结论，说明需要补采哪类独立材料；不要为改善得分删掉那一组。

[返回第 24 讲](24-independent-research.md) · [综合项目](projects.md)
