# Catppuccin Latte 图标

为 [Winc](https://winc.si/) 提供 [Catppuccin Latte](https://github.com/catppuccin/vscode-icons)
配色的文件图标。图标保留 Latte 自身的颜色，在文件树、Git 视图、编辑器标签页、快速打开、搜索结果
以及列出文件的菜单中替换 Winc 内置图标；未列出的文件名继续使用内置图标。

## 内容

388 个彩色 SVG 图标，389 个 `fileIcons` 条目，覆盖 **727 个扩展名**与 **1170 个完整文件名**。
`webpack` 有 177 个文件名，因此条目拆成两个，以满足每个条目最多 128 个名称的限制。

Winc 对完整文件名区分大小写，而 VS Code 不区分。上游主题把小写形式作为键，因此插件同时列出常见
文件的习惯写法，例如 `CMakeLists.txt`、`Dockerfile`、`Makefile`、`README.md`、`LICENSE` 与
`Cargo.toml`；小写名称也保留。

例如：`main.rs`（螃蟹）、`main.py`（蛇）、`index.html`、`styles.css`、`app.ts`、`main.go`、
`Dockerfile` 与 `compose.yaml`（鲸鱼）、`Cargo.toml`（包裹）、`Makefile`（扳手）、
`package.json`、`README.md`、`.gitignore`、`LICENSE`、`archive.zip`、`photo.png`。

## 要求

Winc 0.4.0 或更高版本。Winc 在 0.3.1030 之后才加入 `contributes.fileIcons`；本清单也超过了最初
实现 64 个条目的上限，0.4.0 是当前校验所用的版本。

## 安装

- **Git 地址：** 在 Winc 中打开「设置 → 插件 → 添加插件 → 从 Git 地址安装」，填入本仓库地址，
  安装 **Catppuccin Latte 图标** 插件。
- **ZIP：** 运行 `winc plugin pack plugins/catppuccin-latte-icons`，再选择
  「添加插件 → 选择 ZIP 压缩包」。
- **开发：** 把本目录的绝对路径加入 Winc `config.json` 的 `plugins.dev`，或使用
  「添加插件 → 加载开发插件」，并按提示批准一次。

插件不需要启动任何程序、不联网、不申请权限，只提供图标。

## 与其他图标插件共存

多个插件为同一个扩展名或文件名提供图标时，Winc 只保留一个，因此 `lazhenyi.file-icons` 等图标包
可能占用相同的名称。若希望全部图标都来自 Catppuccin Latte，请停用其他图标插件。

## 重新生成

`scripts/generate_icons.py` 会下载固定版本的 Catppuccin Icons for VS Code，复制 Latte SVG 并重写
`contributes.fileIcons`：

```shell
python scripts/generate_icons.py          # 下载、生成并写入
python scripts/generate_icons.py --check  # 只校验已提交的文件
```

脚本只使用 Python 标准库。它会跳过上游两个含斜杠的扩展名（`workflows/yml`、`workflows/yaml`，
Winc 不接受），并丢弃文件夹图标和语言标识映射，因为声明式清单无法表达它们。

## 致谢与许可

图标与文件关联来自 Catppuccin Icons for VS Code v1.26.0，版权归 Catppuccin 与 thang-nm，采用
MIT 许可证，见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)。插件清单与生成脚本同样采用 MIT。

Catppuccin 与 Winc 及本插件没有隶属关系。
