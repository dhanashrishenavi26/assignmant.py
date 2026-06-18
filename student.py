print("-------- Student Grade Calculator --------")
sub1 = int(input("Enter marks for Subject 1: "))
sub2 = int(input("Enter marks for Subject 2: "))
sub3 = int(input("Enter marks for Subject 3: "))
sub4 = int(input("Enter marks for Subject 4: "))
sub5 = int(input("Enter marks for Subject 5: "))

total_marks = sub1 + sub2 + sub3 + sub4 + sub5
percentage = (total_marks / 500) * 100

print(f"\nTotal Marks: {total_marks}/500")
print(f"Percentage: {percentage:.2f}%")

if sub1 < 35 or sub2 < 35 or sub3 < 35 or sub4 < 35 or sub5 < 35:
    print("Result: Failed in Subject")
else:
    if percentage >= 75:
        print("Grade: Distinction")
    elif percentage >= 60:
        print("Grade: First Class")
    elif percentage >= 50:
        print("Grade: Second Class")
    elif percentage >= 35:
        print("Grade: Pass")
    else:
        print("Grade: Fail")