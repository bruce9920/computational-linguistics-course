"""Day 05. Counts for an invented word-sense disambiguation exercise."""
from fractions import Fraction

# 每一行依次为：有水域线索、无水域线索。
finance = (2, 6)
river = (3, 1)

finance_total, river_total = sum(finance), sum(river)
water_total = finance[0] + river[0]
total = finance_total + river_total


def show(label, numerator, denominator):
    if denominator == 0:
        print(f"{label}：分母为 0，无法用当前样本估计")
        return
    probability = Fraction(numerator, denominator)
    print(f"{label}：{numerator}/{denominator} = {probability} ≈ {float(probability):.3f}")


show("P(河岸)", river_total, total)
show("P(水域线索)", water_total, total)
show("P(河岸 ∩ 水域线索)", river[0], total)
show("P(水域线索 | 河岸)", river[0], river_total)
show("P(河岸 | 水域线索)", river[0], water_total)

if river_total and water_total:
    prior = Fraction(river_total, total)
    likelihood = Fraction(river[0], river_total)
    evidence = Fraction(water_total, total)
    print("贝叶斯公式复算：", prior * likelihood / evidence)
