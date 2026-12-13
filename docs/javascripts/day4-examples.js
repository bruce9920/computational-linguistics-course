/* Complete Python examples for the course editor. */
window.Day4Examples = {
  normalize: `import unicodedata

raw = "ＩＤ：研究生命起源，ID：研究生命。"
clean = unicodedata.normalize("NFKC", raw)
print("原文：", raw)
print("规范化：", clean)
print("原文中的 ID：", raw.count("ID"))
print("规范化后的 ID：", clean.count("ID"))`,
  extract: `import re
import unicodedata

raw = "ＩＤ：研究生命起源，ID：研究生命。"
clean = unicodedata.normalize("NFKC", raw)
pattern = r"[A-Za-z]+|[0-9]+|[\\u4e00-\\u9fff]+"
parts = re.findall(pattern, clean)
print(parts)`,
  segment: `import re
import unicodedata
from collections import Counter

raw = "ＩＤ：研究生命起源，ID：研究生命。"
clean = unicodedata.normalize("NFKC", raw)
parts = re.findall(r"[A-Za-z]+|[0-9]+|[\\u4e00-\\u9fff]+", clean)
words = ["研究", "生命", "起源"]

def segment(chunks, dictionary):
    tokens = []
    for chunk in chunks:
        if chunk.isascii():
            tokens.append(chunk)
            continue
        position = 0
        while position < len(chunk):
            matches = [word for word in dictionary if chunk.startswith(word, position)]
            word = max(matches, key=len) if matches else chunk[position]
            tokens.append(word)
            position += len(word)
    return tokens

tokens = segment(parts, words)
print("切词：", tokens)
print("词次：", len(tokens))
print("词形数：", len(set(tokens)))
print("生命词频：", Counter(tokens)["生命"])`
};
window.Day4Examples.challenge = window.Day4Examples.segment.replace(
  '["研究", "生命", "起源"]', '["研究", "生命", "起源", "研究生"]'
);
