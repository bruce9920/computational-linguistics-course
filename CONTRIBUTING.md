# 帮下一位读者少卡一步

不必先会 Git。打开 [新建 Issue](https://github.com/bruce9920/computational-linguistics-course/issues/new)，可直接照下面四行写。GitHub 上的反馈会公开，请先遮去姓名、学号、账号、密钥及未授权材料。

- 课程页面或讲次：
- 我做了什么，看到了什么：
- 我原以为会看到什么：
- 依据：一行算式、一句自拟反例、报错信息或可公开的出处。

例如：“第 1 讲，甲馆取 2 篇介绍、8 篇须知时，我算出 18，网页是 14.4。我算的是 (24 + 12) ÷ 2，为什么不能直接平均？”读到哪一步产生疑问，本身就是有用的反馈。

想直接修改？请把一次改动尽量限定在一个问题，说明改前、改后的差别。改动代码时附上复现步骤或测试。安装 [README 中的依赖](README.md)后，在仓库根目录运行：

~~~bash
python -m unittest discover -s tests -v
python -m mkdocs build --strict
~~~

如果改了课堂互动，再用浏览器检查键盘操作和手机窄屏布局。请只提交有权分享的文字、数据和图像。

如果某个术语在正文出现却搜不到，可以调整 `config/search-terms.txt`（每行一个词）并运行 `node tests/test_built_search.cjs` 检查构建结果。建议附上搜索词和预期命中的页面，不用为整句加词。
