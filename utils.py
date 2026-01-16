from datetime import datetime

# Valid pallet types for user input
VALID_PALLET_TYPES = ("EURO", "TEHO", "HÄKKI", "LAVA", "PAHVI")

def ask_pallet_type(p_type: str):
    while True:
        try:
            p_type = input("Pallet type: (EURO, TEHO, HÄKKI, LAVA, PAHVI)").upper()
            # Validate pallet type from predefined types
            if p_type in VALID_PALLET_TYPES:
                return p_type
            else:
                print("Invalid pallet type.")
        except ValueError:
            print("Pallet type not added")

def ask_pallet_weight(weight: float):
    while True:
        try:
            weight = float(input("Pallet weight: "))
            # Validate positive weight
            if weight > 0:
                return weight
            else:
                print("Invalid: Weight must be a positive number greater than 0.")
        except ValueError:
            print("Weight not added")

def ask_work_id(w_id: int):
    while True:
        try:
            w_id = int(input("Work ID: "))
            # Validate work ID length
            if len(str(w_id)) != 6:
                print("Invalid Work ID: Must be 6 digits.")
                return w_id
        except ValueError:
            print("Work ID not added")

def ask_date_received(date_rec: str):
    while True:
        try:
            date_rec = input("Date received (YYYY-MM-DD): ")
            # Basic validation for date format
            datetime.strptime(date_rec, "%Y-%m-%d")
            return date_rec
        except ValueError:
            print("Date not added")

def ask_date_delivery(date_del: str):
    while True:
        try:
            date_rec = input("Date received (YYYY-MM-DD): ")
            # Basic validation for date format
            datetime.strptime(date_rec, "%Y-%m-%d")
            return date_rec
        except ValueError:
            print("Date not added")

def ask_pallet_count(p_count: int):

    while True:
        try:
            p_count = int(input("Pallet count: "))
            if p_count > 0:
                return p_count
            else:
                print("Invalid: Pallet count must be a positive integer greater than 0.")

        except ValueError:
            print("Pallet count not added")

def ask_customer_name(c_name: str):
    while True:
        try:
            c_name = input("Customer name: ")
            if len(c_name) > 0:
                return c_name
            else:
                print("Invalid: Customer name cannot be empty.")
        except ValueError:
            print("Customer name not added")