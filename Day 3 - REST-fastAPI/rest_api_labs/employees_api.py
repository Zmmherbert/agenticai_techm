from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel, Field 
 
app = FastAPI(title="Employee API") 
employees = ["Amit", "Priya", "Rahul"] 
 
class EmployeeInput(BaseModel): 
    name: str = Field(min_length=1) 
 
def check_index(index: int): 
    if index < 0 or index >= len(employees): 
        raise HTTPException(404, "Employee not found") 
 
@app.get("/employees") 
def get_employees(): 
    return employees 

@app.get("/employees/count")
def get_employee_count():
    return len(employees)
 
@app.get("/employees/{index}") 
def get_employee(index: int): 
    check_index(index) 
    return {"index": index, "name": employees[index]} 
 
@app.post("/employees", status_code=201) 
def add_employee(employee: EmployeeInput): 
    employees.append(employee.name) 
    return {"index": len(employees)-1, "name": employee.name} 
 
@app.put("/employees/{index}") 
def update_employee(index: int, employee: EmployeeInput): 
    check_index(index) 
    employees[index] = employee.name 
    return {"index": index, "name": employee.name} 
 
@app.delete("/employees/{index}") 
def delete_employee(index: int): 
    check_index(index) 
    return {"deleted": employees.pop(index)} 