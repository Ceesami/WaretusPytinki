from utils import ask_pallet_type, ask_pallet_weight, ask_work_id, ask_date_received, ask_date_delivery, ask_pallet_count, ask_customer_name

# Input for pallet information
def pallet_input():
    customer = ask_customer_name
    pallet_type = ask_pallet_type
    weight = ask_pallet_weight
    work_id = ask_work_id
    date_received = ask_date_received
    date_delivery = ask_date_delivery
    pallet_count = ask_pallet_count
