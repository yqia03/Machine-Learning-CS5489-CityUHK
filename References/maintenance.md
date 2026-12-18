# CS5489 · Maintenance · 维护说明

Build from `content/` with Python and lxml. Review the paths and catalog together. Keep complete asset directories with the original HTML slides. Commit regenerated `docs/`.

使用已有 Python 和 lxml 从 `content/` 构建。同步检查资料清单和预览映射。HTML 课件与配套资源一起移动。提交更新后的 `docs/`。

[Catalog](../materials/catalog.json) · [Preview paths](../materials/paths.json) · [Build requirements](../requirements-build.txt)

```sh
python3 -B scripts/build.py
python3 -B scripts/stage_pages.py ../preview-cs5489
```

Run from the repository root using the existing project environment. 从仓库根目录使用已有构建环境执行。

[Shared templates and validation · 共享模板与验证](https://github.com/yqia03/CityUHK-MScAI-Coursework/tree/main/platform) · [Course home · 课程主页](../)
