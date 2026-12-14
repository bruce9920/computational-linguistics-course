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
    if len({row[1] for row in valid}) < 2:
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
