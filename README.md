# 计算器应用

一个简约大气的桌面计算器应用程序。

## 功能特点

- 现代化深色主题界面
- 基本四则���算（加减乘除）
- 百分比计算
- 正负号切换
- 退格删除
- 清空功能

## 运行方式

### 方法一：直接运行 Python 脚本
```bash
python calculator.py
```

### 方法二：打包成 EXE 文件

1. 安装 PyInstaller：
```bash
pip install pyinstaller
```

2. 运行打包脚本：
```bash
python build_exe.py
```

3. 生成的 EXE 文件位于 `dist` 目录下

## 系统要求

- Python 3.6+
- Tkinter（Python 自带）
- PyInstaller（仅打包时需要）

## 界面说明

- **深色主题**：护眼的深色背景
- **大字体显示**：清晰易读的 48 号字体
- **按钮分类**：
  - 灰色按钮：功能键（清空、退格、百分比、正负号）
  - 橙色按钮：运算符和等号
  - 深灰色按钮：数字和小数点
