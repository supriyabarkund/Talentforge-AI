from dataclasses import dataclass

from .base_tool import BaseTool

@dataclass
class Employee:
    employee_id: str
    name: str
    department: str
    designation: str
    manager: str

EMPLOYEE_DB = {
    "EMP001": Employee(
        employee_id="EMP001",
        name="Alice",
        department="Engineering",
        designation="Software Engineer",
        manager="John"
    ),
    "EMP002": Employee(
        employee_id="EMP002",
        name="Bob",
        department="HR",
        designation="HR Executive",
        manager="Emma"
    ),
    "EMP003": Employee(
        employee_id="EMP003",
        name="Charlie",
        department="Marketing",
        designation="Marketing Specialist",
        manager="David"
    ),
    "EMP004": Employee(
        employee_id="EMP004",
        name="David",
        department="Sales",
        designation="Sales Manager",
        manager="Sarah"
    ),
    "EMP005": Employee(
        employee_id="EMP005",
        name="Emma",
        department="Finance",
        designation="Finance Analyst",
        manager="John"
    )
}


class EmployeeTool(BaseTool):
    """Tool for managing employee data."""

    SUPPORTED_ACTIONS = {
        "get_employee": ("get_employee", ["employee_id"]),
        "list_employees": ("list_employees", []),
        "count_employees": ("count_employees", []),
        "create_employee": ("create_employee", [
            "employee_id",
            "name",
            "department",
            "designation",
            "manager",
        ]),
        "edit_employee": ("edit_employee", [
            "employee_id",
            "name",
            "department",
            "designation",
            "manager",
        ]),
        "delete_employee": ("delete_employee", ["employee_id"]),
    }
    
    def get_employee(self, employee_id: str):
        employee = EMPLOYEE_DB.get(employee_id)
        if employee:
            return employee
        return None
    
    def list_employees(self):
        employees = list(EMPLOYEE_DB.values())
        if employees:
            return employees
        return None
    
    def count_employees(self):
        return len(EMPLOYEE_DB)
    
    def create_employee(self, employee_id: str, name: str, department: str, designation: str, manager: str):
        if employee_id in EMPLOYEE_DB:
            return None  # Employee already exists
        new_employee = Employee(
            employee_id=employee_id,
            name=name,
            department=department,
            designation=designation,
            manager=manager
        )
        EMPLOYEE_DB[employee_id] = new_employee
        return new_employee
    
    def edit_employee(self, employee_id: str, name: str = None, department: str = None, designation: str = None, manager: str = None):
        employee = EMPLOYEE_DB.get(employee_id)
        if not employee:
            return None  # Employee not found
        if name:
            employee.name = name
        if department:
            employee.department = department
        if designation:
            employee.designation = designation
        if manager:
            employee.manager = manager
        return employee
    
    def delete_employee(self, employee_id: str):
        if employee_id in EMPLOYEE_DB:
            del EMPLOYEE_DB[employee_id]
            return True
        return False  # Employee not found