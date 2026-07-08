import re # for regular expression

def validate_name(name):

    if name.strip()=="":
        return False, "Name is required."
    
    if len(name)<3:
        return False, "Name must contain at least 3 characters."
    
    return True,""

def validate_email(email):
    pattern=r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if email.strip()=="":
        return False,"Email is required."
    
    if not re.match(pattern,email):
        return False,"Enter a valid email address."
    
    return True,""

def validate_salary(salary):
    if salary.strip()=="":
        return False,"Salary is required."
    
    try:
        salary=float(salary)
        if salary<=0:
            return False,"Salary must be grater than zero."
        
    except ValueError:
        return False,"Salary must be numeric."
    
    return True,""

def validate_role(role):

    if role.strip() == "":
        return False, "Role is required."

    if len(role) < 2:
        return False, "Role must contain at least 2 characters."

    return True, ""