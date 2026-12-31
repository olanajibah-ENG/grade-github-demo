from grade_demo.grade import grade


def is_passing(score):
    return grade(score) != "F"
