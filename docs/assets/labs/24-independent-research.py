rows = [
    ("讲座须提前报名。", 1),
    ("入场无需报名。", 0),
    ("参加须先在线登记。", 1),
    ("读书会免报名，直接入场。", 0),
    ("参加本次活动必须报名。", 1),
    ("本场并非无需报名，请先提交申请。", 1),
    ("可直接到场，无须登记。", 0),
    ("下午场报名自愿，现场也可参加。", 0),
]
exceptions = ("无需报名", "免报名")
items = []
for i, (text, gold) in enumerate(rows, 1):
    if gold is None:
        continue
    if type(gold) is not int or gold not in (0, 1):
        raise ValueError(f"第 {i} 条标签为 {gold!r}，只接受整数 0、1 或待定值 None")
    items.append((text, gold))
print("评分条数", len(items), "排除条数", len(rows) - len(items))
if not items:
    raise ValueError("没有可评分的 0、1 标签")
y = [gold for text, gold in items]
a = [int("报名" in text) for text, gold in items]
b = [int(p and not any(s in text for s in exceptions))
     for p, (text, gold) in zip(a, items)]

def report(label, pred):
    tp = sum(g == p == 1 for g, p in zip(y, pred))
    fp, fn = sum(pred) - tp, sum(y) - tp
    tn = len(y) - tp - fp - fn
    den = 2 * tp + fp + fn
    print(label, "TP FP FN TN:", tp, fp, fn, tn,
          "准确率", round((tp + tn) / len(y), 3),
          "F1", round(2 * tp / den, 3) if den else "未定义")

report("A", a)
report("B", b)
for (text, gold), x, z in zip(items, a, b):
    if x != z:
        print("修正" if z == gold else "新增错误", text)
