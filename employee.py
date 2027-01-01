import mysql.connector
from database import get_connection


def add_employee():

    try:
        print("\n----- ADD EMPLOYEE -----")

        name = input("Enter Employee Name: ")
        gender = input("Enter Gender: ")
        age = int(input("Enter Age: "))
        department = input("Enter Department: ")
        designation = input("Enter Designation: ")
        email = input("Enter Email: ")
        phone = input("Enter Phone Number: ")
        salary = float(input("Enter Salary: "))

        if not name.strip():
            print("Employee name cannot be empty!")
            return

        if age <= 0 or salary < 0:
            print("Please enter valid age and salary!")
            return

        con = get_connection()
        cursor = con.cursor()

        query = """
        INSERT INTO employees
        (name, gender, age, department, designation, email, phone, salary)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            name, gender, age, department,
            designation, email, phone, salary
        )

        cursor.execute(query, values)

        con.commit()

        print("\nEmployee Added Successfully!")

    except ValueError:
        print("Please enter valid numeric values for age and salary.")

    except mysql.connector.Error as e:
        print("Error:", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

        if 'con' in locals() and con.is_connected():
            con.close()

def view_employees():

    try:
        print("\n----- EMPLOYEE DETAILS -----")

        con = get_connection()
        cursor = con.cursor(dictionary=True)

        query = "SELECT * FROM employees"

        cursor.execute(query)

        records = cursor.fetchall()

        if len(records) == 0:
            print("No Employee Records Found!")

        else:
            for emp in records:

                print("\n-----------------------------")

                print("Employee ID:", emp['employee_id'])
                print("Name:", emp['name'])
                print("Gender:", emp['gender'])
                print("Age:", emp['age'])
                print("Department:", emp['department'])
                print("Designation:", emp['designation'])
                print("Email:", emp['email'])
                print("Phone:", emp['phone'])
                print("Salary:", emp['salary'])

                print("-----------------------------")

    except mysql.connector.Error as e:
        print("Error:", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

        if 'con' in locals() and con.is_connected():
            con.close()

def search_employee():

    try:
        print("\n----- SEARCH EMPLOYEE -----")

        emp_id = int(input("Enter Employee ID: "))

        con = get_connection()
        cursor = con.cursor(dictionary=True)

        query = "SELECT * FROM employees WHERE employee_id = %s"

        cursor.execute(query, (emp_id,))

        emp = cursor.fetchone()

        if emp:

            print("\nEmployee Found!")

            print("Employee ID:", emp['employee_id'])
            print("Name:", emp['name'])
            print("Gender:", emp['gender'])
            print("Age:", emp['age'])
            print("Department:", emp['department'])
            print("Designation:", emp['designation'])
            print("Email:", emp['email'])
            print("Phone:", emp['phone'])
            print("Salary:", emp['salary'])

        else:
            print("Employee Not Found!")

    except ValueError:
        print("Please enter a valid Employee ID.")

    except mysql.connector.Error as e:
        print("Error:", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

        if 'con' in locals() and con.is_connected():
            con.close()

def update_employee():

    try:
        print("\n----- UPDATE EMPLOYEE -----")

        emp_id = int(input("Enter Employee ID to Update: "))

        con = get_connection()
        cursor = con.cursor()

        # Check whether employee exists
        cursor.execute(
            "SELECT * FROM employees WHERE employee_id = %s",
            (emp_id,)
        )

        emp = cursor.fetchone()

        if emp is None:
            print("Employee Not Found!")
            return

        print("\nEnter Updated Employee Details:")

        name = input("Enter New Name: ")
        gender = input("Enter New Gender: ")
        age = int(input("Enter New Age: "))
        department = input("Enter New Department: ")
        designation = input("Enter New Designation: ")
        email = input("Enter New Email: ")
        phone = input("Enter New Phone: ")
        salary = float(input("Enter New Salary: "))

        if not name.strip() or age <= 0 or salary < 0:
            print("Please enter valid employee details!")
            return

        query = """
        UPDATE employees
        SET name = %s,
            gender = %s,
            age = %s,
            department = %s,
            designation = %s,
            email = %s,
            phone = %s,
            salary = %s
        WHERE employee_id = %s
        """

        values = (
            name, gender, age, department,
            designation, email, phone, salary, emp_id
        )

        cursor.execute(query, values)

        con.commit()

        print("\nEmployee Updated Successfully!")

    except ValueError:
        print("Please enter valid numeric values.")

    except mysql.connector.Error as e:
        print("Error:", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

        if 'con' in locals() and con.is_connected():
            con.close()

def delete_employee():

    try:
        print("\n----- DELETE EMPLOYEE -----")

        emp_id = int(input("Enter Employee ID to Delete: "))

        con = get_connection()
        cursor = con.cursor()

        query = "SELECT * FROM employees WHERE employee_id = %s"

        cursor.execute(query, (emp_id,))

        emp = cursor.fetchone()

        if emp:

            confirm = input(
                "Are you sure you want to delete this employee? (y/n): "
            )

            if confirm.lower() == 'y':

                delete_query = """
                DELETE FROM employees
                WHERE employee_id = %s
                """

                cursor.execute(delete_query, (emp_id,))

                con.commit()

                print("Employee Deleted Successfully!")

            else:
                print("Deletion Cancelled!")

        else:
            print("Employee Not Found!")

    except ValueError:
        print("Please enter a valid Employee ID.")

    except mysql.connector.Error as e:
        print("Error:", e)

    finally:
        if 'cursor' in locals():
            cursor.close()

        if 'con' in locals() and con.is_connected():
            con.close()