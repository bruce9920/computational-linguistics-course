---
hide:
  - navigation
---

# Chomsky：同一句话，三种模型分别能解释什么？

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Three Models for the Description of Language*

Noam Chomsky · 1956 · IRE Transactions on Information Theory · [原文 PDF](https://chomsky.info/wp-content/uploads/195609-.pdf) · [出版记录](https://doi.org/10.1109/TIT.1956.1056813) · [论文索引](../../paper-library.md)

[跟着例（12）推一次成对计数](#counts){ .paper-jump }

<span class="paper-scope">原文定位与中文精讲 · 非逐段译稿。点击各节页码查看原文图表和公式，页内图解及例题由课程编写。</span>

</div>

**The student praised the teacher.** 学生表扬了老师。把它交给一台机器，如果机器能一字不差地吐出这句话，它就懂得这句话的语法了吗？

很容易造出这样一台机器。给每个单词安排一站，依次连接五站就行。现在把老师移到句首，写成被动句。或者把“住在隔壁的”塞进主语里。每改一次都要重新铺一条路吗？

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 同一句话，三种可以检查的答案</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));gap:.5rem;margin:.6rem 0;"><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">有限状态 · §2</strong>依次走过 the → student → praised → the → teacher。能走到终点吗？</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">短语结构 · §3</strong>[the student] 和 [the teacher] 都是名词短语。能否共用一套构造规则？</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">转换 · §4–5</strong>The teacher was praised by the student. 换了位置，谁表扬谁为什么不变？</div></div>
</figure>

## §1：语法究竟要交出什么？ { #models }

[摘要与导言 · PDF 第 1 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=1) · [对语法的要求 · PDF 第 2 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=2)

先看作者怎么设定比赛。请写出一套有限的说明，能生成所要描述的句子，而且**只**生成这些句子。这里的“生成”可以理解成“按这套规则，能否一步步构造出来”，暂时不需要机器随机写文章。

拿上面的句子试试。要求程序只收下一条，背下来就够了。要求它能处理换主语、换宾语、在名词后不断加修饰语，穷举开始吃力。再要求它解释同一句为什么能有两种读法，光给出“收下”两个字就答非所问了。读全文时要时时分清：作者此刻在比较**能生成哪些串**、**规则写起来多简洁**，还是**分析能解释哪些读法**？

[§2.4 的例（14）和（15）· PDF 第 4 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=4) 常被单独摘出来。作者让一组语义搭配古怪的词按两种顺序出现，认为即使两串都很陌生，英语使用者仍能分辨哪一种有普通句子的结构。今天再检索那句名言，当然很可能搜到大量引文。这个例子提示我们，语料里从没见过，不能直接推出不合语法；它本身并不是一次控制过语料和模型的现代评测。

## §2：有限状态机并不怕路长，它怕忘了欠几笔 { #counts }

[状态转换 · PDF 第 2 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=2) · [例（12）和（13）· PDF 第 3 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=3)

把那五站当成一条发词路径。走过 *the student*，机器就可以进入“等着读动词”的状态。若希望允许 *often*、*sometimes* 等副词，可以添几条边。状态能循环使用，所以**有限个状态不等于只能读有限长的串**。例如先读 a，随后不管读了多少个 x，最后读 b 就收下。中间那段用一条标 x 的自环就够了。

要让这台机器露出弱点，得让它记住一笔数目没有上限的账。看例（12）的第一种语言：若干个 a 后面必须有同样多个 b，至少一对。用现代记号写成 $L=\{a^n b^n:n\ge 1\}$。上标是重复次数，顺序不能打乱。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 同一个尾巴 bb，三个不同起点</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">前缀 a</span><span>a + bb → abb，b 多了一个。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">前缀 aa</span><span>aa + bb → aabb，恰好配完。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">前缀 aaa</span><span>aaa + bb → aaabb，还差一个 b。</span></div></div>
<figcaption>课程证明示意：前缀不同，所需的精确后缀也不同。</figcaption>
</figure>

**为什么不能再添几个状态？** 假设有 $k$ 个状态。分别让机器从起点读 1 个、2 个、一直到 $k+1$ 个 a。牌子只有 $k$ 块，至少有两种长度 $i<j$ 会挂到同一块牌子上。从此以后，机器只能凭这块牌子和后续输入行事，不能偷翻已经读过的纸带。

接上一模一样的 $b^i$。较短的前缀恰好配平，较长的还欠 $j-i$ 个 b。机器却必须给同一个答案。多添一百个状态，只会把这次碰撞推迟，并不能消灭它。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">原文和这段反证分别在做什么？</div>

这段是用确定有限自动机重讲的证明。原文从逐步发出符号的过程讲起，并讨论换掉一个符号后，另一个位置是否也必须相应改动。例（12）还包括镜像和原样复制两种串。用同一个前半段 aab 试验：镜像要接 baa；原样复制要接 aab。**不要因为三种都能难倒有限状态机，就以为下一套规则能用同一种办法解决三种。**

</div>

再读例（13）。作者用英语里能继续嵌进其他句子的成对结构，把形式问题带回语言。可以先读成“如果［要么甲，要么乙］，那么丙”。读到“如果”留一笔，读到第一个“要么”再留一笔，第二个“要么”先结内账，“那么”再结外账。这是理解嵌套次序的汉语类比，不是说汉语中每个“如果”都必须明说“那么”。

从这里到“英语不是有限状态语言”，还用到了对英语结构可以继续嵌套、哪些搭配必须被排除等判断。**只看见一种复杂的子集，也不足以断定整个集合复杂**：允许 a、b 任意排列的集合当然包含所有配平串，却连计数都不需要。数学证明的条件与对实际语言的分析要分开读。

## §3：规则只有两条，记忆从哪里来？ { #rules }

[例（17）、定义（18）至（19）· PDF 第 5 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=5) · [式（29）· PDF 第 7 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=7)

把待展开的部分写成 $S$，只给它两种去处：$S\rightarrow ab$ 或 $S\rightarrow aSb$。第一条结束，第二条套一层。要造三对，操作如下：

$$
S\Rightarrow aSb\Rightarrow aaSbb\Rightarrow aaabbb
$$

| 眼前的串 | 还要做什么 | 右边已经放好的 b |
|:--:|:--|:--:|
| S | 还未决定套几层 | 0 |
| aSb | 中间还有 S | 1 |
| aaSbb | 中间还有 S | 2 |
| aaabbb | 用 ab 结束 | 3 |

对比上一台机器，关键差别就在中间一行。规则表没有变长，**正在改写的串却可以变长**，以后要配对的 b 已经逐个放在右边。每套一层，两边各长一个，因而不会生成数量不等的串。反过来，想要 $n$ 对，套 $n-1$ 层再结束即可，所以也没有漏掉任何目标串。

换回学生和老师。把“还要展开的名词短语”记成 NP，把动词短语记成 VP。下面是为这句英语设计的小语法，不是论文的规则原表：

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 从一个 S 到一句话</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));gap:.5rem;margin:.6rem 0;"><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">① 切出成分</strong>S → NP VP。先留出“谁”和“做了什么”两块。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">② 填进动词</strong>NP VP → NP praised NP。两个位置都等着一个 NP。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">③ 复用同一条规则</strong>NP → the N。两处的 N 分别选 student 和 teacher，得到开头的句子。</div></div>
</figure>

这套规则也生成“老师表扬学生”。如果训练材料里只出现过学生表扬老师，能否把反过来的句子也算对？这要回到我们描述的是英语语法，还是某一天真实发生的事。不能把事实清单当成语法。

## §4–5：把学生和老师调个位置，就成被动句了吗？ { #passive }

[式（32）· 助动词和动词 · PDF 第 8 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=8) · [式（38）· 被动转换 · PDF 第 9 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=9)

先做一个最省事、也最容易错的操作：把两个 NP 对调。你会得到一句流畅的英语，但事情已经反了。

| 操作 | 结果 | 表扬者 |
|:--|:--|:--|
| 原句 | The student praised the teacher. | 学生 |
| 只换位置 | The teacher praised the student. | 老师 |
| 换位置并作被动转换 | The teacher was praised by the student. | 学生 |

读式（38），把下标 1 贴给原来的主语，2 贴给宾语。第二个名词短语整体移到前面，第一个进入 *by* 短语；动词部分要加入被动标记，时态也得有地方落脚。这里原句是过去时，结果用 *was*，*praised* 在被动句里是过去分词。两处拼法恰好相同，容易把不同的作用看漏。

<details><summary>把 praised 换成 saw，再造一遍被动句。哪两个词让区别显形？</summary><p>The student saw the teacher. → The teacher was seen by the student. 主动句里的过去式 saw 没有原样搬过去，过去时由 was 表示，see 则变成过去分词 seen。</p></details>

原文为什么花那么长篇幅讨论助动词？如果仅仅把被动形式当成动词前的一项自由选项，就得另外说明哪些动词可用、外侧名词短语怎样配置、何时带 *by* 等。作者提出用一整条结构关系把多处变化联系起来。这里争的是**怎样概括更简洁**，不是说别的语法都写不出这句被动句。

## §6：有两个读法，语法就该给出两种分析 { #ambiguity }

[例（49）至（51）· PDF 第 11 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=11) · [两条推导来源 · PDF 第 12 页](https://chomsky.info/wp-content/uploads/195609-.pdf#page=12)

回到开头，假如只看见“学生的表扬”，你可能想问：是学生表扬了谁，还是学生受到了表扬？汉语还要看上下文。第 6 节拿英语里一个带 *hunters* 的短语做更细的对照。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 把英语的歧义拆成两句汉语</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,11rem),1fr));gap:.45rem;margin:.6rem 0;"><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">猎人是施事</span><span>猎人开了枪。动作由猎人发出。</span></div><div style="min-width:0;border:1px solid var(--read-rule);padding:.55rem .7rem;border-radius:.4rem"><span style="display:block;color:var(--read-accent);font-weight:700;">猎人是受事</span><span>有人向猎人开枪。猎人是动作指向的对象。</span></div></div>
<figcaption>课程释义。两种读法区分的是语义角色，不是两个不同的词序。</figcaption>
</figure>

这里最值得读的其实是后两例。例（50）谈狮子的吼叫，狮子发出声音；例（51）谈花卉的栽培，花卉是被栽培的对象。三个短语的表面排列非常相像，只有第一个在通常理解下自然地保留两条路径。作者追问的是：为什么有的名词能同时接上“谁做了这件事”和“这件事对谁做”，有的却只能接上一边？看第 12 页时，试着为每条路径写一个简单句，亲自检查缺失的那条路径在哪里断掉。

走完全篇，三个问题不能混为一个结论。配平串给了可以严格反证的例子；被动句让我们比较两套描述有多少重复；歧义要求分析与读法相配。最后两步都不会因为第一步的反证成立，就自动证明转换是唯一方案。

<details><summary>自测：如果只要求识别最多三对的 ab、aabb、aaabbb，有限状态机够不够？</summary><p>够。把读到 1、2、3 个 a 的情况分开，开始读 b 后按剩余数倒数，归零才允许结束，多读、少读或中间又读到 a 都拒绝。反证用到了任意大的前缀；设上限以后，那个前提消失了。</p></details>

## 延伸阅读 { #further }

- [《斯坦福哲学百科全书》Computational Linguistics，§2.2 Syntax](https://plato.stanford.edu/entries/computational-linguistics/)。看后来的研究者怎样用带特征的句法类别处理当年促使作者引入转换的一部分现象，再回头判断论文中的“做不到”与“不够简洁”。
- [第 2 讲：语言的形式化表示](../../02-formalization.md) · [第 11 讲：计算句法学](../../11-computational-syntax.md)。先画有限状态机，再把学生和老师各自替换成较长的名词短语，检查被动转换移动的是哪个单位。

## 出处与范围 { #credits }

Noam Chomsky（1956），*Three Models for the Description of Language*，IRE Transactions on Information Theory 2(3)，113–124 页。[正式记录](https://doi.org/10.1109/TIT.1956.1056813) · [作者网站扫描本](https://chomsky.info/wp-content/uploads/195609-.pdf)。按 PDF 页码与原文例号定位；示意图、确定有限自动机反证及改写记号为课程重构。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
