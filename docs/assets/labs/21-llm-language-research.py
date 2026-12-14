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
