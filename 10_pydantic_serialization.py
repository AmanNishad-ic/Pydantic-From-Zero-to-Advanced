
from pydantic import BaseModel


# Address model
class Address(BaseModel):
    city: str
    state: str
    pin: int


# Patient model with nested Address model
class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address


# Address information
address_dict = {
    "city": "Gurgaon",
    "state": "Haryana",
    "pin": 122001
}

# Convert dictionary into Address object
address1 = Address(**address_dict)


# Patient information
patient_dict = {
    "name": "Nitish",
    "gender": "Male",
    "age": 35,
    "address": address1
}

# Create Patient object
patient1 = Patient(**patient_dict)


# 1. include:
# Returns only the selected fields
temp_include = patient1.model_dump(
    include=["name", "gender"]
)


# 2. exclude:
# Removes selected fields from the output
temp_exclude = patient1.model_dump(
    exclude=["name", "gender"]
)


# 3. Nested exclude:
# Removes only the state field from the nested Address model
temp_nested = patient1.model_dump(
    exclude={"address": {"state"}}
)


# 4. model_dump_json():
# Converts the complete Pydantic model into a JSON string
temp_json = patient1.model_dump_json()


# Display results
print("Include Output:", temp_include)
print("Exclude Output:", temp_exclude)
print("Nested Exclude Output:", temp_nested)
print("JSON Output:", temp_json)


# Check data types
print("Dictionary Type:", type(temp_include))
print("JSON Type:", type(temp_json))
