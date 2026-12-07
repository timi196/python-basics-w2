from student import Student

if __name__ == "__main__":
    students = [
        Student("张三", [85, 90, 78]),
        Student("李四", [92, 88, 95]),
        Student("王五", [60, 70, 65]),
    ]

    for s in students:
        s.report()

    print(f"共 {len(students)} 名学生")