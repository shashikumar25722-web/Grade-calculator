# Grade Calculator

print("===== Student Grade Calculator =====")

num_subjects = int(input("Enter number of subjects: "))

total = 0

for i in range(num_subjects):
    while True:
        try:
            marks = float(input(f"Enter marks for Subject {i + 1} (0-100): "))

            if 0 <= marks <= 100:
                total += marks
                break
            else:
                print("Invalid marks! Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")

percentage = total / num_subjects

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

print("\n===== Student Result =====")
print("Total Marks:", total)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)