"""
main.py
Run this file to start the Employee Management System.

    python main.py
"""

import validators
from manager import EmployeeManager
from models import FullTimeEmployee, Intern


# ---------- small helper functions ----------
def ask(prompt, check, error_message, default=None):
    """Keep asking until the user types a valid value.
    If a default is given, pressing Enter keeps the old value."""
    while True:
        value = input(prompt).strip()
        if value == "" and default is not None:
            return default
        if check(value):
            return value
        print("  ->", error_message)


def show_table(employees):
    if not employees:
        print("\nNo records found.")
        return

    line = "-" * 92
    print("\n" + line)
    print(f"{'ID':<8}{'Name':<22}{'Department':<18}{'Designation':<20}{'Type':<10}{'Salary':>12}")
    print(line)
    for e in employees:
        print(f"{e.emp_id:<8}{e.name:<22}{e.department:<18}{e.designation:<20}"
              f"{e.emp_type:<10}{e.salary:>12,.0f}")
    print(line)
    print(f"Total records: {len(employees)}   (salary is per month, in Rs.)")


def pause():
    input("\nPress Enter to go back to the menu...")


# ---------- menu actions ----------
def add_employee(manager):
    print("\n=== Add New Employee ===")

    emp_id = ask("Employee ID (e.g. E101): ", validators.is_valid_id,
                 "ID must be 2-10 letters/digits, no spaces.")
    if manager.id_exists(emp_id):
        print("An employee with this ID already exists.")
        return

    print("Employee type:  1. Full-Time   2. Intern")
    choice = ask("Choose (1/2): ", lambda v: v in ("1", "2"), "Please enter 1 or 2.")

    name = ask("Name: ", validators.is_valid_name, "Name should contain only letters.")
    department = ask("Department: ", validators.is_valid_text, "Enter a proper department name.")
    designation = ask("Designation: ", validators.is_valid_text, "Enter a proper designation.")

    email = ask("Email: ", validators.is_valid_email, "Enter a valid email like name@example.com")
    if manager.email_exists(email):
        print("This email is already used by another employee.")
        return

    if choice == "1":
        salary = ask("Monthly salary (Rs.): ", validators.is_valid_salary, "Enter a positive number.")
        bonus = ask("Yearly bonus (Rs., 0 if none): ", validators.is_valid_bonus,
                    "Enter 0 or a positive number.")
        employee = FullTimeEmployee(emp_id, name, department, designation, email, salary, bonus)
    else:
        salary = ask("Monthly stipend (Rs.): ", validators.is_valid_salary, "Enter a positive number.")
        months = ask("Internship duration in months (1-24): ", validators.is_valid_duration,
                     "Enter a whole number between 1 and 24.")
        employee = Intern(emp_id, name, department, designation, email, salary, months)

    manager.add_employee(employee)
    print("\nEmployee added successfully!")


def view_all(manager):
    print("\n=== All Employees ===")
    show_table(manager.get_all())


def search_by_id(manager):
    print("\n=== Search by Employee ID ===")
    emp_id = input("Enter Employee ID: ").strip()
    employee = manager.find_by_id(emp_id)
    if employee is None:
        print("No employee found with that ID.")
    else:
        print(employee.details())


def search_by_name(manager):
    print("\n=== Search by Name ===")
    text = input("Enter name (full or part): ").strip()
    if text == "":
        print("Please type something to search.")
        return
    results = manager.search_by_name(text)
    if not results:
        print("No employee found with that name.")
    for employee in results:
        print(employee.details())


def update_employee(manager):
    print("\n=== Update Employee ===")
    emp_id = input("Enter Employee ID to update: ").strip()
    employee = manager.find_by_id(emp_id)
    if employee is None:
        print("No employee found with that ID.")
        return

    print(employee.details())
    print("Press Enter to keep the old value.\n")

    employee.name = ask(f"Name [{employee.name}]: ", validators.is_valid_name,
                        "Name should contain only letters.", default=employee.name)
    employee.department = ask(f"Department [{employee.department}]: ", validators.is_valid_text,
                              "Enter a proper department name.", default=employee.department)
    employee.designation = ask(f"Designation [{employee.designation}]: ", validators.is_valid_text,
                               "Enter a proper designation.", default=employee.designation)

    while True:
        new_email = ask(f"Email [{employee.email}]: ", validators.is_valid_email,
                        "Enter a valid email.", default=employee.email)
        if manager.email_exists(new_email, ignore_id=employee.emp_id):
            print("  -> This email is already used by another employee.")
        else:
            employee.email = new_email
            break

    employee.salary = ask(f"Salary [{employee.salary:,.0f}]: ", validators.is_valid_salary,
                          "Enter a positive number.", default=employee.salary)

    # fields that belong only to a particular type
    if isinstance(employee, FullTimeEmployee):
        employee.bonus = ask(f"Yearly bonus [{employee.bonus:,.0f}]: ", validators.is_valid_bonus,
                             "Enter 0 or a positive number.", default=employee.bonus)
    elif isinstance(employee, Intern):
        employee.duration_months = ask(f"Duration in months [{employee.duration_months}]: ",
                                       validators.is_valid_duration,
                                       "Enter a whole number between 1 and 24.",
                                       default=employee.duration_months)

    if manager.save():
        print("\nEmployee updated successfully!")


def delete_employee(manager):
    print("\n=== Delete Employee ===")
    emp_id = input("Enter Employee ID to delete: ").strip()
    employee = manager.find_by_id(emp_id)
    if employee is None:
        print("No employee found with that ID.")
        return

    print(employee.details())
    sure = input("Are you sure you want to delete this record? (y/n): ").strip().lower()
    if sure == "y":
        manager.delete_employee(emp_id)
        print("Employee deleted.")
    else:
        print("Delete cancelled.")


def show_report(manager):
    print("\n=== Reports ===")
    data = manager.report()

    print(f"Total employees : {data['total']}")
    print(f"Total monthly salary/stipend : Rs. {data['total_salary']:,.2f}")

    print("\nEmployees by department:")
    if not data["by_department"]:
        print("  (no data)")
    for name, count in data["by_department"]:
        print(f"  {name:<20} {count}")

    print("\nEmployees by type:")
    for emp_type, count in data["by_type"].items():
        print(f"  {emp_type:<20} {count}")


# ---------- main program ----------
def main():
    manager = EmployeeManager()

    menu = """
==========================================
      EMPLOYEE MANAGEMENT SYSTEM
==========================================
 1. Add employee
 2. View all employees
 3. Search by Employee ID
 4. Search by Name
 5. Update employee
 6. Delete employee
 7. Reports
 0. Exit
------------------------------------------"""

    actions = {
        "1": add_employee,
        "2": view_all,
        "3": search_by_id,
        "4": search_by_name,
        "5": update_employee,
        "6": delete_employee,
        "7": show_report,
    }

    while True:
        print(menu)
        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Thank you. Goodbye!")
            break

        action = actions.get(choice)
        if action is None:
            print("Invalid choice, please pick a number from the menu.")
            continue

        try:
            action(manager)
        except ValueError as error:
            print("Input problem:", error)
        except Exception as error:
            # last safety net so the program never crashes in front of the examiner
            print("Something went wrong:", error)

        pause()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram closed. Goodbye!")
