"""第四课：在同一条文本上比较两种词典设置。仅使用 Python 标准库。"""
import re
import unicodedata
from collections import Counter

SAMPLE = "ＩＤ：研究生命起源，ID：研究生命。"
WORDS = ("研究", "生命", "起源")
# 保留连续 ASCII 字母、连续 ASCII 数字与基本汉字区的连续片段。
CHUNKS = re.compile(r"[A-Za-z]+|[0-9]+|[\u4e00-\u9fff]+")


def segment(text, words=WORDS, normalize=True):
    if normalize:
        text = unicodedata.normalize("NFKC", text)
    dictionary = sorted(set(words) - {""}, key=len, reverse=True)
    tokens = []
    for chunk in CHUNKS.findall(text):
        if chunk.isascii():
            tokens.append(chunk)
            continue
        start = 0
        while start < len(chunk):
            word = next((w for w in dictionary if chunk.startswith(w, start)), chunk[start])
            tokens.append(word)
            start += len(word)
    return tokens


if __name__ == "__main__":
    for dictionary in (WORDS, (*WORDS, "研究生")):
        tokens = segment(SAMPLE, dictionary)
        print(" / ".join(tokens))
        print("词次", len(tokens), "词形数", len(set(tokens)), dict(Counter(tokens)))
