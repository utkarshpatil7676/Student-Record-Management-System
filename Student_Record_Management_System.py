import csv
import os

FILE_NAME = "students.csv"


# Create CSV file if it doesn't exist
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Age", "Subject", "Marks"])


# Add Student
def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    subject = input("Enter Subject: ")
    marks = input("Enter Marks: ")

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, age, subject, marks])

    print("Student Added Successfully!\n")


# View All Students
def view_students():
    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)

            print("\n===== STUDENT RECORDS =====")
            for row in reader:
                print("{:<10} {:<20} {:<10} {:<15} {:<10}".format(*row))
            print()

    except FileNotFoundError:
        print("No records found.\n")


# Search Student
def search_student():
    search_id = input("Enter Student ID to Search: ")

    found = False

    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == search_id:
                print("\nStudent Found:")
                print(f"ID      : {row[0]}")
                print(f"Name    : {row[1]}")
                print(f"Age     : {row[2]}")
                print(f"Subject : {row[3]}")
                print(f"Marks   : {row[4]}\n")
                found = True
                break

    if not found:
        print("Student Not Found.\n")


# Update Student
def update_student():
    student_id = input("Enter Student ID to Update: ")

    rows = []
    found = False

    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == student_id:
                print("Enter New Details")

                row[1] = input("New Name: ")
                row[2] = input("New Age: ")
                row[3] = input("New Subject: ")
                row[4] = input("New Marks: ")

                found = True

            rows.append(row)

    if found:
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        print("Student Updated Successfully!\n")
    else:
        print("Student Not Found.\n")


# Delete Student
def delete_student():
    student_id = input("Enter Student ID to Delete: ")

    rows = []
    found = False

    with open(FILE_NAME, mode='r') as file:
        reader = csv.reader(file)

        for row in reader:
            if row[0] == student_id:
                found = True
                continue

            rows.append(row)

    if found:
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        print("Student Deleted Successfully!\n")
    else:
        print("Student Not Found.\n")


# Main Menu
def menu():
    initialize_file()

    while True:
        print("========== STUDENT RECORD MANAGEMENT ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter Choice (1-6): ")

        if choice == '1':
            add_student()

        elif choice == '2':
            view_students()

        elif choice == '3':
            search_student()

        elif choice == '4':
            update_student()

        elif choice == '5':
            delete_student()

        elif choice == '6':
            print("Exiting Program...")
            break

        else:
            print("Invalid Choice. Try Again.\n")


if __name__ == "__main__":
    menu()