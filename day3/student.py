class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score
    def average(self):
        if not self.score:
            return 0
        return sum(self.score) / len(self.score)
    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "优秀"
        elif avg >= 80:
            return "良好"
        elif avg >= 60:
            return "及格"
        else:
            return "不及格"
    def report(self):
        print(f"{self.name} 平均 {self.average():.1f}，等级 {self.grade()}")