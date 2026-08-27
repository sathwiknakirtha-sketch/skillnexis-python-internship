def calculate_average(marks):
    return sum(marks)/len(marks)
def find_grade(average):
    if average >= 90:
        return "A+"
    elif average >=80:
        return "A"
    elif average >=70:
        return "B"
    elif average >=60:
        return "C"
    elif average >=50:
        return "D"
    else:
        return "F"
    print("student grade calculator")
    marks = []
    for i in range(5):
        marks=float(input("enter marks for subject"+str(i+1)+":"))
        marks.append(mark)
        average = calculate_average(marks)
        grade = find_grade(average)
        print("marks:",marks)
        print("average:",average)
        print("grade:",grade)
