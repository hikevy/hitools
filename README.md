# hitools - 文件夹树结构打印工具

一个简单易用的文件夹树结构打印工具，支持设置深度、输出到文件等功能。

## 安装

### 从 GitHub 安

```bash
# 安装最新版本
pip install git+https://github.com/hikevy/hitools.git

# 或者指定分支/标签
pip install git+https://github.com/hikevy/hitools.git@main
pip install git+https://github.com/hikevy/hitools.git@v0.1.0
```

## 使用方法

安装完成后，可以直接使用 `make_tree` 命令：

### 基本用法（打印当前目录，深度为1）

```bash
make_tree
```

### 指定目录和深度

```bash
make_tree /path/to/directory -d 2
```

### 打印所有层级

```bash
make_tree -d all
```

### 输出到文件

```bash
make_tree -d 3 -o tree_output.txt
```

### 查看帮助

```bash
make_tree --help
```

## 示例

```bash
# 打印当前目录，深度为2
make_tree . -d 2

# 打印指定目录，深度为3
make_tree /Cspace/BioFusion -d 3

# 打印所有层级并保存到文件
make_tree /path/to/directory -d all -o tree.txt
```

## 参数说明

- `directory`: 要打印的目录路径（默认为当前目录）
- `-d, --depth`: 打印深度，可以是数字（如1,2,3）或'all'表示全部（默认为1）
- `-o, --output`: 输出到指定文件

## 更新工具

hitools 提供了内置的更新工具，可以方便地检查和更新到最新版本。

### 检查更新

```bash
hitools-update -c
# 或
hitools-update --check
```

### 自动更新

```bash
hitools-update -u
# 或
hitools-update --update
```

### 手动更新

```bash
pip install --upgrade git+https://github.com/hikevy/hitools.git
```