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
    return sorted(f for f, count in df.items() if count >= 3)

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
        return int(scores[1] > scores[0])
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
    return lambda x: int(score(x) > 0)

def ratio(num, den):
    return num / den if den else None

def evaluate(gold, pred):
    if not gold or len(gold) != len(pred) or not set(gold + pred) <= {0, 1}:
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
    majority = int(sum(y) > len(y) / 2)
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
            if macro > best:  # 同分保留先试的单词特征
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
