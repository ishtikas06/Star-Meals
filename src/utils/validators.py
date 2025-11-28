import re

def check_valid_name(value: str):
        value = value.strip()
        if not value:
            raise ValueError(f"Name cannot be empty")
        if not re.match(r"^[a-zA-Z][A-Za-z ]*$", value):
            raise ValueError(f"Name can only contain Alphabets and space")
        return value

def check_password(value: str):
        value = value.strip()
        if not value:
            raise ValueError(f"Passowrd cannot be empty")
        if not re.match(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$#%])[A-Za-z\d@$#%]{6,20}$", value):
            raise ValueError(f"Passowrd must contain only alphanumeric and special character")
        return value

def check_phone(value: str):
        value = value.strip()
        if not value:
            raise ValueError(f"Phone number cannot be empty")
        if not re.match(r"^[1-9][0-9]*$", value):
            raise ValueError(f"Phone number only contain numbers not starting with 0")
        return value

def check_restaurant_name(value: str):
        value = value.strip()
        if not value:
            raise ValueError(f"Name cannot be empty")
        if not re.match(r"^[a-zA-Z][A-Za-z\-&:,' ]*$", value):
            raise ValueError(f"Name can only contain Alphabets and space")
        return value

def check_address(value: str):
        value = value.strip()
        if not value:
            raise ValueError(f"Address cannot be empty")
        if not re.match(r"^^[A-Za-z][A-Za-z0-9\-, ]*$", value):
            raise ValueError(f"Address can only contain Alphanumeric characters and space")
        return value
