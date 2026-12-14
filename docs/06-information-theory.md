# 第六讲 · 信息论

**建议 75–90 分钟。** 上一讲研究怎样用概率描述事件。这一讲把概率变成可比较的分数。假设你要评估两份天气预报，它们都给出晴天和雨天的概率。只看预测对了几天，会漏掉哪些信息？

## 预备知识｜先学会读对数和求和

$\log_2 8=3$ 的意思是 2 的三次方等于 8。同理，$\log_2(1/8)=-3$。概率小于 1 时，对数为负，加一个负号便得到正的损失。

| 概率 | 写成 2 的幂 | 负对数损失 |
|---:|---:|---:|
| 1 | $2^0$ | 0 bit |
| 1/2 | $2^{-1}$ | 1 bit |
| 1/4 | $2^{-2}$ | 2 bit |
| 1/8 | $2^{-3}$ | 3 bit |

公式里 $\sum_x$ 表示对每种结果各算一项，再把所有项相加。例如晴、雨只有两项。**加权平均**沿用上节的期望。一个损失出现六次、另一个出现两次，按 6/8 和 2/8 加权，等于把八次损失逐项加起来再除以 8。

??? note "手算检查：三次预测分别给实际结果 1/2、1/4 和 1/2，平均损失是多少？"
    三项损失是 1、2、1 bit，平均为 4/3 bit。第七讲会直接对一句话的各预测位置做这一步。

## 一、单次结果带来多少信息

一份预报说晴天概率是 3/4，雨天概率是 1/4。后来下雨了。因为预报认为雨较少见，看到雨比看到晴更出乎意料。概率为 $p(x)$ 的结果 $x$ 发生时，用下面的式子衡量这一次的意外程度，单位是 bit。

$$
I(x)=-\log_2 p(x)
$$

| 看到的结果 | 预报概率 | 自信息量 |
|---|---:|---:|
| 雨 | 1/4 | 2 bit |
| 晴 | 3/4 | 约 0.415 bit |

一件事若必然发生，概率为 1，自信息量就是 0。为什么用对数？如果两次独立观测各自发生的概率是 1/2，那么两次都发生的概率是 1/4。取负对数后，单次的 1 bit 恰好加成 2 bit。这个把乘法变成加法的性质，之后计算长词序列时也用得上。

## 二、熵衡量事前的不确定性

**熵是按实际概率加权的平均自信息量。** 假设这里的八天里晴六天、雨两天。把相对频率当作分布 $P$ 的估计，晴占 3/4，雨占 1/4。计算平均值时，将晴天的分数乘 3/4，雨天的分数乘 1/4。

$$
H(P)=-\sum_x P(x)\log_2 P(x)
$$

展开后有两项。晴天损失较低但占 3/4，雨天损失较高但只占 1/4。

$$
H(P)=\frac{3}{4}\bigl(-\log_2(3/4)\bigr)+\frac{1}{4}\bigl(-\log_2(1/4)\bigr)
\approx 0.311+0.500=0.811
$$

这张表的熵约为 **0.811 bit**。如果晴雨各占一半，两种结果的自信息量都是 1 bit，平均也等于 1 bit。如果八天全晴，熵是 0 bit。概率为零的结果对熵的贡献按极限记为 0。

??? note "先判断，再看答案"
    比较“七天晴、一天雨”和“四天晴、四天雨”。后者的熵更大，因为两种结果的概率更接近，事前更难猜中。单次罕见雨天可以很意外，但它只在平均值里占 1/8。

## 三、交叉熵衡量一份预测分布

实际观测仍是晴六天、雨两天。用 $P$ 表示观测到的频率，用 $Q$ 表示预报给出的概率。每一天，我们用 $Q$ 对当天实际出现的结果打分，再用 $P$ 加权求平均。

$$
H(P,Q)=-\sum_x P(x)\log_2 Q(x)
$$

| 预报 $Q$ | 晴 | 雨 | 对八天观测的交叉熵 |
|---|---:|---:|---:|
| 甲 | 1/2 | 1/2 | 1.000 bit |
| 乙 | 3/4 | 1/4 | 约 0.811 bit |
| 丙 | 1 | 0 | 无穷大 |

甲对每天的实际结果都给了 1/2，因此每天损失 1 bit。乙的预测刚好等于这批观测的经验分布，所以这里的交叉熵等于观测熵。丙有两天把实际出现的结果赋为零概率，因此负对数损失发散。逐项核对甲的平均损失时，晴天项为 3/4 × 1 = 0.75，雨天项为 1/4 × 1 = 0.25，总和为 1。观察频率决定乘数，预测概率决定对数里的数。真实评估应当先确定模型，再在独立的测试数据上打分。这里用同一组计数演示算式。

## 四、困惑度把平均损失转回直观尺度

当交叉熵用以 2 为底的对数计算时，困惑度是

$$
\mathrm{PP}=2^{H(P,Q)}
$$

甲的困惑度是 2，相当于每次都在两个等可能结果之间猜。乙约为 1.755，可以把它理解为与平均损失对应的“等可能选项数”，所以可以出现小数。比较语言模型的困惑度时，应使用相同测试语料、分词方式和计分口径。

**选读。** 两段文字长度不同时，先算段均值再平均会错在哪里？[用四个预测位置检查分母](statistics-bridge.md#denominator)。

## 五、互信息衡量线索能减少多少不确定性

给这八天再加一个早晨是否收到提醒的字段。两天雨天都收到提醒，六天晴天中有两天收到提醒。

| 提醒状态 | 晴 | 雨 | 合计 |
|---|---:|---:|---:|
| 有提醒 | 2 | 2 | 4 |
| 无提醒 | 4 | 0 | 4 |

记天气为 $X$，提醒状态为 $Y$。收到提醒时晴雨各半，天气熵为 1 bit。没收到提醒时，这组样本全部为晴，天气熵为 0。按两组各占一半加权，得知提醒状态后，剩余的不确定性 $H(X\mid Y)$ 是 0.5 bit。

$$
I(X;Y)=H(X)-H(X\mid Y)\approx 0.811-0.500=0.311
$$

虽然单看“有提醒”这一组，天气反而更难猜，但把两组都计入后，平均不确定性降低了。互信息描述变量之间的统计依赖，表里的数值只适用于这组教学数据。

## 六、改一行 Python，比较三份预报

先用默认设置运行。然后把 <code>forecast</code> 改成 <code>{"晴": 3 / 4, "雨": 1 / 4}</code>，观察交叉熵和困惑度怎样变化。最后把雨的概率设为 0、晴的概率设为 1，看看两次雨天怎样影响分数。

<div class="cl-widget cl-code-lab" data-cl-widget="text-lab">
  <label for="day6-editor">预报评分实验代码</label>
  <textarea id="day6-editor" class="cl-code-editor" data-text-code spellcheck="false">
from math import log2

# 八天的虚构观测：晴六天，雨两天。
distribution = {"晴": 6 / 8, "雨": 2 / 8}
forecast = {"晴": 1 / 2, "雨": 1 / 2}


def cross_entropy(observed, predicted):
    """计算每次观测的平均负对数概率，单位为 bit。"""
    if any(probability &lt; 0 for probability in predicted.values()):
        raise ValueError("预测概率不能为负")
    if abs(sum(predicted.values()) - 1) &gt; 1e-9:
        raise ValueError("预测概率之和必须为 1")
    loss = 0.0
    for outcome, frequency in observed.items():
        if frequency == 0:
            continue
        probability = predicted.get(outcome, 0)
        if probability == 0:
            return float("inf")
        loss -= frequency * log2(probability)
    return loss


entropy = cross_entropy(distribution, distribution)
loss = cross_entropy(distribution, forecast)
print(f"观测熵：{entropy:.4f} bit")
print(f"交叉熵：{loss:.4f} bit")
print(f"困惑度：{2 ** loss:.4f}")
</textarea>
  <button type="button" class="cl-primary" data-text-run>运行 Python</button>
  <pre class="cl-code-output" data-text-output aria-live="polite">首次运行需要联网加载 Python 环境。</pre>
</div>

下一讲会把“当天实际发生的天气”换成“下一个实际出现的词”。预测分布会根据前面的词改变，平均负对数概率和困惑度仍可以用来评估。

## 当堂检查

<div class="cl-quiz" data-cl-quiz>
  <section class="cl-question" data-correct="B">
    <h4>1. 对一次实际发生的结果，模型给出的概率从 1/2 降到 1/4，损失如何变化？</h4>
    <button type="button" data-option="A">从 2 bit 降到 1 bit</button><button type="button" data-option="B">从 1 bit 升到 2 bit</button>
    <p class="cl-explanation" hidden>概率越小，负对数损失越大。</p>
  </section>
  <section class="cl-question" data-correct="A">
    <h4>2. 比较两份预报时，交叉熵的加权比例来自哪里？</h4>
    <button type="button" data-option="A">观测结果的频率</button><button type="button" data-option="B">预报自身给出的概率</button>
    <p class="cl-explanation" hidden>观测频率决定各项出现多少次，预报概率决定每项的损失。</p>
  </section>
  <section class="cl-question" data-correct="B">
    <h4>3. 如果提醒和天气独立，知道提醒以后，平均不确定性会减少多少？</h4>
    <button type="button" data-option="A">1 bit</button><button type="button" data-option="B">0 bit</button>
    <p class="cl-explanation" hidden>独立时，每组的天气分布都和整体相同，所以互信息为 0。</p>
  </section>
  <div class="cl-quiz-actions"><button class="cl-primary" type="button" data-cl-check>检查答案</button><button class="cl-button" type="button" data-cl-reset>重新作答</button></div>
  <p class="cl-feedback" data-cl-feedback aria-live="polite">已答题目：0 / 3</p>
</div>

[课后练习](https://github.com/bruce9920/computational-linguistics-course/blob/main/exercises/06-information-theory.md) · [参考答案](https://github.com/bruce9920/computational-linguistics-course/blob/main/solutions/06-information-theory.md) · [上一讲](05-probability.md) · [下一讲](07-ngram-language-model.md)
