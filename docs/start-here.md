# 5 分钟做第一个汉语实验

**乙馆的文案更爱用长句吗？** 你将改变两类文章的篇数，看看一次抽样能把差距放大多少。用浏览器就能做，不用登录，也不用写代码。

## 1 分钟 · 先猜结果 { #predict }

下面是两家虚构博物馆的教学数据。先算每篇文章平均每句有几个字，再按篇取平均。每篇权重相同。

| 文章体裁 | 甲馆 | 乙馆 |
|---|---:|---:|
| 展览介绍 | 24 字 | 26 字 |
| 参观须知 | 12 字 | 14 字 |

分开看，两行都是乙馆比甲馆长 2 字。如果甲馆多抽一些参观须知，乙馆多抽一些展览介绍，**合在一起，乙馆会多出不到 2 字、刚好 2 字，还是超过 2 字？**

## 2 分钟 · 只改文章比例 { #compare }

先看“体裁不匹配”，记下两馆差值。再点 **体裁匹配**，看两边都改为各 5 篇时，差值还剩多少。表中四个句长都不变。

<noscript><p>没开 JavaScript？请直接按下面两组算式在纸上比较。自测时记下三个答案，最后展开纸笔核对。</p></noscript>

<div class="cl-widget" data-cl-widget="day1-design">
  <div class="cl-widget-heading">控制体裁分布前后，平均句长差异会如何变化？</div>
  <div class="cl-button-row cl-design-switch" role="group" aria-label="体裁分布对照方案">
    <button type="button" class="cl-button is-active" aria-pressed="true" data-cl-design="unmatched">体裁不匹配</button>
    <button type="button" class="cl-button" aria-pressed="false" data-cl-design="matched">体裁匹配</button>
  </div>
  <p class="cl-feedback" data-cl-design-counts aria-live="polite">甲馆：2 篇展览介绍 + 8 篇参观须知。乙馆：8 篇展览介绍 + 2 篇参观须知。</p>
  <div class="cl-agreement-results">
    <div><small>甲馆平均句长</small><strong data-cl-design-museum-a>14.4</strong></div>
    <div><small>乙馆平均句长</small><strong data-cl-design-museum-b>23.6</strong></div>
    <div><small>合并后差值</small><strong data-cl-design-diff>+9.2</strong></div>
  </div>
  <p data-cl-design-explain>两馆样本的体裁比例不同，合并后的差值扩大到了 9.2 字。</p>
</div>

### 不匹配：每篇算一次 { #weighted }

甲馆抽 2 篇展览介绍、8 篇参观须知，乙馆刚好相反。按篇加权，就是把每类的平均句长乘篇数，相加后再除以总篇数。

- 甲馆：(24 × 2 + 12 × 8) ÷ 10 = 14.4 字。
- 乙馆：(26 × 8 + 14 × 2) ÷ 10 = 23.6 字。

乙减甲，**23.6 − 14.4 = 9.2 字**。乙馆抽到了更多本来就写得长的展览介绍。

### 匹配：让两馆的文章比例相同 { #matched }

现在两馆都各取 5 篇展览介绍和 5 篇参观须知。甲馆是 (24 + 12) ÷ 2 = 18 字，乙馆是 (26 + 14) ÷ 2 = 20 字。差距回到 **20 − 18 = 2 字**。

## 1 分钟 · 写一句能站得住的结论 { #interpret }

> 在这组材料中，按相同体裁比例比较后，乙馆平均每句仍多 2 字。这不足以说明偏爱长句是乙馆固有的写作风格。

原来 9.2 字的差距混入了文章类型的影响，叫作**体裁混杂**。匹配体裁后，题材、撰写时期和作者仍可能不同。要继续查，可以让两馆各提供同一年、同类展览的介绍，再按相同规则计算。

## 1 分钟 · 换个比例，检查自己 { #check }

每题答对得 1 分，答错得 0 分。三题都做完再检查；点错题后的链接补看一步，然后回来重新作答。

<div class="cl-quiz cl-start-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B">
    <h4>1. 甲馆抽 2 篇展览介绍、8 篇参观须知，怎样算总体平均句长？</h4>
    <button type="button" data-option="A">两类各算一半，得到 18 字</button>
    <button type="button" data-option="B">按 2 篇和 8 篇加权，得到 14.4 字</button>
    <p class="cl-explanation" hidden><strong class="cl-pass">1 / 1</strong><strong class="cl-repair">0 / 1</strong>　每篇文章权重相同，参观须知占八成。<a class="cl-repair" href="#weighted">重算两馆的加权平均</a></p>
  </section>
  <section class="cl-question" data-correct="A">
    <h4>2. 如果两馆都改成 8 篇展览介绍、2 篇参观须知，乙馆平均每句多几个字？</h4>
    <button type="button" data-option="A">2 字</button>
    <button type="button" data-option="B">9.2 字</button>
    <p class="cl-explanation" hidden><strong class="cl-pass">1 / 1</strong><strong class="cl-repair">0 / 1</strong>　乙馆 23.6 字，甲馆 21.6 字。两类各差 2 字，只要两馆比例相同，就不必各占一半。<a class="cl-repair" href="#matched">回看匹配时保留了什么</a></p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>3. 匹配后，下面哪句话有足够依据？</h4>
    <button type="button" data-option="A">乙馆作者写什么都更喜欢长句</button>
    <button type="button" data-option="B">乙馆在这组匹配材料里平均每句多 2 字，原因还要再查</button>
    <p class="cl-explanation" hidden><strong class="cl-pass">1 / 1</strong><strong class="cl-repair">0 / 1</strong>　匹配体裁没有排除题材和写作时期等因素。<a class="cl-repair" href="#interpret">区分观察到的差异和差异的成因</a></p>
  </section>
  <div class="cl-quiz-actions">
    <button type="button" class="cl-primary" data-cl-check>检查答案</button>
    <button type="button" class="cl-button" data-cl-reset>重新作答</button>
  </div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 3</p>
</div>

??? note "纸笔核对：按钮不可用时，做完再展开"
    第 1 题选第二项，甲馆按篇加权是 14.4 字。第 2 题选第一项：两馆都是 8 篇介绍、2 篇须知，甲馆 (24 × 8 + 12 × 2) ÷ 10 = 21.6 字，乙馆 23.6 字，差 2 字。第 3 题选第二项，只能报告匹配后观察到的差距。

    答错了哪题？按题号回看 [1 · 加权](#weighted)、[2 · 比例匹配](#matched) 或 [3 · 结论边界](#interpret)。

## 接下来做什么？

[从第一讲开始](01-introduction.md){ .md-button .md-button--primary }
[按目标选学习路线](learning-guide.md#routes){ .md-button }

想看同样多的文章能抽出怎样不同的样本？去[第三讲](03-corpus-design.md)切换抽样方案。也可以[查看本例的 Python 算法](https://github.com/bruce9920/computational-linguistics-course/blob/main/src/linguistics/genre_confounding.py)。
