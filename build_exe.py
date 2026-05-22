import PyInstaller.__main__
import os

# 获取当前目录
current_dir = os.path.dirname(os.path.abspath(__file__))
calculator_path = os.path.join(current_dir, 'calculator.py')

# PyInstaller 参数
PyInstaller.__main__.run([
    calculator_path,
    '--name=计算器',
    '--onefile',
    '--windowed',
    '--icon=NONE',
    '--clean',
])
