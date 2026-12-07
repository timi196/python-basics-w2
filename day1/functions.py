# 判断偶数，返回 True 或 False（提示：n % 2 == 0）
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
#传入分数列表，返回平均分；空列表返回 0
def average(scores):
    if len(scores) == 0:
        return 0
    else:
        return sum(scores) / len(scores)
#按分数返回「优秀 / 良好 / 及格 / 不及格」（90/80/60 三档）
def grade(score):
    if score >= 90:
        return "优秀"
    elif score >= 80:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"
#调用上面两个函数，打印一行
def report(name,scores):
    average_score = average(scores)
    grade_result = grade(average_score)
    print(f"{name} 的平均分是 {average_score:.2f}，成绩为 {grade_result}")
n = int(input("请输入一个整数: "))
if is_even(n):
    print(f"{n} 是偶数")
else:
    print(f"{n} 是奇数")

print(average([]))
print(average([90, 80, 70]))
print(grade(85))
report("张三", [90, 85, 78])