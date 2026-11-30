from . import grades

def list(grade: str):
    if grade == "1q" or grade == "1級":
        data = grades.grade_1q
    elif grade == "pre2q" or grade == "準2級":
        data = grades.grade_pre1q
    elif grade == "2q" or grade == "2級":
        data = grade.grade_2
    elif grade == "pre2q" or grade == "準2級":
        data = grade.grade_pre2
    else:
        return "お探しのものは見つかりませんでした"

    i = 1
    for word, meaning in data.items():
        print(f"{i}, {word}: {meaning}")
        i += 1
    print(f"全部で{i}個です。")
