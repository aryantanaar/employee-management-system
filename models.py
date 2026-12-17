"""
models.py
This file has the classes of the project.

Employee            -> parent (base) class
FullTimeEmployee    -> child class, adds a yearly bonus
Intern              -> child class, adds internship duration

Data inside the classes is kept private (starts with double underscore)
and is accessed only through properties (getters / setters).
"""

import validators


class Employee:
    emp_type = "Employee"

    def __init__(self, emp_id, name, department, designation, email, salary):
        if not validators.is_valid_id(emp_id):
            raise ValueError("Invalid Employee ID")
        self.__emp_id = emp_id

        # these go through the setters below, so they get validated too
        self.name = name
        self.department = department
        self.designation = designation
        self.email = email
        self.salary = salary

    # ---------- getters and setters ----------
    @property
    def emp_id(self):
        return self.__emp_id          # no setter: ID should never change

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        value = value.strip()
        if not validators.is_valid_name(value):
            raise ValueError("Invalid name")
        self.__name = value

    @property
    def department(self):
        return self.__department

    @department.setter
    def department(self, value):
        value = value.strip()
        if not validators.is_valid_text(value):
            raise ValueError("Invalid department")
        self.__department = value

    @property
    def designation(self):
        return self.__designation

    @designation.setter
    def designation(self, value):
        value = value.strip()
        if not validators.is_valid_text(value):
            raise ValueError("Invalid designation")
        self.__designation = value

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        value = value.strip().lower()
        if not validators.is_valid_email(value):
            raise ValueError("Invalid email")
        self.__email = value

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if not validators.is_valid_salary(value):
            raise ValueError("Invalid salary")
        self.__salary = float(value)

    # ---------- methods ----------
    def to_dict(self):
        """Convert the object to a dictionary so it can be saved in JSON."""
        return {
            "type": self.emp_type,
            "emp_id": self.emp_id,
            "name": self.name,
            "department": self.department,
            "designation": self.designation,
            "email": self.email,
            "salary": self.salary,
        }

    def extra_info(self):
        """Child classes override this to show their own fields."""
        return ""

    def details(self):
        """Returns the employee details as a neat block of text."""
        lines = [
            "-" * 42,
            f"Employee ID : {self.emp_id}",
            f"Name        : {self.name}",
            f"Type        : {self.emp_type}",
            f"Department  : {self.department}",
            f"Designation : {self.designation}",
            f"Email       : {self.email}",
            f"Salary      : Rs. {self.salary:,.2f} per month",
        ]
        extra = self.extra_info()
        if extra:
            lines.append(extra)
        lines.append("-" * 42)
        return "\n".join(lines)


class FullTimeEmployee(Employee):
    emp_type = "Full-Time"

    def __init__(self, emp_id, name, department, designation, email, salary, bonus=0):
        super().__init__(emp_id, name, department, designation, email, salary)
        self.bonus = bonus

    @property
    def bonus(self):
        return self.__bonus

    @bonus.setter
    def bonus(self, value):
        if not validators.is_valid_bonus(value):
            raise ValueError("Invalid bonus")
        self.__bonus = float(value)

    def to_dict(self):
        data = super().to_dict()
        data["bonus"] = self.bonus
        return data

    def extra_info(self):
        return f"Yearly Bonus: Rs. {self.bonus:,.2f}"


class Intern(Employee):
    emp_type = "Intern"

    def __init__(self, emp_id, name, department, designation, email, salary, duration_months=3):
        super().__init__(emp_id, name, department, designation, email, salary)
        self.duration_months = duration_months

    @property
    def duration_months(self):
        return self.__duration_months

    @duration_months.setter
    def duration_months(self, value):
        if not validators.is_valid_duration(value):
            raise ValueError("Invalid duration")
        self.__duration_months = int(value)

    def to_dict(self):
        data = super().to_dict()
        data["duration_months"] = self.duration_months
        return data

    def extra_info(self):
        return f"Internship  : {self.duration_months} month(s) (salary = stipend)"


def employee_from_dict(data):
    """Rebuild the correct object (FullTime or Intern) from a saved dictionary."""
    if data["type"] == "Intern":
        return Intern(
            data["emp_id"], data["name"], data["department"],
            data["designation"], data["email"], data["salary"],
            data["duration_months"],
        )
    return FullTimeEmployee(
        data["emp_id"], data["name"], data["department"],
        data["designation"], data["email"], data["salary"],
        data.get("bonus", 0),
    )
