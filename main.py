total_marks = 100
obtained_marks =int(input("Enter the obtained marks: "))
percentage = float(obtained_marks/total_marks * 100)
if 81 <= percentage <= 100:
    print("The percentage is: ", percentage)
    print("A Grade")
elif 61 <= percentage <= 80:
    print("The percentage is: ", percentage)
    print("B Grade")
elif 51 <= percentage <= 60:
    print("The percentage is: ", percentage)
    print("C Grade")
elif 40<= percentage >= 50:
    print("The percentage is: ", percentage)
    print("D Grade")
else:
    print("The percentage is: ", percentage)
    print("You are fail !!")