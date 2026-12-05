from pydantic import BaseModel
from typing import List, Dict, Optional

# Patient class: Defines the structure of patient data
class Patient(BaseModel):

    # Required fields: These values must be provided
    name: str
    age: int
    weight: float

    # Default value: If married is not provided, False will be used
    married: bool = False

    # Optional field: allergies can contain a list of strings or None
    # If no value is provided, it will automatically be None
    allergies: Optional[List[str]] = None

    # Dictionary field: Stores contact details as key-value pairs
    contact_details: Dict[str, str]


# Function to insert and display patient information
def insert_patient_data(patient: Patient):

    print("Patient Name:", patient.name)
    print("Patient Age:", patient.age)
    print("Patient Weight:", patient.weight)
    print("Married:", patient.married)
    print("Allergies:", patient.allergies)
    print("Contact Details:", patient.contact_details)

    print("Patient Data Updated Successfully!")


# Patient information
# We are not providing married and allergies here
# Pydantic will automatically use their default values
patient_info = {
    "name": "Mohit",
    "age": 25,
    "weight": 75.2,
    "contact_details": {
        "email": "abcd@gmail.com",
        "phone": "1234567890"
    }
}

# ** unpacks dictionary values into Patient model fields
patient1 = Patient(**patient_info)

# Passing validated Patient object to the function
insert_patient_data(patient1)
