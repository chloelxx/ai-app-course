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

def test_basic_functionality():
    """测试基本功能"""
    print("\n测试基本功能：")
    
    try:
        # 测试NumPy
        import numpy as np
        arr = np.array([1, 2, 3, 4, 5])
        result = np.sum(arr)
        print(f"   ✅ NumPy数组操作: {arr} -> sum = {result}")
    except Exception as e:
        print(f"   ❌ NumPy测试失败: {e}")
        return False
    
    try:
        # 测试Pandas
        import pandas as pd
        data = {'name': ['Alice', 'Bob'], 'age': [25, 30]}
        df = pd.DataFrame(data)
        print(f"   ✅ Pandas DataFrame创建成功")
        print(f"      {df}")
    except Exception as e:
        print(f"   ❌ Pandas测试失败: {e}")
        return False
    
    try:
        # 测试Matplotlib
        import matplotlib
        print(f"   ✅ Matplotlib可用（版本: {matplotlib.__version__}）")
    except Exception as e:
        print(f"   ❌ Matplotlib测试失败: {e}")
        return False
    
    try:
        # 测试scikit-learn
        import sklearn
        print(f"   ✅ scikit-learn可用（版本: {sklearn.__version__}）")
    except Exception as e:
        print(f"   ❌ scikit-learn测试失败: {e}")
        return False
    
    return True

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
    
    # 测试基本功能
    if all_ok:
        func_ok = test_basic_functionality()
        all_ok = all_ok and func_ok
    
    print()
    print("=" * 50)
    if all_ok:
        print("✅ 所有检查通过！环境配置成功！")
        print()
        print("下一步：")
        print("1. 开始学习第一课：Python在AI开发中的核心应用")
        print("2. 完成数据分析小项目")
        print("3. 阅读 LESSON_01.md 了解详细内容")
    else:
        print("❌ 部分检查未通过，请安装缺失的库：")
        print()
        print("安装命令：")
        print("  pip install numpy pandas matplotlib scikit-learn")
        print()
        print("如果pip安装很慢，可以使用国内镜像：")
        print("  pip install -i https://pypi.tuna.tsinghua.edu.cn/simple numpy pandas matplotlib scikit-learn")
    print("=" * 50)

if __name__ == "__main__":
    main()

