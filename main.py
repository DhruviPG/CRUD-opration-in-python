from tkinter import * # use for normal widget
from tkinter import ttk # use treeview
from tkinter import messagebox # use for messages

from database import *
from validation import *

create_table()

root=Tk()
root.title("Employee Management system")
root.geometry("850x550")
root.resizable(False,False)

heading=Label(
    root,
    text="Employee management system",
    font=("Arial",18,"bold")
              )
heading.pack(pady=15)

name_var=StringVar()
email_var=StringVar()
role_var=StringVar()
salary_var=StringVar()

form_frame=Frame(root)
form_frame.pack(pady=10)

# Employee Name
Label(
    form_frame,
    text="Employee Name",
    font=("Arial",11)
).grid(row=0,column=0,padx=10,pady=8,sticky=W)

Entry(
    form_frame,
    textvariable=name_var,
    width=30,
    font=("Arial",11)
).grid(row=0,column=1,padx=10,pady=8)

# Email
Label(
    form_frame,
    text="Email",
    font=("Arial",11)
).grid(row=1,column=0,padx=10,pady=8,sticky=W)

Entry(
    form_frame,
    textvariable=email_var,
    width=30,
    font=("Arial", 11)
).grid(row=1,column=1,padx=10,pady=8)

# Role
Label(
    form_frame,
    text="Role",
    font=("Arial", 11)
).grid(row=2,column=0,padx=10,pady=8,sticky=W)

Entry(
    form_frame,
    textvariable=role_var,
    width=30,
    font=("Arial", 11)
).grid(row=2,column=1,padx=10,pady=8)

# Salary
Label(
    form_frame,
    text="Salary",
    font=("Arial",11)
).grid(row=3,column=0,padx=10,pady=8,sticky=W)

Entry(
    form_frame,
    textvariable=salary_var,
    width=30,
    font=("Arial", 11)
).grid(row=3,column=1,padx=10,pady=8)

button_frame=Frame(root)
button_frame.pack(pady=15)

def show_employee():
    con=get_connection()
    cursor=con.cursor()

    cursor.execute("select * from employees")
    rows=cursor.fetchall()
    employee_table.delete(*employee_table.get_children())

    for row in rows:
        employee_table.insert("",END,values=row)

    con.close()

def clear_fields():
    name_var.set("")
    email_var.set("")
    role_var.set("")
    salary_var.set("")
    employee_table.selection_remove(employee_table.selection())

def add_employee():
    name=name_var.get()
    email=email_var.get()
    role=role_var.get()
    salary=salary_var.get()

    valid,message=validate_name(name)
    if not valid:
        messagebox.showerror("Validation Error", message)
        return

    valid, message = validate_email(email)
    if not valid:
        messagebox.showerror("Validation Error", message)
        return

    valid, message = validate_role(role)
    if not valid:
        messagebox.showerror("Validation Error", message)
        return

    valid, message = validate_salary(salary)
    if not valid:
        messagebox.showerror("Validation Error", message)
        return

    con = get_connection()
    cursor = con.cursor()

    cursor.execute(
        "insert into employees(name, email, role, salary) values(?, ?, ?, ?)",
        (name, email, role, salary)
    )

    con.commit()
    con.close()

    show_employee()
    clear_fields()

    messagebox.showinfo("Success", "Employee added successfully.")

def get_cursor(event):
    selected_row = employee_table.focus()
    data = employee_table.item(selected_row)
    row = data["values"]

    if len(row) == 0:
        return

    name_var.set(row[1])
    email_var.set(row[2])
    role_var.set(row[3])
    salary_var.set(row[4])

def update_employee():
    selected_row = employee_table.focus()
    data = employee_table.item(selected_row)
    row = data["values"]

    if len(row) == 0:
        messagebox.showerror("Error", "Please select an employee.")
        return

    emp_id = row[0]

    name = name_var.get()
    email = email_var.get()
    role = role_var.get()
    salary = salary_var.get()

    valid, message = validate_name(name)
    if not valid:
        messagebox.showerror("Validation Error", message)
        return

    valid, message = validate_email(email)
    if not valid:
        messagebox.showerror("Validation Error", message)
        return

    valid, message = validate_role(role)
    if not valid:
        messagebox.showerror("Validation Error", message)
        return

    valid, message = validate_salary(salary)
    if not valid:
        messagebox.showerror("Validation Error", message)
        return

    con = get_connection()
    cursor = con.cursor()

    cursor.execute(
        "update employees set name=?, email=?, role=?, salary=? where id=?",
        (name, email, role, salary, emp_id)
    )

    con.commit()
    con.close()

    show_employee()
    clear_fields()

    messagebox.showinfo("Success", "Employee updated successfully.")

def delete_employee():
    selected_row = employee_table.focus()
    data = employee_table.item(selected_row)
    row = data["values"]

    if len(row) == 0:
        messagebox.showerror("Error", "Please select an employee.")
        return

    answer = messagebox.askyesno(
        "Delete",
        "Do you want to delete this employee?"
    )

    if not answer:
        return

    con = get_connection()
    cursor = con.cursor()

    cursor.execute(
        "delete from employees where id=?",
        (row[0],)
    )

    con.commit()
    con.close()
    show_employee()
    clear_fields()
    messagebox.showinfo("Success", "Employee deleted successfully.")
    
#add button
add_btn=Button(
    button_frame,
    text="Add",
    width=12,
    font=("Arial",11),
    cursor="hand2",
    command=add_employee
)
add_btn.grid(row=0,column=0,padx=8)

#update button
update_btn=Button(
    button_frame,
    text="Update",
    width=12,
    font=("Arial",11),
    cursor="hand2",
    command=update_employee
)
update_btn.grid(row=0,column=1,padx=8)

#delete button
delete_btn=Button(
    button_frame,
    text="Delete",
    width=12,
    font=("Arial",11),
    cursor="hand2",
    command=delete_employee
)
delete_btn.grid(row=0,column=2,padx=8)

#clear button
clear_btn=Button(
    button_frame,
    text="Clear",
    width=12,
    font=("Arial",11),
    cursor="hand2",
    command=clear_fields
)
clear_btn.grid(row=0, column=3, padx=8)

#employee table
table_frame=Frame(root)
table_frame.pack(pady=10)

scroll_y=Scrollbar(table_frame,orient=VERTICAL)
scroll_x=Scrollbar(table_frame,orient=HORIZONTAL)

employee_table=ttk.Treeview(
    table_frame,
    columns=("ID","Name","Email","Role","Salary"),
    yscrollcommand=scroll_y.set,
    xscrollcommand=scroll_x.set
)

scroll_y.config(command=employee_table.yview)
scroll_x.config(command=employee_table.xview)

scroll_y.pack(side=RIGHT,fill=Y)
scroll_x.pack(side=BOTTOM,fill=X)

employee_table.heading("ID",text="ID")
employee_table.heading("Name",text="Employee Name")
employee_table.heading("Email",text="Email")
employee_table.heading("Role", text="Role")
employee_table.heading("Salary", text="Salary")
employee_table["show"] = "headings"

employee_table.column("ID",width=60,anchor=CENTER)
employee_table.column("Name",width=180)
employee_table.column("Email",width=220)
employee_table.column("Role",width=150)
employee_table.column("Salary",width=120, anchor=CENTER)

employee_table.pack(fill=BOTH, expand=True)
employee_table.bind("<ButtonRelease-1>", get_cursor)
show_employee()

root.mainloop()
