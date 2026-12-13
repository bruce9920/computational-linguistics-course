from math import isfinite
from operator import itemgetter

# 两个标签与两个词构成封闭的教学词表。参数均为自拟。
labels = ("N", "V")
initial = {"N": 0.6, "V": 0.4}
transition = {
    "N": {"N": 0.4, "V": 0.6},
    "V": {"N": 0.8, "V": 0.2},
}
emission = {
    "N": {"画": 0.25, "花": 0.75},
    "V": {"画": 0.8, "花": 0.2},
}
sentence = "画 花"
crf_feature_factor = 2.0  # 设为 1 时关闭额外的 V→N 特征。
words = sentence.split()
if not isfinite(crf_feature_factor) or crf_feature_factor <= 0:
    raise ValueError("CRF 特征因子必须是有限的正数")

if not words or any(word not in emission["N"] for word in words):
    raise ValueError("请输入由“画”和“花”组成的词序列，词之间用空格")


def decode(words, transitions):
    # 每一步为各末尾标签保留最佳前缀，并记录它的前驱。
    scores = {tag: initial[tag] * emission[tag][words[0]] for tag in labels}
    backpointers = []
    for word in words[1:]:
        next_scores = {}
        predecessors = {}
        for tag in labels:
            previous, best = max(
                ((prev, scores[prev] * transitions[prev][tag]) for prev in labels),
                key=itemgetter(1),
            )
            predecessors[tag] = previous
            next_scores[tag] = best * emission[tag][word]
        scores = next_scores
        backpointers.append(predecessors)

    last = max(scores, key=scores.get)
    best_score = scores[last]
    path = [last]
    for predecessors in reversed(backpointers):
        path.append(predecessors[path[-1]])
    return list(reversed(path)), best_score


def path_sum(words, transitions):
    # 与 Viterbi 的递推相似，用求和汇总进入各标签的所有路径。
    scores = {tag: initial[tag] * emission[tag][words[0]] for tag in labels}
    for word in words[1:]:
        scores = {
            tag: emission[tag][word] * sum(
                scores[prev] * transitions[prev][tag] for prev in labels
            )
            for tag in labels
        }
    return sum(scores.values())


hmm_path, hmm_joint = decode(words, transition)
print("HMM 最优标注：", " ".join(hmm_path))
print(f"HMM 最优路径联合概率：{hmm_joint:.6f}")

# CRF 使用正的局部权重。这里沿用 HMM 的数值以便比较，
# 并给每次 V→N 转移乘以额外因子。各行权重可不等于 1。
crf_weights = {tag: row.copy() for tag, row in transition.items()}
crf_weights["V"]["N"] *= crf_feature_factor

crf_path, crf_weight = decode(words, crf_weights)
partition = path_sum(words, crf_weights)
print("CRF 最优标注：", " ".join(crf_path))
print(f"CRF 配分函数：{partition:.6f}")
print(f"CRF 最优路径条件概率：{crf_weight / partition:.6f}")
