print("===== Student Grade Management System =====")

students = []

while True:
    print("\n1. Add Student")
    print("2. Display Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter student age: "))

        subjects = ("English", "Math", "Programming")
        marks = []

        for subject in subjects:
            mark = float(input(f"Enter marks for {subject}: "))
            marks.append(mark)

        total = sum(marks)
        average = total / len(marks)

        if average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "F"

        student = {
            "name": name,
            "age": age,
            "subjects": subjects,
            "marks": marks,
            "total": total,
            "average": average,
            "grade": grade
        }

        students.append(student)

        print("\nStudent added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No students available.")
        else:
            print("\n===== Student Records =====")

            for student in students:
                print("\nName:", student["name"])
                print("Age:", student["age"])

                for i in range(len(student["subjects"])):
                    print(student["subjects"][i], ":", student["marks"][i])

                print("Total:", student["total"])
                print("Average:", student["average"])
                print("Grade:", student["grade"])

    elif choice == "3":
        print("Program ended.")
        break

    else:
        print("Invalid choice. Please try again.")


