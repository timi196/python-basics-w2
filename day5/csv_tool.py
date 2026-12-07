import pandas as pd

FILE = "scores.csv"


def load_data():
    try:
        return pd.read_csv(FILE)
    except FileNotFoundError:
        print(f"找不到 {FILE}，请先创建")
        return None


def save_data(df):
    df.to_csv(FILE, index=False, encoding="utf-8-sig")
    print("已保存到", FILE)


def show_all(df):
    print(df.to_string(index=False))


def show_summary(df):
    # TODO 1：人数、平均、最高、最低、及格率
    count = len(df)
    average = df['score'].mean()
    max_score = df['score'].max()
    min_score = df['score'].min()
    pass_rate = (df['score'] >= 60).mean()
    print(f"人数: {count}, 平均分: {average:.1f}, 最高分: {max_score}, 最低分: {min_score}, 及格率: {pass_rate:.2%}")


def filter_scores(df):
    # TODO 2：输入最低分、最高分，打印分数段内的学生
    low = float(input("请输入最低分: "))
    high = float(input("请输入最高分: "))
    result = df[(df['score'] >= low) & (df['score'] <= high)]
    if result.empty:
        print("没有符合条件的学生")
    else:
        print(result.to_string(index=False))


def add_student(df):
    # TODO 3：输入姓名和分数，追加一行并保存，返回新的 df
    name = input("请输入学生姓名: ")
    score = float(input("请输入分数: "))
    new_row = pd.DataFrame({'name': [name], 'score': [score]})
    df = pd.concat([df, new_row], ignore_index=True)
    save_data(df)
    return df


def sort_scores(df):
    # TODO 4：按分数从高到低打印
    print(df.sort_values("score", ascending=False).to_string(index=False))


def main():
    df = load_data()
    if df is None:
        return

    while True:
        print("\n1 查看  2 统计  3 筛选  4 添加  5 排序  0 退出")
        choice = input("请选择：").strip()

        if choice == "1":
            show_all(df)
        elif choice == "2":
            show_summary(df)
        elif choice == "3":
            filter_scores(df)
        elif choice == "4":
            df = add_student(df)
        elif choice == "5":
            sort_scores(df)
        elif choice == "0":
            print("再见")
            break
        else:
            print("无效选项")


if __name__ == "__main__":
    main()