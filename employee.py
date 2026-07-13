class Employee:
    def __init__(self, emp_id, name, email, department, designation, joining_date):
        self.emp_id = emp_id
        self.name = name
        self.email = email
        self.department = department
        self.designation = designation
        self.joining_date = joining_date

    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "email": self.email,
            "department": self.department,
            "designation": self.designation,
            "joining_date": self.joining_date
        }
