
from pydantic import BaseModel


# Address model: Stores patient address information
class Address(BaseModel):

    city: str
    state: str
    pin: int


# Patient model: Stores patient information
class Patient(BaseModel):

    name: str
    gender: str
    age: int

    # Nested Model:
    # Address model is used inside Patient model
    address: Address


# Address information dictionary
address_dict = {
    "city": "Gurgaon",
    "state": "Haryana",
    "pin": 122001
}


# Convert dictionary into Address model object
address1 = Address(**address_dict)


# Patient information dictionary
patient_dict = {
    "name": "Nitish",
    "gender": "Male",
    "age": 35,

    # Passing Address model object inside Patient model
    "address": address1
}


# Create Patient object
# Pydantic validates both Patient and Address data
patient1 = Patient(**patient_dict)


# Access normal Patient fields
print("Patient Name:", patient1.name)
print("Patient Age:", patient1.age)

# Access nested Address fields
print("City:", patient1.address.city)
print("State:", patient1.address.state)
print("PIN:", patient1.address.pin)
