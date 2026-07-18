from talentforge.tools.employee_tool import EMPLOYEE_DB, Employee, EmployeeTool

def test_get_employee_success():
    tool = EmployeeTool()
    employee = tool.get_employee("EMP001")
    assert employee is not None
    assert employee.employee_id == "EMP001"
    assert employee.name == "Alice"
    assert employee.department == "Engineering"

def test_get_employee_not_found():
    tool = EmployeeTool()
    employee = tool.get_employee("EMP999")
    assert employee is None

def test_list_employees():
    tool = EmployeeTool()
    employees = tool.list_employees()
    assert employees is not None
    assert len(employees) == 5  # Assuming there are 5 employees in the EMPLOYEE_DB 

def test_create_employee():
    tool = EmployeeTool()
    new_employee = Employee(
        employee_id="EMP006",
        name="Frank",
        department="IT",
        designation="IT Support",
        manager="Alice"
    )
    EMPLOYEE_DB[new_employee.employee_id] = new_employee
    employee = tool.get_employee("EMP006")
    assert employee is not None
    assert employee.name == "Frank"

def test_edit_employee():
    tool = EmployeeTool()
    employee = tool.get_employee("EMP002")
    assert employee is not None
    assert employee.name == "Bob"
    
    # Edit the employee's name and department
    updated_employee = tool.edit_employee(
        employee_id="EMP002",
        name="Robert",
        department="Product"
    )
    
    assert updated_employee is not None
    assert updated_employee.name == "Robert"
    assert updated_employee.department == "Product"

def test_delete_employee():
    tool = EmployeeTool()
    employee = tool.get_employee("EMP003")
    assert employee is not None
    
    # Delete the employee
    deleted_employee = tool.delete_employee("EMP003")
    
    assert deleted_employee is not None
    
    # Verify that the employee is no longer in the database
    employee_after_deletion = tool.get_employee("EMP003")
    assert employee_after_deletion is None  