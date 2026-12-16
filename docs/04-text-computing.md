---
description: 在浏览器运行并修改 Python，通过字符规范化、正则、分词和词频计算走完文本处理流程。
---

# 第四讲 · 从文本到词频：亲手运行一条处理流水线

**建议 60–75 分钟。** 本课接续第三讲的语料设计。假设你收集了一组科普活动标题和标签，想知道“生命”出现了多少次。计算机首先看到字符，接着需要决定保留哪些片段、在哪里切词，最后才能数词频。本课每走一步，就在下面的实验器运行对应代码。

学完你应当能回答三个问题。为什么肉眼相同的字母搜索结果不同？正则得到的“研究生命”为什么还不是两个词？换词典之后，词频变化能否解释为文本内容变化？

## 先试运行：代码怎样走到结果

点击“③ 分词与计数”，再点“运行 Python”。第一行导入正则模块。随后代码把文本存入 `raw`，依次产生 `clean`、`parts`、`words` 和 `tokens`。`print` 把中间值送到输出区。你可以直接编辑代码、再运行。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <div class="cl-widget-heading">本课代码实验器</div>
  <div class="cl-button-row">
    <button type="button" class="cl-button" data-text-preset="normalize">① 看字符变化</button>
    <button type="button" class="cl-button" data-text-preset="extract">② 看正则匹配</button>
    <button type="button" class="cl-button" data-text-preset="segment">③ 分词与计数</button>
    <button type="button" class="cl-button" data-text-preset="challenge">④ 换词典</button>
  </div>
  <label for="day4-editor">编辑 Python 代码</label>
  <textarea id="day4-editor" class="cl-code-editor" data-text-code spellcheck="false" aria-describedby="day4-syntax"></textarea>
  <p id="day4-syntax" class="cl-muted">运行真实 Python，支持本课使用的 import、函数、循环和标准库。首次运行需联网下载 Python 环境，稍候会提示就绪。代码在浏览器中运行，运行超过 10 秒会停止。</p>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <p><strong>输出与错误位置</strong></p>
  <pre class="cl-code-output" data-text-output aria-live="polite">点击“运行 Python”查看结果。</pre>
</div>

网页会用 Pyodide 加载 Python，再用 Python 的 `compile` 检查语法并执行。语法错误和运行错误会显示 Python 的报错信息。它运行在浏览器的独立工作线程里，首次加载需要联网。需要处理本地文件时，可使用仓库中的 Python 脚本。[完整 Python 示例](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/text/text_lab.py)与下文对应。

## 第一步：分清字符、码点和字节

看示例开头的 `ＩＤ` 和后半句 `ID`。全角 Ｉ 对应 Unicode 码点 U+FF29，半角 I 对应 U+0049。UTF-8 则是存储这些字符时的编码方式。正确解码后，两种写法仍是不同字符，因此直接搜索半角 `ID` 只命中后半句。

点击实验器的“① 看字符变化”。`unicodedata.normalize("NFKC", raw)` 使用 Unicode 的 NFKC 兼容规范化，它把全角 `ＩＤ` 变成 `ID`。比较两行输出，然后试把 `raw` 中的 `ＩＤ` 改成 `①`，观察其变成 `1`。这说明规则也可能抹去研究者关心的书写差别。

对应的完整 Python 写法如下，输出依次是 1 和 2。

```python
import unicodedata

raw = "ＩＤ：研究生命起源，ID：研究生命。"
clean = unicodedata.normalize("NFKC", raw)
print(raw.count("ID"))
print(clean.count("ID"))
```

**自己判断。** 如果研究问题是“作者是否使用带圈编号”，你会在规范化之前还是之后统计？先写答案，再继续。

## 第二步：用正则找到候选片段

点击“② 看正则匹配”。输出 `["ID", "研究生命起源", "ID", "研究生命"]`。这里的 `re.findall(pattern, clean)` 运行下面的 Python 正则。

```python
import re

pattern = r"[A-Za-z]+|[0-9]+|[\u4e00-\u9fff]+"
parts = re.findall(pattern, clean)
print(parts)
```

| 写法 | 含义 | 示例命中 |
|---|---|---|
| `[A-Za-z]+` | 连续一个或更多 ASCII 英文字母 | ID |
| `[0-9]+` | 连续一个或更多 ASCII 数字 | 2026 |
| `[\u4e00-\u9fff]+` | 连续一个或更多基本汉字区字符 | 研究生命起源 |
| `|` | 在三个分支中选择能匹配的一项 | 字母、数字或汉字片段 |

这里的“片段”尚未等于语言学意义上的词。正则把连续汉字收在一起，所以“研究生命”目前还是一整段。标点作为边界，emoji、带重音的拉丁字母以及扩展区汉字不在这个示例规则内。请把输入改为 `"ID-2026：研究生命！"`，预测输出，再运行验证。

## 第三步：在汉字片段内部切词

点击“③ 分词与计数”。示例中定义的 `segment(parts, words)` 从每个汉字片段的左边开始，取当前位置能匹配的最长词典词。若没有匹配，保留一个汉字。ASCII 字母和数字片段直接保留。

| 当前剩余文本 | 可匹配词 | 取走 | 剩余 |
|---|---|---|---|
| 研究生命起源 | 研究 | 研究 | 生命起源 |
| 生命起源 | 生命 | 生命 | 起源 |
| 起源 | 起源 | 起源 | 空 |

第一句分成 `研究 / 生命 / 起源`，第二句分成 `研究 / 生命`。`ID` 各保留一段。最终输出有 7 个词次、4 种词形，其中“生命”出现两次。**词次**是所有位置的数量，**词形数**是去重后的不同字符串数。

在实验器末尾加一行 `print(len(tokens))`，检查词次数量。再加 `print(Counter(tokens)["ID"])`。本例是一篇文本，因此虽然 `ID` 有 2 个词次，含有它的文档只有 1 篇。

## 第四步：换词典，解释为何统计会变

先预测，再点击“④ 换词典”。加入“研究生”后，句首最长匹配从“研究”变成“研究生”，余下“命起源”，于是产生 `研究生 / 命 / 起源`。在这条句子的原意是“探究生命起源”时，算法误切了。此时“生命”的统计结果变成 0，虽然原文没有改动。

先载入“③ 分词与计数”，把 `raw` 改成 `"研究生研究生命"` 并运行。再载入“④ 换词典”，做同样的修改和运行。含“研究生”的词典会得到 `研究生 / 研究 / 生命`。词典是否合适取决于句子含义。统计不同场馆的活动关键词时，可以先抽查标题和切词结果，再解释词频差异。

## 第五步：在真实 Python 中复现

在仓库根目录运行：

```bash
python src/text/text_lab.py
```

也可以使用[分步 Notebook](https://github.com/bruce9920/computational-linguistics-course/blob/main/notebooks/04-text-computing.ipynb)。网页运行的就是真实 Python。Python 脚本包含相同的规范化、片段提取和最长匹配逻辑。修改 `WORDS` 后重新运行，把输出与网页实验器核对。想处理自己的语料，先保存原文，再明确记录文本规范化和切词词典。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B">
    <h4>1. 同一份活动记录里 ID 出现两次，含 ID 的文档数是多少？</h4>
    <button type="button" data-option="A">2</button><button type="button" data-option="B">1</button>
    <p class="cl-explanation" hidden>词次是 2，文档频数按篇去重，是 1。</p>
  </section>
  <section class="cl-question" data-correct="A">
    <h4>2. `extract` 得到“研究生命”，能否直接断定它是一个词？</h4>
    <button type="button" data-option="A">不能，还没有对连续汉字做分词</button><button type="button" data-option="B">能，正则匹配的每段都是一个词</button>
    <p class="cl-explanation" hidden>正则确定字符片段边界，词边界需要单独处理。</p>
  </section>
  <section class="cl-question" data-correct="A">
    <h4>3. 原文不变，加入“研究生”后“生命”频数下降，应先检查什么？</h4>
    <button type="button" data-option="A">分词边界和原句的语境</button><button type="button" data-option="B">作者是否修改了原文</button>
    <p class="cl-explanation" hidden>这个实验只改变了词典。最长匹配可能误切原句。</p>
  </section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 3</p>
</div>

[课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/04-text-computing.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/04-text-computing.md) · [上一课](03-corpus-design.md)

- **按大纲系统学：** [第 5 讲 · 概率论基础](05-probability.md)。
- **沿入门路线试学：** [第 7 讲 · 用计数预测下一个词](07-ngram-language-model.md)。如果条件概率还不熟，先补第 5 讲。
