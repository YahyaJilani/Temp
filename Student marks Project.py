names = []
marks = []

while True:
    print("\n1. Add Student")
    print("2. View All Students")
    print("3. Exit")
    choice = input("Enter your choice (1-3): ")

    if choice == '1':
        name = input("Enter student name: ")
        mark = input("Enter marks: ")
        names.append(name)
        marks.append(mark)
        print("Student added!")
    elif choice == '2':
        if not names:
            print("No students found.")
        else:
            print("\nList of Students:")
            for i in range(len(names)):
                print(f"{i+1}. {names[i]} - Marks: {marks[i]}")
    elif choice == '3':
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")