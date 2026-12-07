# Python 基础练习 W2

12 周 AI Agent 转型计划的第 2 周练习：函数、文件读写、异常处理、类与对象、模块拆分，最后做一个 CSV 成绩批处理工具。

## 目录

| 目录 | 内容 |
|---|---|
| `day1/` | 函数：参数、返回值、作用域 |
| `day2/` | 文件读写、`try/except` |
| `day3/` | 类与对象、`student.py` / `main.py` 模块拆分 |
| `day4/` | 虚拟环境、`requests`、`pandas` |
| `day5/` | CSV 成绩批处理工具（查看/统计/筛选/添加/排序） |

## 环境

- Python 3.11+
- 依赖见 `day4/requirements.txt`、`day5/requirements.txt`

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r day5\requirements.txt
```

## 运行

```powershell
# 类与对象
python day3\main.py

# CSV 工具（在 day5 目录下运行）
cd day5
python csv_tool.py
```

`day5/scores.csv` 格式：

```csv
name,score
张三,85
```

## 说明

这是学习练习，不是生产项目；数据为虚构示例。
