# 数据分析小应用 - 项目指南

## 项目信息
- **课程**: 第1课 - Python在AI开发中的核心应用
- **难度**: ⭐ 入门
- **预计时间**: 2-3小时
- **技术栈**: Python (NumPy, Pandas, Matplotlib)

## 项目目标

通过构建一个数据分析小应用，掌握：
1. 使用Pandas读取和处理CSV数据
2. 使用NumPy进行数值计算
3. 使用Matplotlib进行数据可视化
4. 理解Python在AI开发中的数据处理能力

## 项目需求

### 功能需求
1. 读取CSV格式的学生成绩数据
2. 计算各科平均分、最高分、最低分
3. 计算每个学生的总分和平均分
4. 可视化展示：
   - 各科成绩分布（柱状图）
   - 总分排名（折线图）
   - 成绩分布直方图

### 数据格式

创建 `data/scores.csv` 文件：

```csv
姓名,数学,英语,物理,化学
张三,85,90,78,88
李四,92,85,90,87
王五,78,88,85,90
赵六,90,92,88,85
...
```

## 开发步骤

### 步骤1：环境准备

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 安装依赖
pip install numpy pandas matplotlib
```

### 步骤2：数据准备

创建 `data/scores.csv` 文件，包含至少10个学生的成绩数据。

### 步骤3：数据读取与分析

创建 `analyze_scores.py`：

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 读取数据
df = pd.read_csv('data/scores.csv')

# 基本统计分析
print("=== 数据概览 ===")
print(df.head())
print("\n=== 各科统计 ===")
print(df.describe())

# 计算各科平均分
subject_means = df[['数学', '英语', '物理', '化学']].mean()
print("\n=== 各科平均分 ===")
print(subject_means)

# 计算每个学生的总分和平均分
df['总分'] = df[['数学', '英语', '物理', '化学']].sum(axis=1)
df['平均分'] = df[['数学', '英语', '物理', '化学']].mean(axis=1)

# 按总分排序
df_sorted = df.sort_values('总分', ascending=False)
print("\n=== 总分排名 ===")
print(df_sorted[['姓名', '总分', '平均分']])
```

### 步骤4：数据可视化

创建 `visualize_scores.py`：

```python
import pandas as pd
import matplotlib.pyplot as plt

# 设置中文字体（解决中文显示问题）
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows
# plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']  # Mac
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv('data/scores.csv')

# 1. 各科平均分柱状图
subjects = ['数学', '英语', '物理', '化学']
means = df[subjects].mean()

plt.figure(figsize=(10, 6))
plt.bar(subjects, means, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A'])
plt.title('各科平均分', fontsize=16, fontweight='bold')
plt.ylabel('分数', fontsize=12)
plt.ylim(0, 100)
for i, v in enumerate(means):
    plt.text(i, v + 1, f'{v:.1f}', ha='center', fontsize=11)
plt.tight_layout()
plt.savefig('output/subject_means.png', dpi=300)
plt.show()

# 2. 总分排名折线图
df['总分'] = df[subjects].sum(axis=1)
df_sorted = df.sort_values('总分', ascending=False)

plt.figure(figsize=(12, 6))
plt.plot(range(len(df_sorted)), df_sorted['总分'], 
         marker='o', linewidth=2, markersize=8, color='#4ECDC4')
plt.title('学生总分排名', fontsize=16, fontweight='bold')
plt.xlabel('排名', fontsize=12)
plt.ylabel('总分', fontsize=12)
plt.xticks(range(len(df_sorted)), df_sorted['姓名'], rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('output/total_scores_ranking.png', dpi=300)
plt.show()

# 3. 成绩分布直方图
plt.figure(figsize=(12, 8))
for i, subject in enumerate(subjects, 1):
    plt.subplot(2, 2, i)
    plt.hist(df[subject], bins=10, color=plt.cm.Set3(i), edgecolor='black', alpha=0.7)
    plt.title(f'{subject}成绩分布', fontsize=12, fontweight='bold')
    plt.xlabel('分数', fontsize=10)
    plt.ylabel('人数', fontsize=10)
    plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('output/score_distribution.png', dpi=300)
plt.show()
```

### 步骤5：整合代码

创建主程序 `main.py`：

```python
"""
数据分析小应用 - 主程序
功能：分析学生成绩数据并生成可视化报告
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

def load_data(filepath):
    """加载CSV数据"""
    try:
        df = pd.read_csv(filepath)
        print(f"✅ 成功加载数据：{len(df)} 条记录")
        return df
    except FileNotFoundError:
        print(f"❌ 错误：找不到文件 {filepath}")
        return None

def analyze_data(df):
    """数据分析"""
    subjects = ['数学', '英语', '物理', '化学']
    
    print("\n" + "="*50)
    print("📊 数据分析报告")
    print("="*50)
    
    # 基本统计
    print("\n【各科统计信息】")
    print(df[subjects].describe())
    
    # 各科平均分
    print("\n【各科平均分】")
    means = df[subjects].mean()
    for subject, mean in means.items():
        print(f"  {subject}: {mean:.2f} 分")
    
    # 计算总分和平均分
    df['总分'] = df[subjects].sum(axis=1)
    df['平均分'] = df[subjects].mean(axis=1)
    
    # 排名
    df_sorted = df.sort_values('总分', ascending=False)
    print("\n【总分排名 Top 5】")
    for idx, row in df_sorted.head().iterrows():
        print(f"  {row['姓名']}: 总分 {row['总分']:.1f}, 平均分 {row['平均分']:.1f}")
    
    return df, subjects

def visualize_data(df, subjects, output_dir='output'):
    """数据可视化"""
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)
    
    # 1. 各科平均分柱状图
    plt.figure(figsize=(10, 6))
    means = df[subjects].mean()
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
    bars = plt.bar(subjects, means, color=colors)
    plt.title('各科平均分', fontsize=16, fontweight='bold')
    plt.ylabel('分数', fontsize=12)
    plt.ylim(0, 100)
    for i, (bar, mean) in enumerate(zip(bars, means)):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f'{mean:.1f}', ha='center', fontsize=11, fontweight='bold')
    plt.tight_layout()
    plt.savefig(f'{output_dir}/subject_means.png', dpi=300)
    print(f"\n✅ 已保存图表：{output_dir}/subject_means.png")
    plt.close()
    
    # 2. 总分排名折线图
    df_sorted = df.sort_values('总分', ascending=False)
    plt.figure(figsize=(12, 6))
    plt.plot(range(len(df_sorted)), df_sorted['总分'], 
             marker='o', linewidth=2, markersize=8, color='#4ECDC4')
    plt.title('学生总分排名', fontsize=16, fontweight='bold')
    plt.xlabel('排名', fontsize=12)
    plt.ylabel('总分', fontsize=12)
    plt.xticks(range(len(df_sorted)), df_sorted['姓名'], rotation=45, ha='right')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/total_scores_ranking.png', dpi=300)
    print(f"✅ 已保存图表：{output_dir}/total_scores_ranking.png")
    plt.close()
    
    # 3. 成绩分布直方图
    plt.figure(figsize=(12, 8))
    for i, subject in enumerate(subjects, 1):
        plt.subplot(2, 2, i)
        plt.hist(df[subject], bins=10, color=plt.cm.Set3(i), edgecolor='black', alpha=0.7)
        plt.title(f'{subject}成绩分布', fontsize=12, fontweight='bold')
        plt.xlabel('分数', fontsize=10)
        plt.ylabel('人数', fontsize=10)
        plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(f'{output_dir}/score_distribution.png', dpi=300)
    print(f"✅ 已保存图表：{output_dir}/score_distribution.png")
    plt.close()

def main():
    """主函数"""
    print("🚀 数据分析小应用启动")
    print("="*50)
    
    # 加载数据
    df = load_data('data/scores.csv')
    if df is None:
        return
    
    # 数据分析
    df, subjects = analyze_data(df)
    
    # 数据可视化
    print("\n📈 生成可视化图表...")
    visualize_data(df, subjects)
    
    print("\n" + "="*50)
    print("✅ 分析完成！")
    print("="*50)

if __name__ == '__main__':
    main()
```

## 项目结构

```
data-analysis-dashboard/
├── project-guide.md          # 本文件
├── main.py                    # 主程序
├── data/
│   └── scores.csv             # 数据文件
├── output/                    # 输出目录（自动创建）
│   ├── subject_means.png
│   ├── total_scores_ranking.png
│   └── score_distribution.png
└── code-examples/             # 代码示例
    ├── analyze_scores.py
    └── visualize_scores.py
```

## 实践任务

### 基础任务（必做）
1. ✅ 创建数据文件 `data/scores.csv`，包含至少10个学生的成绩
2. ✅ 实现数据读取和基本统计分析
3. ✅ 实现三个可视化图表
4. ✅ 运行程序并查看输出结果

### 进阶任务（选做）
1. 添加更多统计指标（标准差、中位数等）
2. 实现交互式可视化（使用Plotly）
3. 将结果导出为PDF报告
4. 添加数据验证（检查分数是否在0-100范围内）

## 理解检查

完成项目后，请回答：
1. Pandas的DataFrame和NumPy数组的区别是什么？
2. 为什么在AI开发中，数据预处理如此重要？
3. 如何将处理后的数据转换为JSON格式供前端使用？

## 常见问题

### Q: 中文显示乱码怎么办？
A: 确保设置了中文字体，Windows使用SimHei，Mac使用Arial Unicode MS。

### Q: 如何生成更多数据？
A: 可以使用NumPy生成随机数据：
```python
import numpy as np
names = ['学生' + str(i) for i in range(1, 21)]
scores = np.random.randint(60, 100, size=(20, 4))
df = pd.DataFrame(scores, columns=['数学', '英语', '物理', '化学'])
df.insert(0, '姓名', names)
df.to_csv('data/scores.csv', index=False, encoding='utf-8-sig')
```

## 下一步

完成本项目后：
1. 更新 `progress/ai-developer-tracker.md` 中的进度
2. 准备学习第2课：机器学习模型调用与API开发

---

*祝你学习愉快！如有问题，随时提问。*

