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
