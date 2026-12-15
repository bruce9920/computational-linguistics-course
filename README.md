# 计算语言学：理论、方法与研究实践

**[5 分钟做第一个汉语实验](https://bruce9920.github.io/computational-linguistics-course/start-here/)** · [在线课程](https://bruce9920.github.io/computational-linguistics-course/) · [24 周大纲](https://bruce9920.github.io/computational-linguistics-course/course-outline/) · [第一讲](https://bruce9920.github.io/computational-linguistics-course/01-introduction/)

假设两家博物馆的展览介绍，平均句长只差 2 个字。参观须知也只差 2 个字。把两类文章合在一起，差距能超过 9 个字吗？打开上面的实验，换一次抽样比例，再用三个问题检查自己的判断。不用登录或安装软件。

这是一门用中文讲授的计算语言学（Computational Linguistics）开放课程。**24 讲核心讲义、6 个模块**，从汉语歧义、分词与统计语言模型，讲到 Transformer、大模型评价与独立研究。项目与拓展实验可选，不计入 24 讲。

## 从你想解决的问题开始

| 你想学什么 | 试学路线 | 做完留下什么 |
|---|---|---|
| 没写过代码，先看汉语例子 | [第 1 讲 · 歧义](https://bruce9920.github.io/computational-linguistics-course/01-introduction/) → [第 3 讲 · 抽样](https://bruce9920.github.io/computational-linguistics-course/03-corpus-design/) → [第 4 讲 · 分词](https://bruce9920.github.io/computational-linguistics-course/04-text-computing/) → [第 7 讲 · 语言模型](https://bruce9920.github.io/computational-linguistics-course/07-ngram-language-model/) | 同一段文本换词典前后的词频表 |
| 会 Python，想练文本分类 | [第 14 讲 · 分类](https://bruce9920.github.io/computational-linguistics-course/14-text-classification/) → [校园通知项目](https://bruce9920.github.io/computational-linguistics-course/classification-project/) | 120 条自拟通知上的三种方法、混淆矩阵和误判原文 |
| 想评价大模型回答 | [第 21 讲 · 答案与引用](https://bruce9920.github.io/computational-linguistics-course/21-llm-language-research/) → [证据核查](https://bruce9920.github.io/computational-linguistics-course/evidence-checker/) → [第 24 讲 · 独立研究](https://bruce9920.github.io/computational-linguistics-course/24-independent-research/) | 一份区分“答对了”和“引对了”的评价方案 |

[学习指南](https://bruce9920.github.io/computational-linguistics-course/learning-guide/) · [论文导读](https://bruce9920.github.io/computational-linguistics-course/paper-library/) · [实验、代码与 Notebooks](https://bruce9920.github.io/computational-linguistics-course/notebooks/) · [课后练习与答案](https://bruce9920.github.io/computational-linguistics-course/exercises/) · [综合项目](https://bruce9920.github.io/computational-linguistics-course/projects/)

## 可以直接运行的实验

- [校园通知语言模型](https://bruce9920.github.io/computational-linguistics-course/ngram-project/)：用训练集计数，在验证集选择平滑系数，最后比较测试集困惑度。
- [从零训练 Skip-gram](https://bruce9920.github.io/computational-linguistics-course/skipgram-training/)：“停运”和“复运”含义相反，向量为什么会很接近？
- [双头 Transformer 前向实验](https://bruce9920.github.io/computational-linguistics-course/transformer-forward/)：改动未来词元，观察因果掩码下哪些位置不该变化。

网页中的 Python 编辑器首次运行需要联网加载环境。以上实验也可以下载脚本，用本地 Python 标准库运行，无需 GPU 或付费 API。

## 本地运行与验证

使用 Python 3.10 或更高版本。先克隆仓库，直接复算入门实验：

~~~bash
git clone https://github.com/bruce9920/computational-linguistics-course.git
cd computational-linguistics-course
python src/linguistics/genre_confounding.py
~~~

第一行输出对应两馆文章比例不同的情形，第二行对应比例相同的情形。看两行的 `difference`，按一位小数比较。

要在本地预览网站，可在虚拟环境中运行：

~~~bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m mkdocs serve
~~~

浏览器打开终端显示的本地地址。[讲义](docs/)与[可下载实验](docs/assets/labs/)在 `docs/` 下，另有[教学数据](datasets/)、[项目脚本](projects/)和[自动测试](tests/)。

## 一起改进课程

哪一步没讲清、哪个答案对不上，或有更有意思的汉语反例？[提交一条 Issue](https://github.com/bruce9920/computational-linguistics-course/issues/new)，附上页面链接和例子即可。也可以按[贡献指南](CONTRIBUTING.md)发起修改。

如果这门课帮你弄懂了一个问题，欢迎点个 **Star**，方便以后回来继续学。

## 参考与许可

- Jurafsky & Martin, [Speech and Language Processing](https://web.stanford.edu/~jurafsky/slp3/)
- Aaron Steven White, [Introduction to Computational Linguistics](https://github.com/aaronstevenwhite/intro-to-cl)
- fastai, [A Code-First Introduction to NLP](https://github.com/fastai/course-nlp)

原创讲义与代码按 [MIT License](LICENSE) 发布。第三方论文与译稿遵循页面注明的许可；[BERT 主文中文译稿](docs/paper-chinese/bert-translation.md)与 [FActScore 中文核心节译](docs/paper-chinese/factscore-translation.md)按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 提供，不适用仓库根 MIT 许可。[中英逐段对读课](docs/paper-parallel/index.md)中标注的原文和中译同样按各页所列许可提供。第三方图片、语料和教材仍遵循其原有许可。
