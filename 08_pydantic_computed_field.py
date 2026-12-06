
from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict


# Patient model: Defines patient information
class Patient(BaseModel):

    name: str
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    email: EmailStr
    height: float  # Height in centimeters

    # Computed field: Calculates BMI using weight and height
    @computed_field
    @property
    def calculate_bmi(self) -> float:

        # Convert height from centimeters to meters
        height_in_meters = self.height / 100

        # BMI formula = Weight (kg) / Height (m) squared
        bmi = round(
            self.weight / (height_in_meters ** 2), 2
        )

        return bmi


# Function to display patient information
def insert_patient_data(patient: Patient):

    print("Name:", patient.name)
    print("Age:", patient.age)
    print("Weight:", patient.weight)
    print("Married:", patient.married)
    print("Allergies:", patient.allergies)
    print("Height:", patient.height, "cm")

    # Access calculated BMI like a normal property
    print("BMI:", patient.calculate_bmi)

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
    "height": 170,
    "email": "abcd@hdfc.com",
    "contact_details": {
        "phone": "1234567890"
    }
}


# Create Patient object
# Pydantic validates the provided data
patient1 = Patient(**patient_info)


# Display patient information and calculated BMI
insert_patient_data(patient1)
