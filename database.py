import sqlite3
db_name="employee.db"

def get_connection():
    "sqlite databse"
    return sqlite3.connect(db_name)

def create_table():
    "create the emolpyee table if it does not exist."
    con=get_connection()
    cursor=con.cursor()
    cursor.execute("create table if not exists employees(id integer primary key autoincrement, name text not null, email text not null, role text not null, salary real not null)")

    con.commit()
    con.close()

if __name__=="__main__":
    create_table()
    print("Database created Successfully.")