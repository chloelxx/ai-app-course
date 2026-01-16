# AI开发环境完整搭建指南

## 📋 目录
1. [环境检查](#环境检查)
2. [Python安装](#python安装)
3. [虚拟环境设置](#虚拟环境设置)
4. [核心库安装](#核心库安装)
5. [开发工具配置](#开发工具配置)
6. [验证安装](#验证安装)
7. [常见问题](#常见问题)

---

## 环境检查

在开始之前，先检查你的系统环境：

### 检查是否已安装Python

打开PowerShell或命令提示符，运行：

```bash
python --version
# 或
python3 --version
```

**如果显示版本号**（如 Python 3.9.7）：
- ✅ 已安装Python，可以跳过Python安装步骤
- ⚠️ 但建议检查版本是否为3.8-3.11（推荐3.9或3.10）

**如果显示"不是内部或外部命令"**：
- ❌ 需要安装Python

---

## Python安装

### 方法1：官方Python（推荐给前端开发者）

**为什么推荐**：
- 更轻量，类似Node.js的安装方式
- 更容易理解Python的包管理
- 与你的Node.js开发习惯一致

**安装步骤**：

1. **下载Python**
   - 访问：https://www.python.org/downloads/
   - 下载Python 3.10.x（推荐）或3.9.x
   - ⚠️ **重要**：勾选 "Add Python to PATH"（添加到环境变量）

2. **安装**
   - 运行下载的安装程序
   - 选择 "Install Now" 或 "Customize installation"
   - 确保勾选 "Add Python to PATH"
   - 点击 "Install"

3. **验证安装**
   ```bash
   python --version
   pip --version
   ```

### 方法2：Anaconda（推荐给数据科学初学者）

**为什么推荐**：
- 包含大量预装的数据科学库
- 自带conda包管理器
- 包含Jupyter Notebook

**安装步骤**：

1. **下载Anaconda**
   - 访问：https://www.anaconda.com/products/distribution
   - 下载Windows版本（约500MB）

2. **安装**
   - 运行安装程序
   - 建议安装到默认路径
   - 勾选 "Add Anaconda to PATH"（可选，但推荐）

3. **验证安装**
   ```bash
   conda --version
   python --version
   ```

---

## 虚拟环境设置

### 为什么需要虚拟环境？

**类比Node.js**：
- Node.js有 `node_modules` 文件夹隔离项目依赖
- Python有虚拟环境（virtual environment）隔离项目依赖
- 避免不同项目的库版本冲突

### 方法1：使用venv（Python官方，推荐）

**创建虚拟环境**：

```bash
# 在项目目录下创建虚拟环境
cd E:\AI_appliacation_development
python -m venv ai_dev_env
```

**激活虚拟环境**：

```bash
# Windows PowerShell
ai_dev_env\Scripts\Activate.ps1

# Windows CMD
ai_dev_env\Scripts\activate.bat

# 如果PowerShell报错"无法加载脚本"，运行：
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**激活成功的标志**：
- 命令行前面会显示 `(ai_dev_env)`

**退出虚拟环境**：
```bash
deactivate
```

### 方法2：使用conda（如果安装了Anaconda）

```bash
# 创建环境
conda create -n ai_dev python=3.10

# 激活环境
conda activate ai_dev

# 退出环境
conda deactivate
```

---

## 核心库安装

### AI开发必备库清单

根据你的学习计划，需要安装以下库：

#### 第一阶段（第1-3周）必需库

```bash
# 确保虚拟环境已激活
pip install numpy pandas matplotlib scikit-learn
```

**库的作用**：
- **NumPy**：数值计算基础（类似JavaScript的数组，但更强大）
- **Pandas**：数据分析（类似Excel，但用代码操作）
- **Matplotlib**：数据可视化（类似D3.js或Chart.js）
- **scikit-learn**：机器学习库（预训练模型、工具）

#### 第二阶段（第4-6周）需要添加

```bash
# 深度学习框架（二选一，推荐PyTorch）
pip install torch torchvision torchaudio

# 或TensorFlow
# pip install tensorflow

# NLP库
pip install transformers datasets

# 图像处理
pip install pillow opencv-python
```

#### 第三阶段（第7-9周）需要添加

```bash
# Web框架（用于API开发）
pip install fastapi uvicorn
# 或Flask
# pip install flask

# 其他工具
pip install requests python-dotenv
```

### 一次性安装所有第一阶段库

创建 `requirements.txt` 文件：

```txt
# AI开发核心库 - 第一阶段
numpy>=1.21.0
pandas>=1.3.0
matplotlib>=3.4.0
scikit-learn>=1.0.0

# 开发工具
jupyter>=1.0.0
ipython>=7.0.0
```

然后安装：

```bash
pip install -r requirements.txt
```

### 升级pip（重要）

在安装库之前，先升级pip：

```bash
python -m pip install --upgrade pip
```

---

## 开发工具配置

### 1. VS Code配置（推荐，因为你熟悉）

**安装扩展**：
1. 打开VS Code
2. 安装以下扩展：
   - **Python** (Microsoft)
   - **Pylance** (Microsoft)
   - **Jupyter** (Microsoft)
   - **Python Docstring Generator**

**配置Python解释器**：
1. 按 `Ctrl+Shift+P`
2. 输入 "Python: Select Interpreter"
3. 选择你的虚拟环境：`.\ai_dev_env\Scripts\python.exe`

**创建VS Code配置文件**：

在项目根目录创建 `.vscode/settings.json`：

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/ai_dev_env/Scripts/python.exe",
    "python.terminal.activateEnvironment": true,
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": false,
    "python.linting.flake8Enabled": true,
    "python.formatting.provider": "black",
    "[python]": {
        "editor.defaultFormatter": "ms-python.black-formatter",
        "editor.formatOnSave": true,
        "editor.codeActionsOnSave": {
            "source.organizeImports": true
        }
    }
}
```

### 2. Jupyter Notebook（交互式开发）

**安装**：
```bash
pip install jupyter notebook
```

**启动**：
```bash
jupyter notebook
```

**使用场景**：
- 数据分析探索
- 快速测试代码
- 数据可视化展示

### 3. IPython（增强的Python交互式环境）

**安装**：
```bash
pip install ipython
```

**使用**：
```bash
ipython
```

**优势**：
- 更好的代码补全
- 语法高亮
- 魔法命令（如 `%timeit` 测试性能）

---

## 验证安装

创建一个测试文件 `test_environment.py`：

```python
"""
AI开发环境验证脚本
运行此脚本检查所有库是否正确安装
"""

import sys

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    print(f"✅ Python版本: {version.major}.{version.minor}.{version.micro}")
    if version.major == 3 and 8 <= version.minor <= 11:
        print("   ✅ 版本符合要求（3.8-3.11）")
        return True
    else:
        print("   ⚠️  建议使用Python 3.8-3.11")
        return False

def check_library(lib_name, import_name=None):
    """检查库是否安装"""
    if import_name is None:
        import_name = lib_name
    
    try:
        lib = __import__(import_name)
        version = getattr(lib, '__version__', '未知版本')
        print(f"✅ {lib_name}: {version}")
        return True
    except ImportError:
        print(f"❌ {lib_name}: 未安装")
        return False

def main():
    """主函数"""
    print("=" * 50)
    print("AI开发环境检查")
    print("=" * 50)
    
    # 检查Python版本
    python_ok = check_python_version()
    print()
    
    # 检查核心库
    print("检查核心库：")
    libraries = [
        ("NumPy", "numpy"),
        ("Pandas", "pandas"),
        ("Matplotlib", "matplotlib"),
        ("scikit-learn", "sklearn"),
    ]
    
    all_ok = python_ok
    for lib_name, import_name in libraries:
        if not check_library(lib_name, import_name):
            all_ok = False
    
    print()
    print("=" * 50)
    if all_ok:
        print("✅ 所有检查通过！环境配置成功！")
        print()
        print("下一步：")
        print("1. 开始学习第一课：Python在AI开发中的核心应用")
        print("2. 完成数据分析小项目")
    else:
        print("❌ 部分检查未通过，请安装缺失的库：")
        print("   pip install numpy pandas matplotlib scikit-learn")
    print("=" * 50)

if __name__ == "__main__":
    main()
```

**运行测试**：

```bash
# 确保虚拟环境已激活
python test_environment.py
```

**预期输出**：
```
==================================================
AI开发环境检查
==================================================
✅ Python版本: 3.10.8
   ✅ 版本符合要求（3.8-3.11）

检查核心库：
✅ NumPy: 1.23.5
✅ Pandas: 1.5.3
✅ Matplotlib: 3.6.2
✅ scikit-learn: 1.2.0

==================================================
✅ 所有检查通过！环境配置成功！
==================================================
```

---

## 完整安装脚本（Windows）

创建一个 `setup_environment.bat` 文件（Windows批处理脚本）：

```batch
@echo off
echo ========================================
echo AI开发环境自动安装脚本
echo ========================================
echo.

echo [1/4] 检查Python安装...
python --version
if errorlevel 1 (
    echo 错误：未找到Python，请先安装Python
    pause
    exit /b 1
)
echo.

echo [2/4] 升级pip...
python -m pip install --upgrade pip
echo.

echo [3/4] 创建虚拟环境...
if not exist "ai_dev_env" (
    python -m venv ai_dev_env
    echo 虚拟环境创建成功
) else (
    echo 虚拟环境已存在
)
echo.

echo [4/4] 安装核心库...
call ai_dev_env\Scripts\activate.bat
pip install numpy pandas matplotlib scikit-learn jupyter ipython
echo.

echo ========================================
echo 安装完成！
echo ========================================
echo.
echo 下一步：
echo 1. 激活虚拟环境: ai_dev_env\Scripts\activate.bat
echo 2. 运行测试: python test_environment.py
echo.
pause
```

---

## 项目目录结构建议

```
AI_appliacation_development/
├── ai_dev_env/              # 虚拟环境（不要提交到Git）
├── .gitignore               # Git忽略文件
├── requirements.txt         # 依赖列表
├── test_environment.py      # 环境测试脚本
├── README.md
├── LEARNING_PLAN.md
├── LESSON_01.md
├── projects/
├── progress/
└── sessions/
```

**创建 `.gitignore` 文件**：

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
ai_dev_env/
venv/
env/
ENV/

# Jupyter
.ipynb_checkpoints
*.ipynb

# IDE
.vscode/
.idea/
*.swp
*.swo

# 数据文件（如果很大）
*.csv
*.xlsx
data/
output/

# 环境变量
.env
.env.local
```

---

## 常见问题

### Q1: PowerShell执行策略错误

**错误信息**：
```
无法加载文件，因为在此系统上禁止运行脚本
```

**解决方案**：
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Q2: pip安装很慢或超时

**解决方案1：使用国内镜像源**

```bash
# 使用清华镜像
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy pandas matplotlib scikit-learn

# 或永久配置
pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

**解决方案2：增加超时时间**

```bash
pip install --default-timeout=1000 numpy pandas matplotlib scikit-learn
```

### Q3: 安装某些库时提示需要C++编译器

**解决方案**：
- 安装 Visual Studio Build Tools
- 或使用预编译的wheel文件（pip会自动选择）

### Q4: 如何切换Python版本？

**如果使用venv**：
```bash
# 删除旧环境
rmdir /s ai_dev_env

# 用指定版本创建新环境
py -3.10 -m venv ai_dev_env
```

**如果使用conda**：
```bash
conda create -n ai_dev python=3.10
```

### Q5: 虚拟环境激活后，VS Code还是使用系统Python

**解决方案**：
1. 按 `Ctrl+Shift+P`
2. 选择 "Python: Select Interpreter"
3. 选择虚拟环境中的Python：`.\ai_dev_env\Scripts\python.exe`

---

## 快速检查清单

完成环境搭建后，确认以下项目：

- [ ] Python 3.8-3.11 已安装
- [ ] pip 已升级到最新版本
- [ ] 虚拟环境已创建并激活
- [ ] NumPy、Pandas、Matplotlib、scikit-learn 已安装
- [ ] VS Code Python扩展已安装
- [ ] VS Code已配置使用虚拟环境
- [ ] 运行 `test_environment.py` 所有检查通过
- [ ] Jupyter Notebook可以正常启动

---

## 下一步

环境搭建完成后：

1. ✅ **验证安装**：运行 `test_environment.py`
2. 📖 **开始学习**：阅读 `LESSON_01.md`
3. 💻 **完成项目**：按照 `projects/data-analysis-dashboard/project-guide.md` 完成第一个项目
4. 📝 **记录学习**：在 `sessions/` 目录下记录学习过程

---

**祝你学习顺利！如有问题，随时提问。** 🚀

