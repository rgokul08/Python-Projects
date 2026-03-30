import csv
import os

filename = "employees.csv"

if not os.path.exists(filename):
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["EmpID", "Name", "Department", "Salary"])

def line():
    print("-" * 60)

def read_data():
    with open(filename, 'r') as file:
        return list(csv.reader(file))

def write_data(rows):
    with open(filename, 'w', newline='') as file:
        csv.writer(file).writerows(rows)

def emp_exists(emp_id):
    data = read_data()
    for row in data:
        if row[0] == emp_id:
            return True
    return False

def add_employee():
    print("\n Add Employee")
    emp_id = input("Enter Employee ID: ")
    if emp_exists(emp_id):
        print("❌ Employee ID already exists!\n")
        return
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    try:
        salary = float(input("Enter Salary: "))
    except:
        print("❌ Invalid salary!\n")
        return
    with open(filename, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([emp_id, name, dept, salary])
    print("✅ Employee added successfully!\n")

def view_employees():
    data = read_data()
    if len(data) <= 1:
        print("\nNo employees found.\n")
        return
    line()
    print(f"{'ID':<10}{'Name':<15}{'Dept':<15}{'Salary':<10}")
    line()
    for row in data[1:]:
        print(f"{row[0]:<10}{row[1]:<15}{row[2]:<15}{row[3]:<10}")
    line()

def search_employee():
    emp_id = input("\nEnter Employee ID: ")
    data = read_data()
    for row in data:
        if row[0] == emp_id:
            print("\n Employee Found")
            print(f"ID : {row[0]}")
            print(f"Name : {row[1]}")
            print(f"Dept : {row[2]}")
            print(f"Salary: {row[3]}\n")
            return
    print("❌ Employee not found.\n")

def promote_employee():
    emp_id = input("\nEnter Employee ID: ")
    data = read_data()
    updated = False
    for row in data:
        if row[0] == emp_id:
            try:
                increment = float(input("Enter increment amount: "))
                row[3] = str(float(row[3]) + increment)
                updated = True
            except:
                print("❌ Invalid amount!\n")
                return
    if updated:
        write_data(data)
        print(" Employee promoted successfully!\n")
    else:
        print("❌ Employee not found.\n")

def delete_employee():
    emp_id = input("\nEnter Employee ID: ")
    data = read_data()
    new_data = [row for row in data if row[0] != emp_id]
    if len(data) == len(new_data):
        print("❌ Employee not found.\n")
    else:
        write_data(new_data)
        print(" Employee deleted successfully!\n")

# Main Menu Loop
while True:
    print("\n EMPLOYEE MANAGEMENT SYSTEM")
    line()
    print("1 Add Employee")
    print("2 View Employees")
    print("3 Search Employee")
    print("4 Promote Employee")
    print("5 Delete Employee")
    print("6 Exit")
    line()
    choice = input("Enter your choice: ")
    if choice == "1":
        add_employee()
    elif choice == "2":
        view_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        promote_employee()
    elif choice == "5":
        delete_employee()
    elif choice == "6":
        print("\n Exiting... Thank you!")
        break
    else:
        print("❌ Invalid choice!\n")