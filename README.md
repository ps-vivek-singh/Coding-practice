# Employee Management System

A command-line based employee management system that allows you to manage employee records with persistent JSON storage.

**Submitted by:** Vivek Singh

## How to Run the Application

### Prerequisites
- Python 3.x installed on your system

### Steps
1. Navigate to the project directory:
   ```bash
   cd EmployeeManagementSystem
   ```

2. Run the application:
   ```bash
   python main.py
   ```

3. Follow the menu prompts to manage employees

## Features Implemented

### Core Functionality
- **Add Employee** - Create new employee records with ID, name, email, department, designation, and joining date
- **View Employees** - Display all employees in a formatted table view
- **Search Employee** - Find and display specific employee details by ID
- **Update Employee** - Modify existing employee information with validation
- **Delete Employee** - Remove employee records from the system

### Data Management
- **Persistent JSON Storage** - All employee data is automatically saved to `data.json`
- **Data Validation** - Input validation for employee IDs, names, and email addresses
- **Formatted Output** - Clean, readable display of employee information

### Validation Features
- Employee ID uniqueness check (prevents duplicate IDs)
- Name validation (non-empty)
- Email validation (proper email format using regex)
- Update validation (validates new data before saving)

![alt text](image-1.png)
