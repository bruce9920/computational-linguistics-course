# 遮住“周六”：在注意力图上查一次偷看

**选做约 12 分钟。** 用“图书馆 / 周六 / 开放”训练模型猜下一个词。整句答案已经在手，算到“图书馆”这一行时，怎样保证模型没偷看“周六”？先猜：**如果把“周六”传来的内容清零，够不够？**

## 1 · 选一行，看看它能读哪几列 { #map }

把目标往右挪一格，开头补上起点。模型接收“起点 / 图书馆 / 周六”，三行分别预测“图书馆 / 周六 / 开放”。一行是一次查询 $Q$，一列对应一个位置的键 $K$ 和值 $V$。**查询和键的匹配程度决定分数，值提供要读出的内容。**

先看第 2 行。每格上面是应用当前读取规则后的分数，下面是**注意力权重**。每格先取指数，再除以这一行的指数之和 $D$。色条越长，权重越大。先记下读出的第一个数，再把读取方式从“因果”切换到“只清零第三个值”。

<div class="av-lab" data-av-lab>
  <div class="av-static">纸笔版：图中为因果遮挡，选中第 2 行。用下方的三组键和值重算其余设置，展开答案核对。</div>
  <div class="av-controls" data-av-controls hidden>
    <label>读取方式
      <select data-av-mode>
        <option value="causal">因果 · 不看未来</option>
        <option value="zero">无遮挡 · 只清零第三个值</option>
        <option value="open">无遮挡 · 保留所有值</option>
        <option value="local">局部因果 · 自己和前一格</option>
      </select>
    </label>
    <label class="av-check"><input type="checkbox" data-av-key>只改第 3 个键的第一维：0 → 2</label>
    <button type="button" data-av-reset>重置</button>
  </div>
  <div class="av-legend"><span data-av-controls hidden>按左侧行名查看计算。</span>列代表来源位置，行代表发起读取的位置。</div>
  <table class="av-table" aria-label="注意力热图。每格上方为遮挡后的分数，下方为权重；遮挡时权重为零。">
    <thead><tr><th scope="col">查询 ↓<br>来源 →</th><th scope="col">起点</th><th scope="col">图书馆</th><th scope="col">周六</th></tr></thead>
    <tbody>
      <tr data-av-weights>
        <th scope="row"><span class="av-static">起点</span><button type="button" data-av-controls data-av-query hidden>起点</button></th>
        <td style="--av-weight:100%"><span>0</span><strong>1.0000</strong></td>
        <td class="av-masked"><span>−∞</span><strong>遮 0</strong></td>
        <td class="av-masked"><span>−∞</span><strong>遮 0</strong></td>
      </tr>
      <tr class="av-selected" data-av-weights>
        <th scope="row"><span class="av-static">图书馆</span><button type="button" data-av-controls data-av-query hidden>图书馆</button></th>
        <td style="--av-weight:88%"><span>1</span><strong>0.8808</strong></td>
        <td style="--av-weight:12%"><span>−1</span><strong>0.1192</strong></td>
        <td class="av-masked"><span>−∞</span><strong>遮 0</strong></td>
      </tr>
      <tr data-av-weights>
        <th scope="row"><span class="av-static">周六</span><button type="button" data-av-controls data-av-query hidden>周六</button></th>
        <td style="--av-weight:21%"><span>0</span><strong>0.2119</strong></td>
        <td style="--av-weight:21%"><span>0</span><strong>0.2119</strong></td>
        <td style="--av-weight:58%"><span>1</span><strong>0.5761</strong></td>
      </tr>
    </tbody>
  </table>
  <div class="av-answer" role="status" aria-atomic="true">
    <strong data-av="output">第 2 行：图书馆 → 参考目标“周六”。读出 ≈ (0.8808, 0.0000)。</strong>
    <div data-av="compare">当前是原始键。记下这个读出，再切换读取方式。</div>
  </div>
  <strong data-av="heading">第 2 行的分数与贡献</strong>
  <div data-av="query">Q = (2, 0, 0, 0)。三个点积都除以 √4 = 2，遮挡前为 (1, −1, 0)。</div>
  <div data-av="denominator">分母 D ≈ 2.7183 + 0.3679 + 0（遮挡） ≈ 3.0862</div>
  <div class="av-steps">
    <div data-av-step>
      <strong>起点</strong>
      <span data-key>K = (1, 0, 0, 0)</span>
      <span data-weight>exp(1) ÷ D ≈ 0.8808</span>
      <span data-value>0.8808 × (1, 0) ≈ (0.8808, 0.0000)</span>
    </div>
    <div data-av-step>
      <strong>图书馆</strong>
      <span data-key>K = (−1, 0, 0, 0)</span>
      <span data-weight>exp(−1) ÷ D ≈ 0.1192</span>
      <span data-value>0.1192 × (0, 0) ≈ (0.0000, 0.0000)</span>
    </div>
    <div data-av-step>
      <strong>周六</strong>
      <span data-key>K = (0, 1, 0, 0)</span>
      <span data-weight>遮挡，不进分母</span>
      <span data-value>0.0000 × (0, 2) ≈ (0.0000, 0.0000)</span>
    </div>
  </div>
  <div class="av-legend">exp 表示取指数。每栏依次是键、权重、权重 × 值。把三个贡献逐坐标相加，就是读出。小数只在显示时舍入。</div>
</div>

**读图诀窍：找一个分数为 0 的格子。** 默认因果模式下，第 3 行前两格的分数是 0，取指数后是 $e^0=1$，仍能分到权重。真正不许看的格子在 softmax **之前**把分数换成 $-\infty$，取指数后才是 0。归一化时只加同一行的可见项，整行权重和是 1。

### 两次读出，为什么第二个数都是 0？ { #zero }

第 2 行的查询是 $(2,0,0,0)$。它与第一个键的点积是 2，除以键维数的平方根 $\sqrt{4}$ 得 1。同理，另外两个分数是 $-1$ 和 0。先保留原始键，拿纸补完两行：

| 设置 | 分母 $D$ | 第一列权重 | 读出 |
|---|---|---|---|
| 因果遮挡 | $e+e^{-1}$ | $e/D$ | (?, 0) |
| 不遮挡，只清零第三个值 | $e+e^{-1}+1$ | $e/D$ | (?, 0) |

??? note "只盯着第三个值，很容易漏掉这次偷看"
    第一列的值是 $(1,0)$，另外两列的第一坐标都是 0，所以读出的第一坐标恰好就是第一列的权重。因果遮挡得到 $(0.8808,0)$；只清零第三个值，读出变成 $(0.6652,0)$。后一种做法仍让“周六”的**键**参与竞争，挤掉了“起点”的一部分权重。

    若取消遮挡并保留第三个值 $(0,2)$，第一坐标仍约为 0.6652，第二坐标变成 $0.2447\ldots\times 2\approx0.4895$。只改值不会改变这一层的注意力权重。

## 2 · 做一次只动一个数的检查 { #intervene }

[回到热图](#map)选第 2 行，先写下预测，再勾选“只改第 3 个键的第一维”。把 $(0,1,0,0)$ 改为 $(2,1,0,0)$，它和第 2 行查询的缩放点积从 0 变为 $2\times2/\sqrt{4}=2$。依次试三种设置：**因果、只清零第三个值、无遮挡保留所有值**。哪一次读出的第一坐标能保持不变？

??? note "用分母证明，而不只说颜色变了"
    因果遮挡先排除第 3 列，分母仍约为 3.0862，读出仍为 $(0.8808,0)$。另外两种设置的分母都从 4.0862 增到 $e+e^{-1}+e^2\approx10.4752$，第一坐标从 0.6652 降到 0.2595。第三个值为零时，第二坐标始终是 0；保留它时，第二坐标从 0.4895 升到 1.4108。

    再看第 1 行。即使无遮挡，它的查询 $(0,0,2,0)$ 在被改的维度上也是 0，点积碰巧不变。因此**改一次没变，不能单独证明有遮挡**。还要查可见范围，或设计让可见分数确实会变的对照。

实验只动一枚键的一个坐标，其他查询、键和值不变。真实模型若换掉整个词元，通常会同时改变多组向量。本图只演示一个手设的自注意力头，没有训练、输出投影或词表预测。“参考目标”标出的是本行要做的题，不是它已经答对了。

## 3 · 不看未来，等于能看见所有过去吗？ { #window }

[回到热图](#map)并重置，点第 3 行“周六”，查询为 $(0,2,0,0)$。再选“局部因果”。这个玩具规则只允许**自己和前一格**，最多两个位置。先不算数：第 1、2、3 行中，哪一行会少读一列？这一行第二个坐标会变大还是变小？

??? note "第一列消失了，第二坐标却变大了"
    只有第 3 行失去第一列“起点”。普通因果下，三列权重约为 $(0.2119,0.2119,0.5761)$，读出约为 $(0.2119,1.1522)$。局部因果下，权重变成 $(0,0.2689,0.7311)$，读出约为 $(0,1.4621)$。少了一个竞争位置，第三列分得更多权重，而它的值是 $(0,2)$。

    这里的 2 是**单层直接读取**的窗口宽度，不是所有模型的上下文上限。若叠两层，第 2 位置可能已经在上一层读过第 1 位置，第 3 位置再读它，就有了间接路径。

**离开前说清楚：**为什么读出能出现 1.4621，而一格权重不能超过 1？因为前者是值向量的加权和，后者才是在可见位置上归一化的系数。两者都不是[“开放”在词表中的概率](20-llm-generation.md)。

### 对照原教程

- [3Blue1Brown 的注意力图解](https://www.3blue1brown.com/lessons/attention/)沿一列跟完一次查询，从匹配分数到加权求和。那里查询排成列，这里沿用正课的**查询排成行**，所以横着归一化。固定一次查询、比较各来源，原则相同。
- [Harvard NLP 的 The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/) 把目标右移与上三角遮挡放在一起。这里可以切换可见范围，并用“只清零值”作反例。图中后两行查询、三个键和值沿用[注意力拆解](attention-bridge.md#mask)的手设数字，词元改为中文，另补起点一行。

[看第 18 讲的右移与掩码](18-transformer.md) · [用 Python 复算后两行](attention-bridge.md#try) · [返回模型图解](model-visual-lab.md)
