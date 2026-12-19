# 计算语言学：理论、方法与研究实践

**面向中文及语言学初学者的免费计算语言学开放课程。**

课程主体已完成并上线：**6 个模块、24 讲核心课程、20 篇经典论文索引**。课程从汉语歧义和语言形式化出发，逐步进入语料处理、统计建模、机器学习、神经网络、大语言模型与独立研究，配有学习路线、可交互实验、代码实践和课后练习。

**[进入在线课程](https://bruce9920.github.io/computational-linguistics-course/)** · [从第 1 讲开始](https://bruce9920.github.io/computational-linguistics-course/01-introduction/) · [24 讲课程大纲](https://bruce9920.github.io/computational-linguistics-course/course-outline/) · [学习指南](https://bruce9920.github.io/computational-linguistics-course/learning-guide/)

---

## 项目介绍

计算语言学连接语言学问题与计算方法。本课程以具体语言现象为入口，带学习者把自然语言转化为可观察、可标注、可计算的数据，再通过统计模型、机器学习和实验分析检验解释。

课程面向中文、语言学及相关专业的初学者设计，不要求一开始就具备编程基础。学习者可以先从汉语实例理解问题，再逐步学习形式化表示、算法原理和 Python 实践。

## 课程结构

24 讲核心课程分为六个模块，覆盖从基础概念到研究实践的完整学习路径。

| 模块 | 讲次 | 主要内容 |
|---|---:|---|
| [模块一：计算语言学基础与语言形式化](https://bruce9920.github.io/computational-linguistics-course/modules/module-01/) | 1–4 | 学科导论、形式化表示、语料库与标注、文本计算 |
| [模块二：统计计算语言学](https://bruce9920.github.io/computational-linguistics-course/modules/module-02/) | 5–9 | 概率论、信息论、N-gram 语言模型、平滑、序列标注 |
| [模块三：语言学核心问题的计算分析](https://bruce9920.github.io/computational-linguistics-course/modules/module-03/) | 10–13 | 词法、句法、语义、语用与篇章分析 |
| [模块四：机器学习与神经网络 NLP](https://bruce9920.github.io/computational-linguistics-course/modules/module-04/) | 14–18 | 文本分类、词向量、神经网络、Attention、Transformer |
| [模块五：大语言模型与前沿研究](https://bruce9920.github.io/computational-linguistics-course/modules/module-05/) | 19–21 | 预训练语言模型、文本生成、大模型语言研究与评价 |
| [模块六：学术论文阅读与独立研究](https://bruce9920.github.io/computational-linguistics-course/modules/module-06/) | 22–24 | 论文阅读、经典研究复现、独立研究设计 |

查看[完整课程大纲](https://bruce9920.github.io/computational-linguistics-course/course-outline/)。

## 按学习目标选择路线

| 学习目标 | 推荐入口 | 学习产出 |
|---|---|---|
| 没有编程基础，先理解计算语言学 | [第 1 讲：计算语言学导论](https://bruce9920.github.io/computational-linguistics-course/01-introduction/) → 第 3、4、7 讲 | 理解语言现象如何转化为数据与概率模型 |
| 会 Python，想学习文本分类 | [第 14 讲：文本分类](https://bruce9920.github.io/computational-linguistics-course/14-text-classification/) → [校园通知分类项目](https://bruce9920.github.io/computational-linguistics-course/classification-project/) | 比较分类方法，分析混淆矩阵与误判样例 |
| 想评价大模型回答、开展小型研究 | [第 21 讲：大模型语言研究](https://bruce9920.github.io/computational-linguistics-course/21-llm-language-research/) → [证据核查实验](https://bruce9920.github.io/computational-linguistics-course/evidence-checker/) → [第 24 讲：独立研究](https://bruce9920.github.io/computational-linguistics-course/24-independent-research/) | 设计评价标准，核对回答与证据，形成研究方案 |

更多学习建议见[学习指南](https://bruce9920.github.io/computational-linguistics-course/learning-guide/)。

## 可交互实验与实践项目

课程不仅讲解概念，也通过可操作的实验帮助学习者理解算法、比较方法并分析结果。

- **[校园通知分类](https://bruce9920.github.io/computational-linguistics-course/classification-project/)**：使用 120 条自拟通知，比较多数类基线、伯努利朴素贝叶斯和逻辑回归；通过固定的数据划分、混淆矩阵和原文错例分析误报与漏报。
- **[校园通知语言模型](https://bruce9920.github.io/computational-linguistics-course/ngram-project/)**：从语料计数、概率估计和平滑出发，比较模型在留出数据上的表现。
- **[Skip-gram 训练实验](https://bruce9920.github.io/computational-linguistics-course/skipgram-training/)**：从训练过程理解词向量如何根据上下文学习。
- **[双头 Transformer 前向实验](https://bruce9920.github.io/computational-linguistics-course/transformer-forward/)**：观察注意力计算与因果掩码如何影响模型可见的信息。
- **[限定材料的自动证据核查](https://bruce9920.github.io/computational-linguistics-course/evidence-checker/)**：对照回答与给定材料，检查结论是否有证据支持。

另有统计、神经网络、注意力机制等可视化与拓展实验，入口见[实验与代码实践](https://bruce9920.github.io/computational-linguistics-course/notebooks/)和[综合项目](https://bruce9920.github.io/computational-linguistics-course/projects/)。

## 配套学习资源

- **[20 篇经典论文索引](https://bruce9920.github.io/computational-linguistics-course/paper-classics/)**：按研究主题组织经典论文，提供中文导读、重点内容讲解及论文对读入口。
- **[经典论文精读](https://bruce9920.github.io/computational-linguistics-course/paper-library/)**：围绕论文原文、方法、公式和图表开展阅读。
- **[课后练习与参考答案](https://bruce9920.github.io/computational-linguistics-course/exercises/)**：覆盖概念辨析、语言分析、公式推导、编程实践和研究设计。
- **[学习指南](https://bruce9920.github.io/computational-linguistics-course/learning-guide/)**：提供分目标学习路线、术语检索建议、每周学习安排和阶段自查方式。
- **[代码与 Notebook](https://bruce9920.github.io/computational-linguistics-course/notebooks/)**：整理课程配套代码和可复现实验。

## 本地运行

需要 Python 3.10 或更高版本。

```bash
git clone https://github.com/bruce9920/computational-linguistics-course.git
cd computational-linguistics-course

# 运行基础示例
python src/linguistics/genre_confounding.py

# 安装依赖、运行测试并启动本地课程网站
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m mkdocs serve
```

浏览器打开终端显示的本地地址即可预览网站。课程讲义与实验资源主要位于 `docs/`，教学数据位于 `datasets/`，项目脚本位于 `projects/`，自动化测试位于 `tests/`。

部分网页交互实验需要联网加载浏览器端 Python 环境；对应脚本也可下载后在本地运行。基础实验不需要 GPU 或付费 API。

## 技术与项目协作

- **课程站点：** MkDocs Material。
- **实验与数据处理：** Python、Jupyter Notebook。
- **交互展示：** HTML、CSS、JavaScript。
- **版本管理与协作：** Git、GitHub、Pull Request。
- **质量检查：** Python 单元测试及前端交互回归测试；通过 GitHub Actions 执行自动化检查与部署。

欢迎通过 [GitHub Issues](https://github.com/bruce9920/computational-linguistics-course/issues/new) 反馈讲义问题、实验错误或学习建议。提交反馈时请附上对应页面链接和复现步骤。

如果课程对你有帮助，欢迎给项目点一个 **Star**。

## 参考资料与许可

课程参考资料包括：

- Jurafsky & Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/)
- Aaron Steven White, [Introduction to Computational Linguistics](https://github.com/aaronstevenwhite/intro-to-cl)
- fastai, [A Code-First Introduction to NLP](https://github.com/fastai/course-nlp)

原创讲义与代码按 [MIT License](LICENSE) 发布。第三方论文、译稿、图片、语料和教材遵循各自页面注明的许可及原有授权，不因仓库采用 MIT License 而改变。BERT 与 FActScore 页面中的原文、原图表及非官方译稿按页面注明的 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供；20 篇经典论文索引中的对读原文、译稿与原件按各页面标明的授权使用，部分材料采用 CC BY-NC-SA 3.0。
