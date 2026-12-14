"""第 21 讲：在受控公告中分别核查断言和引文。仅用 Python 标准库。"""
import re

# 先改这里。自拟题不参加下方固定样例的评分。
TRY = ("少儿馆本周六全天闭馆。", "A")
EXTRA = []  # 试改为 [("D", ["少儿馆本周六开放。"])]

# 人工补全指代、拆句后的两份练习公告。每一项是一条独立原句。
NOTICES = [
    ("A", ["总馆本周六开放。", "总馆本周六17:00闭馆。", "总馆本周六不延时。"]),
    ("B", ["少儿馆本周六全天闭馆。", "少儿馆本周日开放。"]),
]

# 断言和实际引文，不含证据集合或判断结果。
CASES = [
    ("总馆本周六开放。", "A"),
    ("总馆本周六20:00闭馆。", "B"),
    ("总馆本周六须预约。", "A"),
    ("少儿馆本周六全天闭馆。", "A"),
    ("少儿馆本周日开放。", None),
    ("总馆本周六下午五点闭馆。", "A"),
    ("总馆本周六延时。", "A"),
    ("少儿馆本周日全天闭馆。", "B"),
    ("总馆本周日开放。", "A"),
    ("总馆本周六17:00闭馆。", "Z"),
    ("总馆本周六并非不延时。", "A"),
    ("总馆本周六不晚于18:00闭馆。", "A"),
]

# 人工对照：全材料判断、实际引文判断。只在评价阶段读取。
GOLD = [
    ("S", "S"), ("C", "U"), ("U", "U"), ("S", "U"), ("S", "缺失"),
    ("S", "S"), ("C", "C"), ("C", "C"), ("U", "U"), ("S", "编号无效"),
    ("C", "C"), ("S", "S"),
]

FIELDS = {
    "开放": ("开放状态", True), "全天闭馆": ("开放状态", False),
    "延时": ("延时", True), "不延时": ("延时", False),
    "须预约": ("预约要求", True), "无需预约": ("预约要求", False),
}


def parse(text):
    """整句匹配，返回 ((馆名, 日期, 字段), 值)。不认识的写法主动弃判。"""
    m = re.fullmatch(r"(总馆|少儿馆)(本周六|本周日)([^。]+)。?", text.strip())
    if not m:
        return None
    place, day, words = m.groups()
    if words in FIELDS:
        field, value = FIELDS[words]
    elif words == "下午五点闭馆":
        field, value = "闭馆时刻", 17 * 60
    else:
        clock = re.fullmatch(r"([01]?[0-9]|2[0-3])[:：]([0-5][0-9])闭馆", words)
        if not clock:
            return None
        hour, minute = map(int, clock.groups())
        field, value = "闭馆时刻", hour * 60 + minute
    return (place, day, field), value


def build(notices):
    """来源编号不可覆盖；不能解析的证据不可偷偷丢弃。"""
    corpus = {}
    for sid, lines in notices:
        if not re.fullmatch(r"[A-Z]+", sid) or sid in corpus or not lines:
            raise ValueError("公告须有唯一的大写字母编号和非空正文")
        corpus[sid] = []
        for line in lines:
            fact = parse(line)
            if fact is None:
                raise ValueError(f"请先人工整理公告 {sid}：{line}")
            key, value = fact
            corpus[sid].append((key, value, f"〔{sid}〕{line}"))
    return corpus


def decide(claim, documents):
    """仅比较相同馆名、日期、字段。返回判断和可回查的原句。"""
    if claim is None:
        return "R", ["句式未覆盖"]
    key, expected = claim
    matches = [(v, quote) for doc in documents for k, v, quote in doc if k == key]
    if not matches:
        return "U", ["未找到同字段证据"]
    values = {v for v, quote in matches}
    quotes = [q for v, q in matches]
    if len(values) > 1:
        return "R", ["材料冲突"] + quotes
    return ("S" if expected in values else "C"), quotes


def check(corpus, text, citation):
    claim = parse(text)
    overall, quotes = decide(claim, corpus.values())
    if citation is None:
        cited, local = "缺失", ["未提供引文"]
    elif citation not in corpus:
        cited, local = "编号无效", ["材料库无该编号"]
    else:
        cited, local = decide(claim, [corpus[citation]])
    return (overall, cited), quotes, local


def show(name, corpus, text, citation):
    pair, quotes, local = check(corpus, text, citation)
    sid = "无" if citation is None else citation
    print(name, text, f"引文={sid}", "｜ 全材料、引文：", *pair)
    print("   全材料：", *quotes)
    print(f"   只看引文〔{sid}〕：", *local)
    return pair


def report(corpus, cases, gold):
    if not cases or len(cases) != len(gold):
        raise ValueError("样例和人工对照须非空且逐行对应")
    covered = exact = 0
    for i, ((text, sid), target) in enumerate(zip(cases, gold), 1):
        pair = show(f"{i:02}", corpus, text, sid)
        if "R" not in pair:
            covered += 1
            exact += int(pair == target)
        if pair != target:
            print("   人工对照：", *target)
    print("自动判完两项", f"{covered}/{len(cases)}")
    print("判完的样例中两项均与人工一致", f"{exact}/{covered}" if covered else "未定义")
    print("全部样例中自动判完且两项均一致", f"{exact}/{len(cases)}")


if __name__ == "__main__":
    show("自拟题", build(NOTICES + EXTRA), *TRY)
    print("固定样例（仅 A、B）｜先看全材料，再看实际引文")
    report(build(NOTICES), CASES, GOLD)
