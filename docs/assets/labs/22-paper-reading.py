# 数值依次是八模型集成 BLEU、低频词 F1、未见词 F1。
# 从原表抄录；这里计算行差，不是在本机训练翻译系统。
rows = {
    "英译德": ((24.2, 36.8, 36.8), (24.7, 41.8, 33.6)),
    "英译俄": ((22.8, 26.5, 6.6), (24.1, 29.7, 18.3)),
}
for direction, (base, new) in rows.items():
    print(direction)
    for name, x, y in zip(("BLEU 分", "低频词 F1 百分点", "未见词 F1 百分点"), base, new):
        print(name, f"{y-x:+.1f}")
