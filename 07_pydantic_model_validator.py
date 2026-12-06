
from pydantic import BaseModel, model_validator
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

    # Model validator: Validates multiple fields together
    @model_validator(mode="after")
    def validate_emergency_contact(self):

        # If patient age is greater than 60,
        # emergency contact must be provided
        if self.age > 60 and "emergency" not in self.contact_details:

            raise ValueError(
                "Patient older than 60 must have an emergency contact"
            )

        # Return validated model
        return self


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


# Create Patient object
# Pydantic validates all fields and executes model_validator
patient1 = Patient(**patient_info)


# Pass validated patient data to the function
insert_patient_data(patient1)
