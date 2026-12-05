from pydantic import BaseModel
from typing import List,Dict

class Patient(BaseModel):
    name: str
    age:int
    weight: float
    married : bool
    allergies : List[str]
    contact_details : Dict[str,str]

def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)
    print("Updated")

patient_info = { "name": "Mohit","age":25,"weight":75.2,"married": True,"allergies": ["pollen","dost"],
              "contact_details": {'email':"abcd@gmail.com","phone": "1234567890"} }

patient1 = Patient(**patient_info)

insert_patient_data(patient1)