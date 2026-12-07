# 1. 写入三个学生
with open("scores.txt", "w", encoding="utf-8") as f:
    f.write("张三,90,85,88\n")
    f.write("李四,78,82,80\n")
    f.write("王五,95,92,96\n")

# 2. 读回并解析成 students 列表
with open("scores.txt", "r", encoding="utf-8") as f:
    students = []
    for line in f:
        line = line.strip()
        if not line:
            continue
        parts = line.split(",")
        name = parts[0]
        scores = [int(x) for x in parts[1:]]
        students.append({"name": name, "scores": scores})

for student in students:
    avg = sum(student["scores"]) / len(student["scores"])
    print(f"{student['name']}的平均分是{avg:.1f}")

# 3. 读不存在的文件 + 数字输入异常
try:
    with open("nofile.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("文件不存在")

print("请输入一个数字：")
try:
    num = int(input())
    print(10 / num)
except ValueError:
    print("输入的不是一个有效的数字")
except ZeroDivisionError:
    print("输入的数字不能为零")

# 4. 追加新学生（先读一遍确认不存在）
with open("scores.txt", "r", encoding="utf-8") as f:
    content = f.read()

if "赵六" not in content:
    with open("scores.txt", "a", encoding="utf-8") as f:
        f.write("赵六,88,90,85\n")
else:
    print("赵六已经存在于文件中")

# 5. 重新读取，确认 4 个人
with open("scores.txt", "r", encoding="utf-8") as f:
    print(f.read())