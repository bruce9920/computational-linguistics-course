# 把“不”放回去：动手拆开神经网络与文本 CNN

**选做约 15 分钟，不用写代码。** 有人收到一条“办证服务不暂停”的通知，模型却提醒他别出门。它是没看到“不”，还是看到了却没弄清“不”管哪个词？先在图里追一遍数字，再找一个能让模型犯错的句子。

<noscript><p>未启用 JavaScript。图中保留了初始值，按每幅图下面的纸笔题做，再展开答案核对。</p></noscript>

## 1 · 一次训练能把“不”找回来吗？ { #mlp }

**中止句**“办证服务临时暂停。”标签 $y=1$。**照常句**“增设临时窗口，办证服务不暂停。”标签 $y=0$。每句只保留两个二值特征：有“临时”吗？有“暂停”吗？两句都是 $(1,1)$。

图中是一个**多层感知机**（MLP）。顶部两个圆列出输入。通往隐藏单元和输出单元的线各有一个权重。每个单元把输入分别乘以权重再相加，加上偏置，最后用 $\sigma(a)=1/(1+e^{-a})$ 压到 0 和 1 之间。隐藏值 $h$ 是中间结果，只有 $p$ 表示中止概率。最后一条线不带权重，只把 $p$ 送去和标签 $y$ 一起算损失。标签为 1 时，$L=-\ln p$；为 0 时，$L=-\ln(1-p)$。损失越小越好。

**先猜：**只换训练句，不动参数，$p$ 会变吗？试过后换回中止句，依次看正向、反传和更新。切换阶段只回看**同一步**，重复点更新不会叠加。图中数值最多显示六位小数，计算使用未舍入的值。

<div class="mv-lab" data-mv-lab="mlp" data-stage="forward">
  <div data-controls hidden>
    <div class="mv-bar">
      <label>训练句 <select id="mv-sentence"><option value="1">中止句 · y=1</option><option value="0">照常句 · y=0</option></select></label>
      <label>学习率 η <select id="mv-rate"><option value="0.2">0.2</option><option value="0">0</option></select></label>
    </div>
    <div class="mv-bar" role="group" aria-label="回看一次训练的三个阶段">
      <button type="button" data-stage-choice data-action="forward" aria-pressed="true">① 正向</button>
      <button type="button" data-stage-choice data-action="back" aria-pressed="false">② 反传</button>
      <button type="button" data-stage-choice data-action="update" aria-pressed="false">③ 更新一步</button>
      <button type="button" data-action="reset">重置网络</button>
    </div>
  </div>
  <div class="mv-grid">
    <svg class="mv-net" viewBox="0 0 320 400" aria-hidden="true" focusable="false">
      <defs><marker id="mv-tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z"/></marker></defs>
      <g class="mv-links"><path d="M86 70L130 120"/><path d="M234 70L190 120"/><path d="M160 207V239"/><path d="M160 335V360"/></g>
      <circle cx="61" cy="42" r="36"/><circle cx="259" cy="42" r="36"/>
      <circle class="mv-unit" cx="160" cy="159" r="46"/><circle class="mv-unit" cx="160" cy="287" r="46"/>
      <rect x="65" y="362" width="190" height="35" rx="8"/>
      <text x="61" y="37">临时</text><text x="61" y="59">x₁=1</text>
      <text x="259" y="37">暂停</text><text x="259" y="59">x₂=1</text>
      <text x="54" y="117" data-mv="w1">w₁=1</text><text x="266" y="117" data-mv="w2">w₂=−1</text>
      <text x="160" y="154">隐藏 h</text><text x="160" y="175" data-mv="hidden">0.500000</text>
      <text x="263" y="171" data-mv="b">b=0</text><text x="102" y="228" data-mv="v">v=2</text>
      <text x="160" y="282">中止 p</text><text x="160" y="303" data-mv="prob">0.500000</text>
      <text x="263" y="295" data-mv="c">c=−1</text>
      <text x="160" y="385" data-mv="loss">y=1   L=0.693147</text>
    </svg>
    <div>
      <strong data-mv="title">① 正向计算</strong>
      <p data-mv="hiddenCalc">z = 1×1 + 1×(−1) + 0 = 0；h = σ(z) ≈ 0.500000</p>
      <p data-mv="outputCalc">s = 2×0.5 + (−1) = 0；p = σ(s) ≈ 0.500000</p>
      <p class="mv-note" data-mv="note">两条输入都为 (1, 1)。标签 y = 1 只参与计算损失，不送进隐藏层。</p>
    </div>
  </div>
  <div class="mv-readout" data-mv="status" role="status" aria-atomic="true">中止概率 0.500000。中止句损失 0.693147，照常句损失 0.693147。</div>
</div>

**怎样读反向的箭头？** 图中 $g(w_1)$ 表示 $\partial L/\partial w_1$，即损失对这个参数的导数。正向算“现在是多少”，反传算“把这个参数稍微加大，损失会怎样变”。例如中止句的输出分数梯度是 $p-y=-0.5$。沿线回传，先乘旧权重 $v=2$，再乘隐藏单元的局部斜率 $h(1-h)=0.25$，得到 $-0.25$。最后乘输入 $x_1=1$，就是 $w_1$ 的梯度。负号表示在此处略微增大 $w_1$ 会降低这句的损失。

**纸笔试验。** 先算齐五个梯度，再按“旧值减去学习率乘梯度”同时更新。只用中止句，学习率取 0.2。照常句的损失会怎样？再把学习率调到 0，哪个数没变？

??? note "核对五个参数、两条损失"
    按 $w_1,w_2,b,v,c$ 排列，旧值 $(1,-1,0,2,-1)$，梯度 $(-0.25,-0.25,-0.25,-0.25,-0.5)$。更新得到 $(1.05,-0.95,0.05,2.05,-0.90)$。

    重算得 $z=0.15$、$h\approx0.537430$、$s\approx0.201731$。两句的中止概率都变为 0.550262。中止句损失从 0.693147 降到 0.597360，照常句反而升到 0.799091。学习率取 0 时，旧参数处的梯度不变，改变量全是 0。

    这两句在输入时已经无法区分。若把“暂停前一词是否为不”单列为第三个特征，MLP 也有机会分开它们。去[训练拆解](neural-training-bridge.md#backward)推导其余梯度。

## 2 · 卷积核沿着哪一维滑动？ { #cnn }

换一种表示，每个词元各保留两位：**第一位是不是“不”，第二位是不是“暂停”**。所以“不”是 $(1,0)$，“暂停”是 $(0,1)$，其他词和标点都是 $(0,0)$。句子有 $n$ 个词元，就有 $n$ 行、2 列。下面只判断**办证业务**是否中止，即使句子还提到咨询。

文本卷积神经网络（CNN）用小块权重，也叫**卷积核**，逐行往下移动。每次把核与覆盖的数字逐项相乘再求和，加一次偏置，最后用 $\mathrm{ReLU}(a)=\max(0,a)$ 把负值截成 0。这里步长为 1，两端不补空位。

- **宽 1**：权重 $(0,1)$，偏置 0。每次只读一个词的第二位，得到 $n$ 个激活值。
- **宽 2**：第一行权重 $(1,0)$，第二行 $(0,1)$，偏置 $-1$。先读左词的第一位，再读右词的第二位。两项都为 1 才能在扣掉 1 后留下正值。共 $n-1$ 个窗口，**每个窗口复用同一组权重**。

**试着滑一格。** 第一窗“办证 / 不”得到 $0+0-1=-1$，截成 0。下一窗会怎样？图中边框只标出正在查看的两个词和对应窗口。全句早已算完，移动边框不会改变预测。

<div class="mv-lab" data-mv-lab="cnn">
  <div data-controls hidden>
    <label>换一句 <select id="mv-example">
      <option value="办证 不 暂停" data-gold="0">办证不暂停</option>
      <option value="办证 暂停" data-gold="1">办证暂停</option>
      <option value="办证 不 再 暂停" data-gold="0">办证不再暂停</option>
      <option value="办证 不 暂停 ， 咨询 暂停" data-gold="0">办证不暂停，咨询暂停</option>
      <option value="办证 暂停 ， 咨询 不 暂停" data-gold="1">办证暂停，咨询不暂停</option>
      <option value="办证 不 暂停 ， 咨询 不 暂停" data-gold="0">办证不暂停，咨询不暂停</option>
    </select></label>
    <div class="mv-bar" role="group" aria-label="查看宽 2 卷积窗口">
      <button type="button" data-action="prev" aria-disabled="true">上一窗</button>
      <button type="button" data-action="next">下一窗</button>
      <button type="button" data-action="reset">重置句子</button>
    </div>
  </div>
  <div class="mv-row mv-words" data-mv="tokens"><span class="mv-selected">办证</span><span class="mv-selected">不</span><span>暂停</span></div>
  <div class="mv-note" role="status" aria-atomic="true">
    <strong data-mv="window">第 1 / 2 窗：办证 · 不</strong>
    <div data-mv="calc">(0,0)·(1,0) + (1,0)·(0,1) − 1 = 0 + 0 − 1 = −1；ReLU 后为 0。</div>
  </div>
  <div data-mv="raw">所有宽 2 原始分数：[-1, 1]</div>
  <div>宽 2 激活 · 每格对应相邻两词</div>
  <div class="mv-row" data-mv="pair"><span class="mv-selected">0</span><span class="mv-positive">1</span></div>
  <div>宽 1 激活 · 每格对应一个词</div>
  <div class="mv-row" data-mv="single"><span>0</span><span>0</span><span class="mv-positive">1</span></div>
  <strong data-mv="pooled">最大值（宽 1、宽 2）→ (1, 1)</strong>
  <div class="mv-readout" data-mv="prediction" role="status" aria-atomic="true">s = 4×1 − 4×1 − 2 = −2。中止概率 0.1192，预测照常；人工标签 0，一致。</div>
</div>

**最大池化**把一整排激活压成其中最大的一个数。两排按“宽 1、宽 2”的顺序取出 $(m_1,m_2)$。即使多个位置并列，也只保留数值，不把位置和次数交给分类器。全为 0 表示没有正激活。

这里手设分类分数 $s=4m_1-4m_2-2$，概率 $p=\sigma(s)$，达到 0.5 就预测中止。宽 1 检出“暂停”加 4 分，宽 2 检出“不 / 暂停”抵消这 4 分。**两个核和分类参数都没有训练过**，这些概率只演示计算，不能拿来报告真实准确率。

**纸笔试验。** “办证 / 不 / 再 / 暂停”中，哪一窗能让宽 2 的激活大于 0？再试两条通知：“办证不暂停，咨询暂停”和“办证暂停，咨询不暂停”。你会给办证业务贴什么标签？

??? note "两个错因：窗口够不着，还是池化丢了位置？"
    “办证 / 不 / 再 / 暂停”的宽 2 原始分数为 $[-1,0,0]$，激活全为 0。两排最大值 $(1,0)$，所以模型给出 0.8808，误报中止。“不”和“暂停”都在，但中间隔了一个词。

    保留逗号作为词元，两条双业务通知的宽 2 激活分别是 $[0,1,0,0,0]$ 和 $[0,0,0,0,1]$。本应分别标为 0 和 1，池化后却都是 $(1,1)$，概率同为 0.1192。即使改用更复杂的分类器，若只收到这两个相同的数，仍不能区分它们。“办证不暂停，咨询不暂停”有两次命中，最大值也不会变成 2。

    试着先截取“办证”所在分句再算：双业务两句分别得到 $(1,1)$ 和 $(1,0)$。这能修好这组例子，但遇到共享主语、省略或转折，还要另找材料检验。

## 3 · 选模型前，先画出信息在哪里消失

| 机制 | 信息从哪里来 | 可以动手查什么 |
|---|---|---|
| [本页 MLP](#mlp) | 两个整句特征 → 隐藏值 → 概率 | 换标签能改变更新前的预测吗？ |
| [本页 CNN](#cnn) | 相邻词 → 逐窗激活 → 最大值 | 两句最强激活相同，位置还在吗？ |
| [第 16 讲 RNN](16-neural-language-models.md) | 上一步状态 + 当前词 → 新状态 | 让循环权重为 0，“请”前的“已满”还有影响吗？ |
| [第 17 讲注意力](17-attention.md) | 当前查询 → 各可见位置的权重 → 加权和 | 遮掉一个位置后，剩余位置的权重怎样变？ |

**离开前试讲一句：**“CNN 比 MLP 更懂否定”这个结论，今天的实验能支持吗？

??? note "把断言改成可检验的问题"
    两个模型连输入都不同，CNN 还直接拿到了为这道题写的核。先给 MLP 补上相邻词特征，再用同一批未见通知，分别检查紧邻否定、间隔否定、多业务指代的错例。[第十四讲的分类项目](classification-project.md)示范了怎样按事件分组比较。

延伸阅读：[Kim（2014）§2 与图 1](https://aclanthology.org/D14-1181.pdf#page=2) 展示如何在词向量上滑动多种宽度的核，再对各自的特征图取最大值。本页用手设的两位指示向量和两枚核来手算，并未复现论文训练。

[返回难点选读](deep-dives.md) · [下一张图：不让模型偷看“周六”](attention-visual-lab.md) · [拆解五个梯度](neural-training-bridge.md) · [继续看循环网络](16-neural-language-models.md)
