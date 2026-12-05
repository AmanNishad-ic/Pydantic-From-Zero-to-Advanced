
from pydantic import BaseModel, EmailStr, AnyUrl
from typing import List, Dict, Optional


# Patient class: Defines the structure and validation rules
class Patient(BaseModel):

    name: str

    # EmailStr: Automatically validates whether the email format is valid
    email: EmailStr

    # AnyUrl: Validates whether the provided value is a valid URL
    linkedin_url: AnyUrl

    # Basic data types
    age: int
    weight: float

    # Default value: If not provided, married will be False
    married: bool = False

    # Optional field: Can contain a list of strings or None
    allergies: Optional[List[str]] = None

    # Dictionary containing contact information
    contact_details: Dict[str, str]


# Function to insert and display patient information
def insert_patient_data(patient: Patient):

    print("Name:", patient.name)
    print("Email:", patient.email)
    print("LinkedIn URL:", patient.linkedin_url)
    print("Age:", patient.age)
    print("Weight:", patient.weight)
    print("Married:", patient.married)
    print("Allergies:", patient.allergies)
    print("Contact Details:", patient.contact_details)

    print("Patient Data Updated Successfully!")


# Patient information
patient_info = {
    "name": "Mohit",

    # Valid email format required
    "email": "abcd@gmail.com",

    # Valid URL required
    "linkedin_url": "https://linkedin.com/in/123",

    "age": 25,
    "weight": 75.2,

    "contact_details": {
        "phone": "1234567890"
    }
}


# ** unpacks dictionary into Patient model fields
# Pydantic validates the data during object creation
patient1 = Patient(**patient_info)


# Passing validated Patient object to the function
insert_patient_data(patient1)
