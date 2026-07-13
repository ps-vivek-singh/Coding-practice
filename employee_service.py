import json, os
FILE_NAME="data.json"

class EmployeeService:
    def __init__(self):
        self.employees=[]
        self.load_data()

    def load_data(self):
        if os.path.exists(FILE_NAME):
            try:
                with open(FILE_NAME,"r") as f:
                    self.employees=json.load(f)
            except:
                self.employees=[]

    def save_data(self):
        with open(FILE_NAME,"w") as f:
            json.dump(self.employees,f,indent=4)

    def add_employee(self,employee):
        for emp in self.employees:
            if emp["emp_id"]==employee.emp_id:
                print("Employee ID already exists.")
                return
        self.employees.append(employee.to_dict())
        self.save_data()
        print("Employee Added Successfully.")

    def view_employees(self):
        if not self.employees:
            print("No Employees Found.")
            return
        for emp in self.employees:
            print("-"*40)
            for k,v in emp.items():
                print(f"{k.replace('_',' ').title():15}: {v}")

    def search_employee(self,emp_id):
        for emp in self.employees:
            if emp["emp_id"]==emp_id:
                print("-"*40)
                for k,v in emp.items():
                    print(f"{k.replace('_',' ').title():15}: {v}")
                return
        print("Employee Not Found.")

    def update_employee(self,emp_id):
        from validation import validate_name, validate_email
        for emp in self.employees:
            if emp["emp_id"]==emp_id:
                name = input("New Name: ")
                if not validate_name(name):
                    print("Invalid Name"); return
                email = input("New Email: ")
                if not validate_email(email):
                    print("Invalid Email"); return
                emp["name"] = name
                emp["email"] = email
                emp["department"] = input("New Department: ")
                emp["designation"] = input("New Designation: ")
                emp["joining_date"] = input("New Joining Date: ")
                self.save_data()
                print("Updated Successfully.")
                return
        print("Employee Not Found.")

    def delete_employee(self,emp_id):
        for emp in self.employees:
            if emp["emp_id"]==emp_id:
                self.employees.remove(emp)
                self.save_data()
                print("Deleted Successfully.")
                return
        print("Employee Not Found.")
