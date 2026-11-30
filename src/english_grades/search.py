from . import grades

def search(grade: str, word: str):
    if grade == "1q" or grade == "1級":
        data = grades.grade_1q
    elif grade == "pre2q" or grade == "準2級":
        data = grades.grade_pre1q
    elif grade == "2q" or grade == "2級":
        data = grades.grade_2q
    elif grade == "pre2q" or grade == "準2級":
        data = grades.grade_pre2q
    else:
        return "見つかりませんでした"

    if word in data.items():
        return word, data[word]
    else:
        return "お探しの単語が見つかりませんでした。"
