import numpy as np
import pandas as pd
employees = {
    "employee_id": [1, 2, 3],
    "name": ["Samip Sharma", "Ram Thapa", "Sita Koirala"],
    "department": ["IT", "HR", "Finance"]
}


salaries = {
    "employee_id": [1, 2, 3],
    "salary": [50000, 45000, 60000],
    "bonus": [5000, 4000, 6000]
}

emp_=pd.DataFrame(employees)
sal_=pd.DataFrame(salaries)
mer=pd.concat([emp_,sal_])
mer_1=pd.merge(emp_,sal_)
print(mer)
print(mer_1)



#joining of 2 frame