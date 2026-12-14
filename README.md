# 计算语言学：理论、方法与研究实践

<p align="center">
  <strong>Computational Linguistics · Theory, Methods & Research Practice</strong><br>
  从语言学问题出发，学习形式化表示、计算建模、实验分析与独立研究。
</p>

<p align="center">
  <a href="https://bruce9920.github.io/computational-linguistics-course/"><strong>🌐 在线课程网站</strong></a> ·
  <a href="docs/course-outline.md">📚 24 周课程大纲</a> ·
  <a href="docs/01-introduction.md">🚀 从第一课开始</a> ·
  <a href="docs/learning-guide.md">🧭 学习指南</a>
</p>

<p align="center">
  <img alt="GitHub repo size" src="https://img.shields.io/github/repo-size/bruce9920/computational-linguistics-course">
  <img alt="GitHub last commit" src="https://img.shields.io/github/last-commit/bruce9920/computational-linguistics-course">
  <img alt="License" src="https://img.shields.io/github/license/bruce9920/computational-linguistics-course">
  <img alt="Course length" src="https://img.shields.io/badge/course-24%20weeks-2563eb">
</p>

---

## 这是一门怎样的课程？

这是一套面向中文学习者的计算语言学系统课程。课程以语言学问题为起点，逐步学习自然语言的形式化表示、统计建模、神经网络方法与大语言模型研究，并通过编程练习和研究项目把方法落实到真实语言材料中。

**课程主线：语言现象 → 形式化表示 → 计算模型 → 语料与实验 → 语言学解释**

> 本项目按个人学习进度持续建设。课程大纲是完整规划，具体讲义、代码和练习会逐步发布；未完成的内容会明确标记，不以规划冒充已完成材料。

## 从这里开始

| 你想做什么 | 入口 |
|---|---|
| 从第 14 讲继续 | [机器学习与文本分类](docs/14-text-classification.md) |
| 开始收官项目 | [独立研究项目](docs/24-independent-research.md) |
| 第一次学习 | [第一课：什么是计算语言学？](docs/01-introduction.md) |
| 查看完整安排 | [24 周课程大纲](docs/course-outline.md) |
| 了解每周怎么学 | [学习指南](docs/learning-guide.md) |
| 查看代码实践 | [Notebooks](notebooks/README.md) |
| 做课后练习 | [Exercises](exercises/README.md) |
| 查看综合项目 | [Projects](projects/README.md) |

## 课程地图

| 模块 | 周次 | 内容 | 当前状态 |
|---|---:|---|---|
| [01 计算语言学基础与语言形式化](docs/modules/module-01.md) | 1–4 | 学科导论、形式语法、语料标注、文本计算 | 讲义与练习已整理 |
| [02 统计计算语言学](docs/modules/module-02.md) | 5–9 | 概率论、信息论、N-gram、平滑、HMM/CRF | 已发布第 5–9 讲 |
| [03 语言学核心问题的计算分析](docs/modules/module-03.md) | 10–13 | 形态、句法、语义、语用与篇章 | 已发布第 10–13 讲 |
| [04 机器学习与神经网络 NLP](docs/modules/module-04.md) | 14–18 | 分类、词向量、RNN、Attention、Transformer | 讲义与练习已整理 |
| [05 大语言模型与前沿研究](docs/modules/module-05.md) | 19–21 | BERT/GPT、生成机制、生成结果评价 | 讲义与练习已整理 |
| [06 学术论文阅读与独立研究](docs/modules/module-06.md) | 22–24 | 论文阅读、研究复现、独立项目 | 讲义与练习已整理 |

## 学习方式

每周原则上安排四次学习：

1. **理论课**：理解新概念与基本原理。
2. **深入课**：推导公式，分析语言案例。
3. **实践课**：使用 Python 编程，实现算法或分析语料。
4. **巩固课**：完成练习、阅读论文并总结知识。

## 希望完成的实践成果

- 中文语料处理工具：文本清洗、分词、词频统计与语言特征分析。
- 统计语言模型：独立实现 N-gram，理解概率估计与困惑度。
- 中文文本分类系统：语料构建、特征提取、模型训练与评价。
- Transformer 机制分析：理解自注意力计算及上下文建模。

## 项目结构

    computational-linguistics-course/
    ├── docs/                 # 在线教材
    │   ├── modules/          # 六大课程模块
    │   ├── index.md          # 网站首页
    │   ├── course-outline.md # 24 周完整大纲
    │   └── 01-introduction.md
    ├── notebooks/            # Jupyter 代码实践
    ├── exercises/            # 章节练习
    ├── solutions/            # 参考答案
    ├── projects/             # 综合实践项目
    ├── datasets/             # 数据集说明
    ├── mkdocs.yml            # 网站配置
    └── requirements.txt

## 本地阅读与运行

    git clone https://github.com/bruce9920/computational-linguistics-course.git
    cd computational-linguistics-course
    python -m pip install -r requirements.txt
    mkdocs serve

浏览器打开终端提示的本地地址即可预览课程网站。第 14–24 讲的 Python 实验也可从各讲下载，使用标准库离线运行。

## 参考资源

- Jurafsky & Martin, *Speech and Language Processing*：[在线教材](https://web.stanford.edu/~jurafsky/slp3/)
- [Aaron Steven White — Introduction to Computational Linguistics](https://github.com/aaronstevenwhite/intro-to-cl)
- [fastai — A Code-First Introduction to NLP](https://github.com/fastai/course-nlp)

## 许可与引用

课程原创讲义与代码按仓库 [MIT License](LICENSE) 发布。第三方图片、语料、论文和教材内容仍遵循其原有版权与许可；引用时请注明来源。


## 已发布课程的本地验证

在仓库根目录使用 Python 3.10+：

~~~bash
python -m unittest discover -s tests -v
python src/linguistics/genre_confounding.py
python src/grammar/recursive_np.py
python src/corpus/corpus_lab.py
~~~

站点的图示保存在 docs/assets/images/，课堂交互使用原生 JavaScript，浏览器上不需要 Python 服务。Python 实验和网页交互分别实现相同的教学思想，但两种语言的伪随机数序列并不要求完全一致。

