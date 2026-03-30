import csv
import os

FILENAME = "students.csv"

if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Age", "Department"])

def generate_id():
    with open(FILENAME, "r") as file:
        return str(sum(1 for _ in file)) 

def add_student():
    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    dept = input("Enter Department: ").strip()

    if not age.isdigit():
        print("Invalid Age!\n")
        return

    sid = generate_id()
    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([sid, name, age, dept])
    print("Student Added Successfully!\n")

def view_students():
    with open(FILENAME, "r") as file:
        reader = list(csv.reader(file))

    if len(reader) <= 1:
        print("No Records Found!\n")
        return

    print("\nStudent Records:")
    print("-" * 50)
    print(f"{'ID':<5}{'Name':<15}{'Age':<5}{'Dept':<15}")
    print("-" * 50)
    for row in reader[1:]:
        print(f"{row[0]:<5}{row[1]:<15}{row[2]:<5}{row[3]:<15}")
    print()

def search_student():
    key = input("Enter ID or Name: ").lower()
    found = False
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        next(reader) 
        for row in reader:
            if key in row[0].lower() or key in row[1].lower():
                print("Found:", row)
                found = True
    if not found:
        print("Record Not Found!\n")

def update_student():
    sid = input("Enter ID to Update: ")
    with open(FILENAME, "r") as file:
        rows = list(csv.reader(file))

    updated = False
    for i in range(1, len(rows)):
        if rows[i][0] == sid:
            rows[i][1] = input("New Name: ")
            rows[i][2] = input("New Age: ")
            rows[i][3] = input("New Dept: ")
            updated = True
            break

    if updated:
        with open(FILENAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)
        print("Record Updated!\n")
    else:
        print("ID Not Found!\n")

def delete_student():
    sid = input("Enter ID to Delete: ")
    with open(FILENAME, "r") as file:
        rows = list(csv.reader(file))

    new_rows = [rows[0]]  
    deleted = False
    for row in rows[1:]:
        if row[0] != sid:
            new_rows.append(row)
        else:
            deleted = True

    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(new_rows)

    if deleted:
        print("Record Deleted!\n")
    else:
        print("ID Not Found!\n")

def menu():
    while True:
        print("===== Student Record System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting Program...")
            break
        else:
            print("Invalid Choice!\n")

menu()