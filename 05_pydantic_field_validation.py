
from pydantic import BaseModel, EmailStr, Field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):

    # Annotated + Field:
    # max_length=50 means name cannot contain more than 50 characters
    # title and description provide documentation for this field
    # examples show sample values
    name: Annotated[
        str,
        Field(
            max_length=50,
            title="Name of the patient",
            description="Enter the patient's name (maximum 50 characters)",
            examples=["Mohit", "Rohit"]
        )
    ]

    # EmailStr automatically validates email format
    email: EmailStr

    # LinkedIn URL stored as a string
    linkedin_url: str

    # Patient age must be an integer
    age: int

    # gt=0 means weight must be greater than zero
    # strict=True prevents automatic type conversion
    weight: Annotated[
        float,
        Field(gt=0, strict=True)
    ]

    # Default value is None if married is not provided
    married: Annotated[
        Optional[bool],
        Field(default=None, description="Is the patient married or not?")
    ]

    # Optional list of allergies
    # default=None means this field is not compulsory
    # max_length=5 means maximum 5 allergy items
    allergies: Optional[List[str]] = Field(
        default=None,
        max_length=5
    )

    # Dictionary containing contact information
    contact_details: Dict[str, str]


# Function to insert and display patient data
def insert_patient_data(patient: Patient):

    print("Name:", patient.name)
    print("Email:", patient.email)
    print("LinkedIn:", patient.linkedin_url)
    print("Age:", patient.age)
    print("Weight:", patient.weight)
    print("Married:", patient.married)
    print("Allergies:", patient.allergies)
    print("Contact Details:", patient.contact_details)

    print("Patient Data Updated Successfully!")


# Patient information
patient_info = {
    "name": "Mohit",
    "email": "abcd@gmail.com",
    "linkedin_url": "http://linkedin.com/123",
    "age": 25,
    "weight": 75.2,
    "contact_details": {
        "phone": "1234567890"
    }
}


# ** unpacks dictionary into Patient model fields
# Pydantic validates all fields while creating the object
patient1 = Patient(**patient_info)

# Pass validated patient object to the function
insert_patient_data(patient1)
