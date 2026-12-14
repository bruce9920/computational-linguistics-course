# 第十九讲 · 预训练语言模型

**建议 40 分钟。** 本讲要学会看懂一道训练题：模型看到了什么，要预测什么，哪些位置答错了会计入损失？准备纸笔，先试着出题，再计算分数。实验只用自拟概率，不需要下载模型。

## 一、同一句话可以出两道题

> 小林 / 去 / 银行 / 办 / 贷款

斜线是本课约定的词元边界。第一道题写成“小林 / 去 / □ / 办 / 贷款”，第二道题只写“小林 / 去 / …”。两个空的参考答案都是“银行”。如果把后半句换成“上 / 课”，哪一道题的作答依据会变？

第一道题可以利用“办贷款”这个右侧线索。第二道题里，预测第三个词元时左侧仍然只有“小林 / 去”。固定参数、位置和其他输入并关闭随机扰动后，第二道题此时的预测分布应当不变。即使最后抽出了不同的词，也不能据此断言模型看到了右文。

**预训练**先让模型从大量文本中学习参数。这里的预测目标由文本自身提供，因此可以不逐句人工标注，这叫**自监督学习**。迁移到第十四讲的分类任务时，可以冻结已有参数，只训练一个分类层；也可以用分类标签继续更新部分或全部预训练参数，称为微调。预训练时擅长填空，能否提高分类效果仍需在同一批留出样本上检验。

## 二、两种预测目标怎样约束信息

| 对照项 | 原始 BERT 的掩码语言建模（MLM） | 原始 GPT 的因果语言建模（CLM） |
|---|---|---|
| 主体结构 | Transformer 编码器 | 仅使用解码器式的因果自注意力堆叠，无编码器交叉注意力 |
| 预测第 3 个词元 | 在改写后的整句中恢复原词元，可利用两侧信息 | 用第 2 个位置的输出预测第 3 个词元，右侧不可见 |
| 计分位置 | 被选作预测目标的位置 | 各有效的下一词元目标，标签相对输入错开一位 |
| 典型训练题 | 小林 / 去 / [MASK] / 办 / 贷款 → 银行 | 小林 / 去 → 银行；小林 / 去 / 银行 → 办 |

这里有两种不同的“遮挡”。换成 [MASK] 改变了**输入内容**；因果掩码限制**位置间的信息流动**。训练 GPT 时可以把整句放进同一批计算，各位置并行打分；不能让预测“银行”的状态预先读到“银行”。[只改右侧位置的键](attention-visual-lab.md#intervene)，看左边哪一行的读出会变。

原始 BERT 还使用了下一句预测任务。它的 MLM 约选取 15% 的词元做目标；在**被选中的位置里**，约 80% 换成 [MASK]，10% 随机替换，10% 保留原样。即使保留原样，该位置仍计入 MLM 损失。后续模型可以改变这些设计，不能把所有双向模型都等同于原始 BERT。

## 三、手算：为什么要先问分母

设原句为 $x$，改写后的输入为 $\tilde{x}$，被选位置的集合为 $M$。沿用第六讲的交叉熵，统一用以 2 为底的对数，单位为比特。下面只算词元预测，不包括下一句预测。

$$
L_{\mathrm{MLM}}=-\frac{1}{|M|}\sum_{i\in M}\log_2 p(x_i\mid\tilde{x})
$$

例如把“银行”和“贷款”同时遮住。假设在这同一份输入上，模型给两个原词的概率分别为 0.5 和 0.25。两项代价是 1 和 2，比特均值为 **1.5**。其余三个词是上下文，不进入分母。不能把两个恢复概率直接相乘，当作整句的自回归概率。

因果语言模型的例子里，先给定第一个词元，不另设句首和句尾标记。长度为 $n$ 的句子就有 $n-1$ 个待预测位置：

$$
L_{\mathrm{CLM}}=-\frac{1}{n-1}\sum_{i=2}^{n}\log_2 p(x_i\mid x_1,\ldots,x_{i-1})
$$

**独立演算。** 按“去、银行、办、贷款”的顺序，给定正确词元的条件概率为 0.5、0.5、0.25、0.5。请写出每一步的可见前缀、单项代价和平均损失。若只将“办”的概率从 0.25 改为 0.5，平均损失怎样变化？

??? note "核对答案：先遮住结果，自己把标签错开一格"
    四个前缀依次为“小林”“小林 去”“小林 去 银行”“小林 去 银行 办”。代价为 1、1、2、1，比特均值为 5/4 = 1.25。改动后为 4/4 = 1，减少 0.25。不能凭 1.25 小于 1.5 就判 GPT 更好：输入条件、目标位置都不同。

**选读。** 用给定标签打分和从分布中抽词分别发生在哪一步？[从目标右移追到选词](attention-bridge.md#decoding)。

## 四、可编辑实验：让计分位置显形

先运行。把掩码位置改成只留第 3 位；再按上面的独立演算改动“办”的概率。表中的数值由你指定，改变掩码后并不会自动重新估计真实模型的概率。这里检验的是**计分程序**。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day19-editor">训练目标与逐位置损失</label>
  <textarea id="day19-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import log2

tokens = "小林 去 银行 办 贷款".split()
masked = {3: 0.5, 5: 0.25}  # 位置从 1 开始，值为原词的示例概率
causal = {2: 0.5, 3: 0.5, 4: 0.25, 5: 0.5}


def evaluate(mode, probs):
    if not probs or not set(probs).issubset(range(1, len(tokens) + 1)):
        raise ValueError("检查目标位置：必须非空，并在句长以内")
    if mode == "CLM" and set(probs) != set(range(2, len(tokens) + 1)):
        raise ValueError("本例从第 2 位逐一预测到末位")
    corrupted = ["[MASK]" if i in probs else w
                 for i, w in enumerate(tokens, 1)]
    costs = []
    for i, p in sorted(probs.items()):
        if not 0 &lt; p &lt;= 1:
            raise ValueError("正确词元的概率应在 (0, 1] 内")
        visible = corrupted if mode == "MLM" else tokens[:i - 1]
        costs.append(-log2(p))
        print(i, " ".join(visible), "→", tokens[i - 1], round(costs[-1], 3))
    print(mode, "目标数", len(costs), "平均比特", round(sum(costs) / len(costs), 3))


evaluate("MLM", masked)
evaluate("CLM", causal)
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

**拓展实验：** [选做：在同一套小模型里比较双向掩码和因果预测](masked-generation.md)。

## 五、独立研究：如何只改变右文

为“小林 / 去 / □”写三对材料。每对保留同一前缀，改变后文提示的地点；例如“办 / 贷款”与“上 / 课”。挑选两个均能切成单个词元的地点候选。若分成的词元数不同，先换材料，避免一次填空与多次预测混在一起。

先不跑模型，写下三个设计决定：比较哪个位置、记录哪个概率、何种结果会让你放弃“右文影响本例选择”的预测。最后补写一个无法只靠这项实验回答的问题。

??? note "一种可检验的设计"
    在同一掩码模型、同一词表下，比较两种右文中“银行”在同一空位的概率，报告每对的差值和符号。把“办贷款”放在前一条件时，预期差值为正；若差值为零或反向，就不支持这一对的方向预测。可另用只给相同前缀的因果模型核对输入约束。几个词的变化不足以证明模型掌握了人类的场景知识，也没有控制不同模型的训练语料和规模。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B"><h4>从 100 个可选词元中选了 15 个目标，其中 12 个显示为 [MASK]。本例 MLM 平均损失的分母是多少？</h4><button type="button" data-option="A">12</button><button type="button" data-option="B">15</button><p class="cl-explanation" hidden>被选中的目标全部计分，不能只数可见的掩码符号。</p></section>
  <section class="cl-question" data-correct="A"><h4>训练时整句并行计算，预测“银行”的状态能否读到“贷款”？</h4><button type="button" data-option="A">因果掩码下不能</button><button type="button" data-option="B">并行就能</button><p class="cl-explanation" hidden>计算是否并行与每个位置能看见哪些输入是两个问题。</p></section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 2</p>
</div>

**读原文。** 对照 [Devlin 等，BERT，§3.1](https://aclanthology.org/N19-1423.pdf) 与 [Radford 等，Generative Pre-Training，§3.1 式 (1)](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)，分别标出输入、预测目标和允许利用的上下文。原文使用对数似然时，留意最大化似然与最小化负对数似然的方向。

[上一讲](18-transformer.md) · [返回模块](modules/module-05.md) · [下一讲](20-llm-generation.md)

**离线实验：** [Python 源码](assets/labs/19-pretrained-language-models.py)。下载后用本地 Python 3 运行，无需第三方库。
