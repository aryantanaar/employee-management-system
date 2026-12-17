# Employee Management System (Python, Console Based)

A simple menu-driven program to manage employee records.
It runs in the terminal and saves everything in a JSON file.

## Technologies used
- Python 3.8 or newer (the only thing you need to install)
- Built-in Python modules only: `json` (save/load), `os` (file paths), `re` (validation)
- No pip install, no database, no internet needed

## Project structure
```
employee_management/
|-- main.py          <- START HERE. Menu and user interaction
|-- models.py        <- Classes: Employee, FullTimeEmployee, Intern
|-- manager.py       <- CRUD, search, reports, JSON save/load
|-- validators.py    <- Checks for ID, name, email, salary, etc.
|-- data/
|   `-- employees.json   <- created automatically when you add the first employee
`-- README.md
```

## How to run (any computer)
1. Install Python from https://www.python.org/downloads/
   (on Windows, tick "Add Python to PATH" during installation)
2. Check it works: open Terminal / Command Prompt and type `python --version`
   (on Mac/Linux you may need `python3 --version`)
3. Unzip the project folder.
4. Open Terminal / Command Prompt inside the `employee_management` folder.
   - Windows: open the folder, click the address bar, type `cmd`, press Enter
   - Mac/Linux: right-click the folder -> "Open in Terminal"
5. Run: `python main.py`  (Mac/Linux: `python3 main.py`)
6. Use the numbers in the menu. Type 0 to exit.

You can also open the folder in VS Code and press the Run button on main.py.

## Sharing it with others
- Zip the whole `employee_management` folder and send it, or
- Upload it to GitHub and share the link (others can click Code -> Download ZIP).
Everyone follows the same "How to run" steps above.
Note: every person gets their own `data/employees.json`; records are not shared between computers.

## Which requirement is done where
| Requirement | Where |
|---|---|
| Classes, objects, constructors, methods | models.py, manager.py |
| Inheritance | FullTimeEmployee and Intern inherit from Employee (models.py) |
| Encapsulation | private variables like `__salary` with @property getters/setters (models.py) |
| CRUD | manager.py + menu options 1, 2, 5, 6 in main.py |
| Search by ID / Name | menu options 3 and 4 |
| JSON file handling | `load()` and `save()` in manager.py |
| Input validation | validators.py and the `ask()` function in main.py |
| Exception handling | try/except in manager.py and main.py |
| Reports | `report()` in manager.py, menu option 7 |

## Possible viva questions
- Why are variables private? To protect data; it can only change through setters that validate it.
- What is `super()`? It calls the parent class constructor/method from the child class.
- Why JSON? Simple, human-readable and supported by Python's built-in `json` module.
- How is data persistent? Every add/update/delete calls `save()`, and `load()` runs when the program starts.
