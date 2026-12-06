
from pydantic import BaseModel, field_validator
from typing import List, Dict


# Patient model: Defines patient data and validation rules
class Patient(BaseModel):

    name: str
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    email: str

    # Custom validator for email domain
    @field_validator("email")
    @classmethod
    def email_validator(cls, value):

        # Only these email domains are allowed
        valid_domains = ["hdfc.com", "icici.com"]

        # Extract domain name from email
        domain_name = value.split("@")[-1]

        # Check whether the domain is allowed
        if domain_name not in valid_domains:
            raise ValueError("Not a valid domain")

        return value

    # Custom validator to transform name into uppercase
    @field_validator("name")
    @classmethod
    def transform_name(cls, value):

        # Convert name into uppercase
        return value.upper()

    # Validate age before Pydantic's normal validation
    @field_validator("age", mode="before")
    @classmethod
    def validate_age(cls, value):

        # Age must be greater than 0 and less than 100
        if isinstance(value, int) and not isinstance(value, bool):
            if 0 < value < 100:
                return value

        raise ValueError("Age should be in between 0 and 100")


# Function to display patient information
def insert_patient_data(patient: Patient):

    print("Name:", patient.name)
    print("Age:", patient.age)
    print("Weight:", patient.weight)
    print("Married:", patient.married)
    print("Allergies:", patient.allergies)
    print("Contact Details:", patient.contact_details)
    print("Email:", patient.email)

    print("Patient Data Updated Successfully!")


# Patient information dictionary
patient_info = {
    "name": "Mohit",
    "age": 25,
    "weight": 75.2,
    "married": True,
    "allergies": ["pollen", "dust"],
    "email": "abcd@hdfc.com",
    "contact_details": {
        "phone": "1234567890"
    }
}


# Unpack dictionary and create Patient object
# Pydantic automatically validates all fields
patient1 = Patient(**patient_info)


# Pass validated patient data to the function
insert_patient_data(patient1)
