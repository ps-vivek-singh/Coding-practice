def validate_id(emp_id):
    return emp_id.strip() != ""

def validate_name(name):
    return name.strip() != ""

def validate_email(email):
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None
