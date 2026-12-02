#employee data processing

employees = [
    {"name": "Amit", "salary": 25000, "department": "IT"},
    {"name": "Neha", "salary": 45000, "department": "HR"},
    {"name": "Raj", "salary": 60000, "department": "IT"},
    {"name": "Simran", "salary": 35000, "department": "Finance"},
    {"name": "Arjun", "salary": 80000, "department": "IT"},
    {"name": "Priya", "salary": 30000, "department": "HR"}
]

names = [emp["name"] for emp in employees]

mt40k=[emp["name"] for emp in employees if emp["salary"]>40000]

ITemp=[emp for emp in employees if emp["department"]=="IT"]

lt35k=[emp['name'] for emp in employees if emp["salary"]<35000]

name_salary = {
    emp["name"]: emp["salary"] for emp in employees
}

IT_salary={
    emp["name"]:emp["salary"] for emp in employees if emp["department"]=="IT"
}

sincrese=[emp["salary"]*1.10 for emp in employees] 

mt40kincrement={emp["name"]: emp["salary"]*1.10 for emp in employees if emp["salary"]>=40000}

