# CSV 成绩批处理工具

读取 `scores.csv`，在命令行查看、统计、筛选、添加、排序学生成绩。

## 运行

```powershell
python csv_tool.py
```

需要先激活虚拟环境（见 `labs/w2/day4` 的 `.venv` 用法），或直接运行：

```powershell
D:\agent learn\labs\w2\day4\.venv\Scripts\python.exe csv_tool.py
```

## 功能

1. 查看全部学生
2. 统计：人数、平均分、最高分、最低分、及格率
3. 按分数段筛选（输入最低分、最高分）
4. 添加学生并写回 CSV
5. 按分数从高到低排序
0. 退出

## 数据格式

`scores.csv`，第一行是表头：

```csv
name,score
张三,85
李四,92
```

## 依赖

- Python 3.11+
- pandas

安装：

```powershell
python -m pip install -r requirements.txt
```

## 示例

```
1 查看  2 统计  3 筛选  4 添加  5 排序  0 退出
请选择：2
人数: 6, 平均分: 77.8, 最高分: 92, 最低分: 58, 及格率: 83.33%
```

## 目录

```
day5/
├── csv_tool.py
├── scores.csv
├── requirements.txt
└── README.md
```
