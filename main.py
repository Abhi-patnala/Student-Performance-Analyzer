
students = {}

# Calculate Total

def CalTotal(student):
    x = (student["PytMarks"] +
         student["MatMarks"] +
         student["EngMarks"] +
         student["DSMarks"])

    return x

# Calculate Average

def Average(student):
    y = (student["PytMarks"] +
         student["MatMarks"] +
         student["EngMarks"] +
         student["DSMarks"])

    return y / 4

# Calculate Percentage

def Percentage(student):
    z = (student["PytMarks"] +
         student["MatMarks"] +
         student["EngMarks"] +
         student["DSMarks"])

    return (z / 400) * 100

# Calculate Grade
 
def Grade(percentage):

    if percentage >= 95:
        return "A+"

    elif percentage >= 85:
        return "A"

    elif percentage >= 75:
        return "B"

    elif percentage >= 65:
        return "C"

    elif percentage >= 55:
        return "D"

    elif percentage >= 45:
        return "E"

    else:
        return "F"

# Check Pass / Fail

def CheckPassFail(student):

    if (student["PytMarks"] >= 35 and
        student["MatMarks"] >= 35 and
        student["EngMarks"] >= 35 and
        student["DSMarks"] >= 35):

        return "Pass"

    else:
        return "Fail"

# Add Student

def AddStudent():

    while (1):

        student = {}

        # RollNo validation

        while True:

            roll_no = int(input("Enter Student_ID: "))

            if roll_no not in students:
                student["RollNo"] = roll_no
                break

            else:
                print("Student ID already exists. Enter another RollNo.")

        # Student Name

        student["Name"] = input("Enter Student_Name: ")

        # Python Marks

        while True:

            student["PytMarks"] = int(input("Enter Python_Marks: "))

            if 0 <= student["PytMarks"] <= 100:
                break

            else:
                print("Enter Marks between 0 and 100 only.")

        # Maths Marks

        while True:

            student["MatMarks"] = int(input("Enter Maths_Marks: "))

            if 0 <= student["MatMarks"] <= 100:
                break

            else:
                print("Enter Marks between 0 and 100 only.")

        # English Marks

        while True:

            student["EngMarks"] = int(input("Enter English_Marks: "))

            if 0 <= student["EngMarks"] <= 100:
                break

            else:
                print("Enter Marks between 0 and 100 only.")

        # DS Marks

        while True:

            student["DSMarks"] = int(input("Enter DS_Marks: "))

            if 0 <= student["DSMarks"] <= 100:
                break

            else:
                print("Enter Marks between 0 and 100 only.")

        # Store student

        students[student["RollNo"]] = student

        print("Student Details Added Successfully")

        # Ask whether to continue

        stop = input("Do you want to stop entering the data (Yes/No): ")

        if stop.lower() == "yes":
            break

# MAIN PROGRAM

AddStudent()

# Select student

roll_no = int(input("Enter RollNo to calculate performance: "))


if roll_no in students:

    # Get ONE student's dictionary
    student = students[roll_no]

    # Calculate Total

    total = CalTotal(student)
    print("Total Marks =", total)

    # Calculate Average

    average = Average(student)
    print("Average Marks =", average)

    # Calculate Percentage

    percentage = Percentage(student)
    print(f"Percentage = {percentage:.2f}")

    # Calculate Grade

    grade = Grade(percentage)
    print("Grade =", grade)

    # Check Pass / Fail

    pass_fail = CheckPassFail(student)
    print("Status =", pass_fail)


else:

    print("Student ID not found")

