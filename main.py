from employee import Employee
from employee_service import EmployeeService
from validation import *

service=EmployeeService()

while True:
    print("\n"+"="*40)
    print("EMPLOYEE MANAGEMENT SYSTEM")
    print("="*40)
    print("1.Add Employee")
    print("2.View Employees")
    print("3.Search Employee")
    print("4.Update Employee")
    print("5.Delete Employee")
    print("6.Exit")
    choice=input("Enter Choice: ")

    if choice=="1":
        emp_id=input("Employee ID: ")
        if not validate_id(emp_id):
            print("Invalid ID"); continue
        name=input("Name: ")
        if not validate_name(name):
            print("Invalid Name"); continue
        email=input("Email: ")
        if not validate_email(email):
            print("Invalid Email"); continue
        department=input("Department: ")
        designation=input("Designation: ")
        joining_date=input("Joining Date: ")
        service.add_employee(Employee(emp_id,name,email,department,designation,joining_date))
    elif choice=="2":
        service.view_employees()
    elif choice=="3":
        service.search_employee(input("Enter Employee ID: "))
    elif choice=="4":
        service.update_employee(input("Enter Employee ID: "))
    elif choice=="5":
        service.delete_employee(input("Enter Employee ID: "))
    elif choice=="6":
        print("Thank You!"); break
    else:
        print("Invalid Choice")
