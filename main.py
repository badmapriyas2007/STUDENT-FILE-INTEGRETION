import csv

FILE_NAME = "students.csv"

# Create file with header if not exists
def initialize_file():
    try:
        with open(FILE_NAME, "x", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Name", "Department", "Marks"])
    except FileExistsError:
        pass     


# Add student
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    marks = input("Enter Marks: ")

    with open(FILE_NAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([sid, name, dept, marks])

    print("✅ Student added successfully!")


# View all students
def view_students():
    try:
        with open(FILE_NAME, "r") as f:
            reader = csv.reader(f)
            print("\n--- Student Records ---")
            for row in reader:
                print(row)
    except FileNotFoundError:
        print("❌ No records found!")


# Search student
def search_student():
    sid = input("Enter Student ID to search: ")
    found = False

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] == sid:
                print("✅ Found:", row)
                found = True
                break

    if not found:
        print("❌ Student not found")


# Delete student
def delete_student():
    sid = input("Enter Student ID to delete: ")
    rows = []

    with open(FILE_NAME, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            if row[0] != sid:
                rows.append(row)

    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print("✅ Record deleted (if existed)")


# Menu
def menu():
    initialize_file()

    while True:
        print("\n===== STUDENT MENU =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("🙏 Exiting program...")
            break
        else:
            print("❌ Invalid choice")


# Run
menu()