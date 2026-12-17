"""
manager.py
EmployeeManager keeps the list of employees and does all the work:
add, view, search, update, delete, reports and saving/loading the JSON file.
"""

import json
import os

from models import employee_from_dict


class EmployeeManager:
    def __init__(self, filepath=None):
        # data file is always stored next to this code, whichever folder you run from
        if filepath is None:
            base_folder = os.path.dirname(os.path.abspath(__file__))
            filepath = os.path.join(base_folder, "data", "employees.json")

        self.filepath = filepath
        self.employees = []
        self.load()

    # ---------- file handling ----------
    def load(self):
        if not os.path.exists(self.filepath):
            return  # first run, nothing saved yet

        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                records = json.load(file)
            self.employees = [employee_from_dict(r) for r in records]
        except (json.JSONDecodeError, KeyError, ValueError, TypeError):
            # file is damaged: keep a backup copy and start fresh
            backup = self.filepath + ".bak"
            os.replace(self.filepath, backup)
            self.employees = []
            print(f"Warning: data file was corrupted. Backup saved as {backup}")
        except OSError as error:
            print("Could not read the data file:", error)

    def save(self):
        try:
            os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
            with open(self.filepath, "w", encoding="utf-8") as file:
                json.dump([e.to_dict() for e in self.employees], file, indent=4)
            return True
        except OSError as error:
            print("Could not save the data file:", error)
            return False

    # ---------- checks ----------
    def id_exists(self, emp_id):
        return self.find_by_id(emp_id) is not None

    def email_exists(self, email, ignore_id=None):
        email = email.strip().lower()
        for emp in self.employees:
            if emp.email == email and emp.emp_id != ignore_id:
                return True
        return False

    # ---------- CRUD ----------
    def add_employee(self, employee):
        if self.id_exists(employee.emp_id):
            raise ValueError("An employee with this ID already exists")
        if self.email_exists(employee.email):
            raise ValueError("This email is already used by another employee")
        self.employees.append(employee)
        self.save()

    def get_all(self):
        return self.employees

    def find_by_id(self, emp_id):
        for emp in self.employees:
            if emp.emp_id.lower() == emp_id.strip().lower():
                return emp
        return None

    def search_by_name(self, text):
        text = text.strip().lower()
        return [e for e in self.employees if text in e.name.lower()]

    def delete_employee(self, emp_id):
        emp = self.find_by_id(emp_id)
        if emp is None:
            return False
        self.employees.remove(emp)
        self.save()
        return True

    # ---------- reports ----------
    def report(self):
        total = len(self.employees)
        by_department = {}
        by_type = {}
        total_salary = 0

        for emp in self.employees:
            key = emp.department.lower()
            if key not in by_department:
                by_department[key] = [emp.department, 0]
            by_department[key][1] += 1

            by_type[emp.emp_type] = by_type.get(emp.emp_type, 0) + 1
            total_salary += emp.salary

        return {
            "total": total,
            "by_department": [tuple(v) for v in by_department.values()],
            "by_type": by_type,
            "total_salary": total_salary,
        }
