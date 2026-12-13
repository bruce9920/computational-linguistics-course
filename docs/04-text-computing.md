# 第四讲 · 文本计算基础

**约 40 分钟**　第三课搭好了人机摘要的配对语料库。现在你要统计其中有多少篇提到 AI。第一篇写“ＡＩ研究生命起源”，第二篇写“AI研究生命”。直接搜索 `AI` 会漏掉哪一篇？如果接着统计“研究”这个词，换一本分词词典，结论还相同吗？

## 一、先确认程序读到了什么（8 分钟）

两种写法在人眼看来很接近，Python 却能指出差别。Unicode 给字符分配码点，UTF-8 规定这些码点怎样存成字节。全角大写 Ａ 的码点是 U+FF21，半角大写 A 是 U+0041。用 UTF-8 正确打开文件，两者依然有别。

```python
import unicodedata

raw = "ＡＩ研究生命起源，AI研究生命。"
clean = unicodedata.normalize("NFKC", raw)
print(raw.count("AI"), clean.count("AI"))  # 1 2
```

NFKC 是一种兼容规范化。它能统一这里的全角和半角字母，也会把 ① 化成 1。做术语频次研究可以将规范化文本用于检索，同时保留原文。研究作者如何使用编号或标点时，则要保留这些书写差异。

## 二、让正则表达式划出候选片段（7 分钟）

| 表达式 | 在本课的用途 | 对规范化样例的匹配 |
|---|---|---|
| `[A-Za-z]+` | 取连续的 ASCII 字母，保留大小写 | AI、AI |
| `[0-9]+` | 取连续的 ASCII 数字 | 无 |
| `[\u4e00-\u9fff]+` | 取这一基本汉字范围内的连续片段 | 研究生命起源、研究生命 |

`+` 表示前一项至少出现一次，竖线表示备选。试着运行下面的代码，再删掉第一个加号，观察两个 AI 会怎样切开。

```python
import re

pattern = r"[A-Za-z]+|[0-9]+|[\u4e00-\u9fff]+"
print(re.findall(pattern, clean))
# ['AI', '研究生命起源', 'AI', '研究生命']
```

本课只计入表中三类片段。标点作为边界，emoji、带重音的拉丁字母和扩展区汉字也会被略过。若把这套规则用于古籍，须先抽查异体字和生僻字的覆盖情况。

## 三、沿着一句话走一次最长匹配（10 分钟）

设基础词典只有“研究、生命、起源”。从句首向右扫描，每一步都取当前位置能匹配的最长词，匹配不到就取一个汉字。

| 扫描位置 | 基础词典 | 加入“研究生”后 |
|---|---|---|
| 从“研”起步 | 取“研究”，余“生命起源” | 取“研究生”，余“命起源” |
| 下一步 | 取“生命”，余“起源” | “命”无词条，按单字保留 |
| 到达“起” | 取“起源” | 取“起源” |

读作“探究生命的起源”时，基础词典恰好给出了符合语境的切分。新词条让算法在句首提前用掉了“生”。即使两种切法都得到三个词，研究者检索“生命”时也会得到不同结果。

## 四、自己改一次规则（8 分钟）

先保持原句，预测加入“研究生”后，“研究”和“生命”的频数各会变成多少。再关掉规范化，看看哪一次 AI 消失了。最后把输入改成“研究生研究生命”，判断两个“研究生”字串在语境中的读法。

<div class="cl-widget" data-cl-widget="text-lab">
  <p><label>实验文本 <input data-text-input type="text" value="ＡＩ研究生命起源，AI研究生命。" maxlength="500"></label></p>
  <p><label><input type="checkbox" data-text-normalize checked> 使用 NFKC 规范化</label></p>
  <p><label><input type="checkbox" data-text-graduate> 将“研究生”加入词典</label></p>
  <div aria-live="polite">
    <p><strong>待匹配文本</strong>　<span data-text-clean></span></p>
    <p><strong>分词结果</strong>　<span data-text-tokens></span></p>
    <p><strong>词频</strong>　<span data-text-counts></span></p>
  </div>
</div>

默认设置得到 7 个词次、4 种词形。“AI”在同一条文本里出现两次，所以词频是 2，含该词的文档数是 1。在人机摘要研究中，“某词用了多少次”和“多少篇摘要用了该词”需要分别统计。

## 五、用 Python 复现，再检查自己的解释（7 分钟）

在仓库根目录运行 `python src/text/text_lab.py`，对照网页的两套词典结果。[打开分步实验 Notebook](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/04-text-computing.ipynb)。其中的样例为本课自拟，无需下载语料或分词模型。

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B">
    <h4>1. 统计“多少篇摘要使用 AI”时，同一篇里出现两次，应计几篇？</h4>
    <button type="button" data-option="A">两篇</button>
    <button type="button" data-option="B">一篇</button>
    <p class="cl-explanation" hidden>文档频数按篇去重，两次出现都归入同一篇。</p>
  </section>
  <section class="cl-question" data-correct="A">
    <h4>2. 加入“研究生”后，“研究”的频数下降，最先应检查什么？</h4>
    <button type="button" data-option="A">原句中的词边界发生了怎样的变化</button>
    <button type="button" data-option="B">作者是否减少了对研究活动的讨论</button>
    <p class="cl-explanation" hidden>同一条原文经过不同词典处理即可产生频差。回到句中检查“生”划给了哪个词。</p>
  </section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button> <button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

[课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/04-text-computing.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/04-text-computing.md) · [上一课](03-corpus-design.md) · [课程大纲](course-outline.md)
