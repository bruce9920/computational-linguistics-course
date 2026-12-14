"""从计数计算比例与标准误的代入估计。不把重复行当作独立样本。"""
from math import sqrt

RIVER = 3          # 有水域线索的语境中，多少条是河岸义
N = 5              # 独立抽到的有线索语境数
REPEATS = 20       # 每条原样保留多少份，包含原件


def estimate(k, n):
    if type(n) is not int or type(k) is not int or n < 1 or not 0 <= k <= n:
        raise ValueError("语境数应为正整数，河岸义条数须为 0 到语境数之间的整数")
    p = k / n
    var = p * (1-p)
    return p, var, var / n, sqrt(var / n)


def compare(k, n, repeats):
    if type(repeats) is not int or repeats < 1:
        raise ValueError("每条的份数须为正整数")
    base = estimate(k, n)
    fresh = estimate(k*repeats, n*repeats)
    print("情形 | 命中/行数 | 独立单位 | 比例 | 单条方差估计 | 比例方差估计 | 标准误估计")
    for name, factor, count, stats in [
        ("原样本", 1, n, base),
        ("另抽独立样本（假设比例不变）", repeats, n*repeats, fresh),
        ("等份复制原样本", repeats, n, base),
    ]:
        print(name, f"{k*factor}/{n*factor}", count,
              *(f"{x:.4f}" for x in stats), sep=" | ")
    if k in (0, n):
        print("代入估计在边界给出零，不表示总体比例已经确定。")


if __name__ == "__main__":
    compare(RIVER, N, REPEATS)
