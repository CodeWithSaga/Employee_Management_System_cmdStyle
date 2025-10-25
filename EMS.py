import os
import mysql.connector
from beautifultable import BeautifulTable


def clsscr():
    try:
        os.system('cls' if os.name == 'nt' else 'clear')
    except:
        pass


def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="employee_db"
    )


def calculate_salary(basic_pay):
    pf = basic_pay * 0.12
    hra = basic_pay * 0.15
    ta = basic_pay * 0.10
    gross = basic_pay + hra + ta
    net = gross - pf
    return pf, hra, ta, gross, net


def insert_employee():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT AUTO_INCREMENT FROM INFORMATION_SCHEMA.TABLES 
        WHERE TABLE_SCHEMA = 'employee_db' AND TABLE_NAME = 'employees'
    """)
    emp_id = cursor.fetchone()[0]
    print(f"\nEmployee ID: {emp_id}")

    name = input("Employee Name: ")
    address = input("Employee Address: ")
    contact = input("Contact Number: ")
    email = input("Email ID: ")
    blood = input("Blood Group: ")
    basic = float(input("Basic Pay: "))

    pf, hra, ta, gross, net = calculate_salary(basic)

    query = """
        INSERT INTO employees
        (name, address, contact, email, blood_group, basic_pay, pf, hra, ta, gross_pay, net_pay)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    data = (name, address, contact, email, blood, basic, pf, hra, ta, gross, net)
    cursor.execute(query, data)
    conn.commit()
    conn.close()

    print("\n-------- Salary Details --------")
    print(f"Basic Pay : {basic:.2f}")
    print(f"PF        : {pf:.2f}")
    print(f"HRA       : {hra:.2f}")
    print(f"TA        : {ta:.2f}")
    print(f"Gross Pay : {gross:.2f}")
    print(f"Net Pay   : {net:.2f}")
    print("Insert Successful!\n")


def show_all():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    conn.close()

    table = BeautifulTable()
    table.set_style(BeautifulTable.STYLE_GRID)
    table.columns.header = [
        "ID", "Name", "Address", "Contact", "Email", "Blood",
        "Basic", "PF", "HRA", "TA", "Gross", "Net"
    ]

    for row in rows:
        table.rows.append(row)

    print("\n------ All Employee Records ------")
    print(table)


def update_employee():
    conn = connect()
    cursor = conn.cursor()

    emp_id = int(input("Enter Employee ID to update: "))

    cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
    data = cursor.fetchone()

    if data:
        print("\nEmployee found. Enter new details:\n")

        name = input(f"New Name [{data[1]}]: ") or data[1]
        address = input(f"New Address [{data[2]}]: ") or data[2]
        contact = input(f"New Contact Number [{data[3]}]: ") or data[3]
        email = input(f"New Email ID [{data[4]}]: ") or data[4]
        blood = input(f"New Blood Group [{data[5]}]: ") or data[5]
        basic = input(f"New Basic Pay [{data[6]}]: ") or data[6]
        basic = float(basic)

        pf, hra, ta, gross, net = calculate_salary(basic)

        query = """
            UPDATE employees SET
                name=%s, address=%s, contact=%s, email=%s, blood_group=%s,
                basic_pay=%s, pf=%s, hra=%s, ta=%s, gross_pay=%s, net_pay=%s
            WHERE emp_id=%s
        """
        values = (name, address, contact, email, blood, basic, pf, hra, ta, gross, net, emp_id)
        cursor.execute(query, values)
        conn.commit()

        print("\nEmployee updated successfully!\n")
    else:
        print("Employee ID not found!\n")

    conn.close()


def delete_employee():
    conn = connect()
    cursor = conn.cursor()
    emp_id = int(input("Enter Employee ID to delete: "))

    cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
    row = cursor.fetchone()

    if row:
        print("\nRecord Found:")

        table = BeautifulTable()
        table.set_style(BeautifulTable.STYLE_GRID)
        table.columns.header = [
            "ID", "Name", "Address", "Contact", "Email", "Blood",
            "Basic", "PF", "HRA", "TA", "Gross", "Net"
        ]
        table.rows.append(row)
        print(table)

        confirm = input("Are you sure you want to delete this employee? (Y/N): ").strip().lower()
        if confirm == 'y':
            cursor.execute("DELETE FROM employees WHERE emp_id=%s", (emp_id,))
            conn.commit()
            print("Employee deleted successfully.")
        else:
            print("Deletion cancelled.")
    else:
        print("Employee ID not found!")

    conn.close()


def menu():
    while True:
        clsscr()
        print("\n===== Employee Management System =====\n")
        print("1. Insert Employee")
        print("2. Show All Employees")
        print("3. Update Employee Data")
        print("4. Delete Employee")
        print("5. Exit\n")

        choice = input("Enter your choice: ")

        if choice == '1':
            while True:
                insert_employee()
                again = input("Continue Insert (Y/N): ").strip().lower()
                if again != 'y':
                    break
        elif choice == '2':
            show_all()
            input("\nPress Enter to return to menu...")
        elif choice == '3':
            update_employee()
            input("\nPress Enter to return to menu...")
        elif choice == '4':
            delete_employee()
            input("\nPress Enter to return to menu...")
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice, try again.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    clsscr()
    menu()
