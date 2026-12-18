
# STUDENT GRADE ANALYZER
print("=" * 55)
print("             STUDENT GRADE ANALYZER")
print("=" * 55)

subjects = [
    "Mathematics",
    "Physics",
    "Chemistry",
    "Computer Science",
    "English"
]

# Function to calculate grade
def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    elif average >= 50:
        return "E"
    else:
        return "F"


# Function to collect student details and marks
def get_student_details(student_number):

    print(f"\nEnter details for Student {student_number}")

    name = input("Enter student name: ")
    roll_number = input("Enter roll number: ")

    marks = {}

    print("\nEnter marks for each subject (0-100):")

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks in {subject}: "))

                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                else:
                    print("Please enter marks between 0 and 100.")

            except ValueError:
                print("Invalid input! Please enter a number.")

    return {
        "name": name,
        "roll_number": roll_number,
        "marks": marks
    }


# Function to analyse and display student result
def analyse_student(student):

    marks = student["marks"]

    total = sum(marks.values())
    average = total / len(subjects)

    highest_subject = max(marks, key=marks.get)
    lowest_subject = min(marks, key=marks.get)

    grade = calculate_grade(average)

    if all(mark >= 40 for mark in marks.values()):
        result = "PASS"
    else:
        result = "FAIL"

    print("\n" + "=" * 55)
    print("                STUDENT REPORT")
    print("=" * 55)

    print("Student Name:", student["name"])
    print("Roll Number:", student["roll_number"])

    print("\nSubject-wise Marks:")

    for subject, mark in marks.items():
        print(f"{subject}: {mark:g}")

    print("\nTotal Marks:", f"{total:g}", "/ 500")
    print("Average:", f"{average:.2f}")
    print("Highest Marks:", highest_subject, "-", f"{marks[highest_subject]:g}")
    print("Lowest Marks:", lowest_subject, "-", f"{marks[lowest_subject]:g}")
    print("Grade:", grade)
    print("Final Result:", result)

    print("=" * 55)


# MAIN PROGRAM

while True:
    try:
        number_of_students = int(
            input("\nEnter the number of students: ")
        )

        if number_of_students > 0:
            break
        else:
            print("Enter at least one student.")

    except ValueError:
        print("Please enter a valid whole number.")


students = []

# Collect details for all students
for i in range(1, number_of_students + 1):
    student = get_student_details(i)
    students.append(student)


# Analyse each student
print("\n\n           STUDENT RESULT ANALYSIS")

for student in students:
    analyse_student(student)


print("\nAnalysis completed successfully!")
