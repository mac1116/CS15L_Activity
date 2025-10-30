class Subject:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade


class Student:
    def __init__(self, name):
        self.name = name
        self.subjects = []

    def add_subject(self, subject_name, grade):
        self.subjects.append(Subject(subject_name, grade))

    def get_average(self):
        if not self.subjects:
            return 0
        total = sum(sub.grade for sub in self.subjects)
        return total / len(self.subjects)


students = []   # list to store all students

while True:
    print("\n--- MENU ---")
    print("1. Add Student + Subject + Grade")
    print("2. Show Students")
    print("3. Exit")

    choice = input("Choose: ")

    # Add student + subject + grade
    if choice == "1":
        name = input("Enter student name: ")
        student = Student(name)

        while True:
            subject = input("Enter subject name: ")
            grade = float(input("Enter grade: "))
            student.add_subject(subject, grade)

            more = input("Add another subject? (y/n): ")
            if more.lower() != "y":
                break

        students.append(student)
        print("✅ Student saved!")

    # Show students
    elif choice == "2":
        if not students:
            print("No students yet.")
        else:
            print("\n--- STUDENTS ---")
            for s in students:
                print(f"\nName: {s.name}")
                for sub in s.subjects:
                    print(f"  {sub.name} - {sub.grade}")
                print(f"Average: {s.get_average():.2f}")

    # Exit
    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
