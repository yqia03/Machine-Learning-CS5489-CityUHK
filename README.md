# CS5489 机器学习手册

[在线阅读](https://yqia03.github.io/Machine_Learning-learning-notes-and-files-CityUHK-cs5489/) · [作业与项目](https://yqia03.github.io/Machine_Learning-learning-notes-and-files-CityUHK-cs5489/assignments/) · [课堂资料索引](https://yqia03.github.io/Machine_Learning-learning-notes-and-files-CityUHK-cs5489/materials/)

City University of Hong Kong · CS5489 Machine Learning。十二讲的中文学习笔记保留英文术语、推导、图表、算例和资料定位。网页支持全站搜索、深浅主题和本机阅读进度。

**Final Cheat Sheet · 期末速查**　[英文彩色版 PDF](https://yqia03.github.io/Machine_Learning-learning-notes-and-files-CityUHK-cs5489/files/exams/finals/CS5489-final-cheatsheet-en.pdf) · [英文 LaTeX 源文件](https://yqia03.github.io/Machine_Learning-learning-notes-and-files-CityUHK-cs5489/files/exams/finals/CS5489-final-cheatsheet-en.tex) · [手写扫描版 PDF](https://yqia03.github.io/Machine_Learning-learning-notes-and-files-CityUHK-cs5489/files/exams/finals/CS5489-final-cheatsheet-handwritten.pdf)

| 讲次 | 笔记主题 | 课程资料 |
| --- | --- | --- |
| 01 | 机器学习、Python 与概率 | [Lecture 01](materials/lecture-01/) |
| 02 | 贝叶斯分类与文本分类 | [Lecture 02](materials/lecture-02/) |
| 03 | 逻辑回归、支持向量机与特征工程 | [Lecture 03](materials/lecture-03/) |
| 04 | 回归、正则化与集成学习 | [Lecture 04](materials/lecture-04/) |
| 05 | 神经网络与反向传播 | [Lecture 05](materials/lecture-05/) |
| 06 | 卷积神经网络与正则化 | [Lecture 06](materials/lecture-06/) |
| 07 | 训练深层网络与迁移学习 | [Lecture 07](materials/lecture-07/) |
| 08 | 降维与流形学习 | [Lecture 08](materials/lecture-08/) |
| 09 | 聚类与图像分割 | [Lecture 09](materials/lecture-09/) |
| 10 | 自编码器与深度生成模型 | [Lecture 10](materials/lecture-10/) |
| 11 | 大语言模型的训练与推理 | [Lecture 11](materials/lecture-11/) |
| 12 | 视觉语言模型与图文对齐 | [Lecture 12](materials/lecture-12/) |

- [Tutorials](Tutorials/) 按练习编号收录 Notebook 与配套数据。
- [Assignment · 个人作业](Assignment/)收录空白模板、可公开的配套数据和阅读资料。[作业与项目](https://yqia03.github.io/Machine_Learning-learning-notes-and-files-CityUHK-cs5489/assignments/)按作业提供直接入口。含真实联系方式的原始短信和测试标签通过作业页面的 Canvas 链接获取。
- [Project · 小组项目](Project/)汇总选题、评分表和交付要求。[NER 实体边界评估示例](Project/ner-span-evaluation/)用虚构文本演示逐词准确率与实体 F1 的差别，不含小组提交数据、代码或结果。
- [考试资料](materials/exams/)收录历年试题与已有参考答案。课程当前通知和有访问限制的文件请登录 Canvas。
- [资料许可与归属](THIRD_PARTY_NOTICES.md)列出界面代码及课堂资料的出处。

## 更新网页

源笔记在 `content/weeks/`，讲义与试卷在 `materials/`，其他资料分别在 `Tutorials/`、`Assignment/` 与 `Project/`，网站输出在 `docs/`。资料索引为 `materials/catalog.json`。既有网站预览链接保持不变。更新笔记或资料索引后运行：

```sh
python3 -m pip install -r requirements-build.txt
python3 scripts/build.py
python3 scripts/stage_pages.py /path/to/empty/site-directory
```

推送到 `main` 后，GitHub Actions 将已构建的页面和可预览的课堂资料部署到 GitHub Pages。

## 学习平台与维护

[课程总览](https://yqia03.github.io/CityUHK-MScAI-Coursework/zh.html) · [共享模板仓库](https://github.com/yqia03/CityUHK-MScAI-Coursework)

正文以 `content/` 为准。共享样式与导航在同步时更新。发布前重新生成 `docs/`，再核对作业、资料白名单与英文及手写速查表。公共模板与课程元数据的同步方法见总览仓库的 `platform/README.md`。
