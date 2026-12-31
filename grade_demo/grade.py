def grade(score):
    if score < 0 or score > 100:
        raise ValueError("score out of range")
    if score <= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 61:
        return "C"
    return "F"
