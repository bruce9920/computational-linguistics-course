---
hide:
  - navigation
---

# Harris：词的“分布”不只是频率

<span class="classic-study-marker" hidden></span>

<div class="paper-intro" markdown="block">

*Distributional Structure*

Zellig S. Harris · 1954 · WORD · [原文 PDF](https://zelligharris.org/Distributional.Structure.pdf) · [出版记录](https://doi.org/10.1080/00437956.1954.11659520) · [论文索引](../../paper-library.md)

[直接比较：眼科医生和律师能互换吗？](#alternatives){ .paper-jump }

<span class="paper-scope">原文定位与中文精讲 · 非逐段译稿。点击各节页码查看原文图表和公式，页内图解及例题由课程编写。</span>

</div>

**“我预约了一位眼科医生”和“我预约了一位律师”都很自然。只看这个空位，两个职业好像没有区别。那要再收集什么样的话，才能从说话人的用法里看出差别？**

假设在做一份小词典，三个待查称谓被临时写成甲、乙、丙。你不知道它们的意思，只有一摞用过它们的句子。先别猜词义。拿出一支笔，把每张纸上要研究的称谓遮住，看余下的句子能把哪两个归到一起。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 把语料变成可以检验的判断</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));gap:.5rem;margin:.6rem 0;"><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">① 划环境</strong>同一个词抹去后，保留它原来的位置。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">② 找替换</strong>固定一句话，比较谁能把空位填上。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">③ 看差别</strong>换一个环境，原先能互换的词会不会分家？</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">④ 做复查</strong>换一批说话人，检查相似与差异是否还在。</div></div>
</figure>

## §1：挖掉一个词，剩下的是什么？ { #environment }

[原刊第 146 页 · 首个定义段 · PDF 第 1 页](https://zelligharris.org/Distributional.Structure.pdf#page=1)

先把观察单位定成“职业称谓”，暂时不把“眼科医生”继续切成更小的单位。观察范围定为一句话。拿到的头三张纸条都写着“我预约了一位……”，分别以甲、乙、丙结尾。这时你有了三个不同的单位，却只见过一个相同的**环境**。

为什么要保留空位？再拿两条带有同一组词的记录：

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 两袋词完全一样，两个位置并不一样</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));gap:.5rem;margin:.6rem 0;"><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">甲联系了病人</strong>遮住甲，得到「___ 联系了病人」。空位在动词前。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">病人联系了甲</strong>遮住甲，得到「病人联系了 ___」。空位在动词后。</div></div>
</figure>

如果只记“甲附近出现过联系、病人”，两条会合并成一条。要研究谁联系谁，这样就损失了最要紧的信息。Harris 把某个单位出现时其余成分的具体排列叫作它的一种环境；谈一个单位的**分布**，要把它的各种环境一起考虑。这里先把观察到的环境逐项登记，后面才数频次。

再留意原文的 *selection*。把“甲联系了___”固定下来，查看**这个位置**和甲搭配过哪些对象，就是在问甲在这里有哪些选择。把整篇论文读成“看看左右五个词”会错过这个位置限制，原文讨论的单位也远不止词。

## §1.1：先归类，为什么还要保留例外？ { #classes }

[原刊第 147 页 · 第四点 · PDF 第 2 页](https://zelligharris.org/Distributional.Structure.pdf#page=2)

现在补进两种新环境。下表是一轮自拟的填空调查，用数字表示每个环境下收到各称谓的次数。每行只合计这三个称谓，0 表示这轮没收到该回答。这里用的是简化的课堂数据，不能当成汉语使用频率。

| 环境 | 甲 | 乙 | 丙 |
|:--|--:|--:|--:|
| ① 预约一位 ___ | 4 | 4 | 4 |
| ② ___ 检查眼底 | 6 | 6 | 0 |
| ③ 请 ___ 出庭辩护 | 0 | 0 | 6 |
| 合计 | 10 | 10 | 10 |

先遮住前三行，只读合计。三个词都出现了十次，根本分不出来。再从上到下逐行揭开。第一行把三者放进同一大类；第二行把甲、乙和丙分开；第三行让我们看到**丙也有自己的典型环境**，不是简单地比甲、乙用得少。

这正好解释了第 147 页那一段看似抽象的讨论。若按词开单子，就要在甲和乙的名下各抄一遍 ①②。若按环境提出规则，可以先写“三者都出现在 ①”，再补“这一批材料中，② 见甲乙，③ 见丙”。后者把**所有单位都有的限制**和**小类才有的限制**分开了。碰到新材料，可以定位到该改哪一层。

<details><summary>揭开词条：甲、乙、丙分别是什么？</summary><p>这次设定甲为“眼科医生”，乙为“眼科大夫”，丙为“律师”。但是，把甲乙的名字对调，整张表也不会发生任何变化。仅凭这些观察可以把甲乙归到一起，却不能替它们排定名字，更无法写出完整的词典释义。</p></details>

## §2.3(b)：眼科医生、眼科大夫与律师 { #alternatives }

[原刊第 156 页 · 两个眼科称谓](https://zelligharris.org/Distributional.Structure.pdf#page=11) · [第 157 页 · 律师的反例与取材限制](https://zelligharris.org/Distributional.Structure.pdf#page=12)

这才是该翻回原文的地方。先找 *oculist*、*eye-doctor* 和 *lawyer*。作者没有停在“前两个意思差不多”。他特意找了前两个称谓**不太容易互换**的场合：说话人恰好在解释称谓本身。中文里试着说：

> 乡亲们叫他“眼科大夫”，挂号单上写的是“眼科医生”。

如果把第二个称谓也换成“眼科大夫”，两处依旧能指同一个人，可这句话原来要交代的用词差异就消失了。这是课程类比。Harris 的英语例子提醒我们，近义词有时恰恰会在**谈论这些词本身**的环境里分开。

再看律师。有人可能会反驳：“我的律师以前学过医，真给我检查过眼底。”这句话在某个具体世界里可以是真的。作者要调查的却是，给很多人同一个空位，不提示他们去找近义词，他们会多常自发填入这个称谓。**有可能发生、句法能成立、通常会这样说**，分别要拿不同的证据来答。

<div class="paper-lesson" markdown="block">

<div class="lesson-label">从同一张表得到两个不同的数字</div>

先把次数擦去，只记出现过哪些行。甲的集合 $A=\{1,2\}$，丙的集合 $B=\{1,3\}$。共同出现的是第 ① 行，两边至少出现一次的共有三行。用交集大小除以并集大小，就得到一种重合度：

$$
J(A,B)=\frac{|A\cap B|}{|A\cup B|}=\frac13
$$

甲与乙的重合度则是 1。这是课程引入的 Jaccard 指标，不是 Harris 给出的公式。把第 ① 行中甲的 4 改成 40，重合度依然不变。可在甲的所有记录里，① 的占比已经从 $4/10$ 变成 $40/46$。如果想研究用法偏好，擦掉次数就太早了。

</div>

<details><summary>如果后来有 1 个人在第 ② 行填了丙，甲丙的重合度会怎样？</summary><p>丙的环境集合变成 {1, 2, 3}，与甲共有两行，重合度从 1/3 跳到 2/3。只有一次新回答，分数就翻倍。先核查这一次是否误标、是否有特殊语境，再扩大样本。第 157 页讨论的罕见环境和不同差别的权重，就在这里影响判断。</p></details>

## §3.3–3.5：沿着句子读，还是沿着空位换？ { #substitution }

[原刊第 159 页 · 序列依赖、平行替换与观察范围](https://zelligharris.org/Distributional.Structure.pdf#page=14)

把表横着读，是固定一个环境，查看哪些称谓可替换。把表顺着某一列读，是固定一个称谓，查看它选择哪些环境。再把格子还原成句子，就能区分两种经常混在一起的关系。

<figure class="paper-original">
<div class="source-label"><strong>课程图解 · 同一批词，问两种问题</strong></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,10rem),1fr));gap:.5rem;margin:.6rem 0;"><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">沿话语往后看 →</strong>“眼科医生”后接“检查了眼底”。两个部分共同出现，不要求它们相邻，更不要求它们同义。</div><div style="min-width:0;border-left:3px solid var(--read-accent);padding:.45rem .65rem;background:var(--read-mint);text-align:left;"><strong style="display:block;color:var(--read-accent)">在同一个位置往下换 ↓</strong>“眼科医生／眼科大夫”都能接“检查了眼底”。这两个称谓即使从不在同一句里相遇，仍然可以比较。</div></div>
</figure>

原文 §3.3 还问两个成分的出现有多依赖彼此。不能把“在一起见过一次”直接说成“少了对方就不能出现”。§3.5 进一步提醒分析者界定范围：以整篇病历为单位，“律师”可能在医疗纠纷记录里和“眼底”共现；限定到“谁给我检查眼底”这个主语位置，得到的关系就不同。

## §3.6 和 §4.1：用另一组句子检验规则 { #elicitation }

[原刊第 161 页 · 如何诱导出可比材料](https://zelligharris.org/Distributional.Structure.pdf#page=16) · [第 162 页 · 主动与被动的对应](https://zelligharris.org/Distributional.Structure.pdf#page=17)

Harris 的下一步很值得做一次：**不把词义当作题目里的提示，而让两组人各自完成句子。** 给甲组“眼科医生联系了___”，给乙组“___被眼科医生联系了”。另设一组只调换位置、不加被动标记：“___联系了眼科医生”。不提供备选项，记录每个空位常出现的人或机构。

为什么第三组不能省？“病人”可能三个空都能填。换成“眼科医生摘除了___”，再试“___被眼科医生摘除了”和“___摘除了眼科医生”，拿“混浊的晶状体”去填，差别就突出了。只对调名词很难保住原来的关系，加上被动标记则有机会保留它。汉语“被”字句对语境另有要求，这里借用的是英语原文的比较办法，不预设中英文答案完全相同。

实际做时让各组人数相当，用新的说话人复测，并把别扭但能理解的回答单列。你要比较的是各组**一批回答的分布**，不只是作者自选的一个顺口例子。更不能只拿第一组的答案去问第二组“这句行不行”，那已经换了测量方法。

<details><summary>迁移：“气温___了”能填“升高”和“降低”。这能证明什么？</summary><p>只证明两词在这个环境中都适用。若把前文改成“从十度变到十五度”，再问哪一个合适，方向的差别才显现。增加环境可以让一次粗分类变得更细；即使高度相似，也不该直接把相似度当同义词标签。</p></details>

## 延伸阅读 { #further }

- [Jurafsky 与 Martin：《Speech and Language Processing》第 5 章](https://web.stanford.edu/~jurafsky/slp3/5.pdf)。读开头从环境相似到词表示的讨论，试把上表的每一列看成一个向量。数字表示哪种环境，由研究者先决定。
- [Levy 与 Goldberg（2014），表 1](https://aclanthology.org/P14-2050.pdf#page=4)。找到 Hogwarts 一行，比较用附近词和用句法依存关系得到的邻居：哪些与魔法故事同题，哪些也指学校？这是后来的实验，不是 1954 年的结论。
- [第 15 讲：词向量](../../15-word-embeddings.md) · [GloVe 中英对读](glove.md)。带着“哪一列代表哪种环境”的问题继续读。

## 出处与范围 { #credits }

Zellig S. Harris（1954），*Distributional Structure*，WORD 10(2–3)，146–162 页。[原刊记录](https://doi.org/10.1080/00437956.1954.11659520) · [Harris 文献档案原刊扫描件](https://zelligharris.org/Distributional.Structure.pdf)。中文例句、集合与图解为课程自拟，不把后来的词向量或相似度算法归给作者。

[返回论文索引](../../paper-library.md)

[返回 20 篇经典论文](../index.md)
